//! A single Pingora listener for both lab names, plus an HTTP control sample.
mod state;

use async_trait::async_trait;
use openssl::{
    ex_data::Index,
    ssl::{NameType, Ssl, SslOptions, SslRef, SslSessionCacheMode, SslVersion},
};
use pingora::{
    Result,
    http::RequestHeader,
    listeners::{TlsAccept, tls::TlsSettings},
    proxy::{ProxyHttp, Session, http_proxy_service},
    server::Server,
    upstreams::peer::HttpPeer,
};
use state::{Active, Route};
use std::{any::Any, sync::Arc, time::Duration};

struct Certificates {
    active: Active,
    binding: Index<Ssl, Route>,
}

#[async_trait]
impl TlsAccept for Certificates {
    async fn certificate_callback(&self, ssl: &mut SslRef) {
        // No default certificate. Unknown or invalid names fail the handshake.
        let Some(name) = ssl.servername(NameType::HOST_NAME) else {
            return;
        };
        let current = self.active.read().unwrap();
        let Some(site) = current.find(name) else {
            return;
        };
        if !site.valid_now()
            || ssl.set_certificate(&site.cert).is_err()
            || ssl.set_private_key(&site.key).is_err()
        {
            return;
        }
        ssl.set_ex_data(self.binding, site.route);
    }

    async fn handshake_complete_callback(
        &self,
        ssl: &SslRef,
    ) -> Option<Arc<dyn Any + Send + Sync>> {
        // Pin the same route through the handshake and all keep-alive requests.
        Some(Arc::new(*ssl.ex_data(self.binding)?))
    }
}

struct Gateway(Active);

impl Gateway {
    fn select(&self, session: &Session) -> std::result::Result<Route, u16> {
        let req = session.req_header();
        let mut hosts = req.headers.get_all("host").iter();
        let host = hosts.next().and_then(|h| h.to_str().ok()).ok_or(400u16)?;
        if hosts.next().is_some()
            || req.uri.authority().is_some()
            || host.is_empty()
            || !host.split('.').all(|label| {
                !label.is_empty()
                    && label.len() <= 63
                    && !label.starts_with('-')
                    && !label.ends_with('-')
                    && label
                        .bytes()
                        .all(|c| c.is_ascii_alphanumeric() || c == b'-')
            })
        {
            return Err(400);
        }
        if req.uri.path() != "/" {
            return Err(404);
        }
        if let Some(tls) = session.digest().and_then(|d| d.ssl_digest.as_ref()) {
            let route = tls.extension.get::<Route>().ok_or(421u16)?;
            if !route.name.eq_ignore_ascii_case(host) {
                return Err(421);
            }
            return Ok(*route);
        }
        self.0
            .read()
            .unwrap()
            .find(host)
            .map(|site| site.route)
            .ok_or(404)
    }
}

#[async_trait]
impl ProxyHttp for Gateway {
    type CTX = Option<Route>;
    fn new_ctx(&self) -> Self::CTX {
        None
    }

    async fn request_filter(&self, session: &mut Session, ctx: &mut Self::CTX) -> Result<bool> {
        match self.select(session) {
            Ok(route) => {
                *ctx = Some(route);
                Ok(false)
            }
            Err(status) => {
                session.respond_error(status).await?;
                Ok(true)
            }
        }
    }

    async fn upstream_peer(
        &self,
        _session: &mut Session,
        ctx: &mut Self::CTX,
    ) -> Result<Box<HttpPeer>> {
        let mut peer = HttpPeer::new(("127.0.0.1", ctx.unwrap().port), false, String::new());
        peer.options.connection_timeout = Some(Duration::from_secs(3));
        peer.options.read_timeout = Some(Duration::from_secs(30));
        Ok(Box::new(peer))
    }

    async fn upstream_request_filter(
        &self,
        _session: &mut Session,
        request: &mut RequestHeader,
        ctx: &mut Self::CTX,
    ) -> Result<()> {
        request.set_uri(format!("/v{}", ctx.unwrap().revision).parse().unwrap());
        Ok(())
    }
}

fn main() -> std::result::Result<(), Box<dyn std::error::Error>> {
    let active = state::recover()?;
    let mut server = Server::new(None)?;
    server.bootstrap();
    let mut proxy = http_proxy_service(&server.configuration, Gateway(active.clone()));
    let mut tls = TlsSettings::with_callbacks(Box::new(Certificates {
        active: active.clone(),
        binding: Ssl::new_ex_index()?,
    }))?;
    tls.set_min_proto_version(Some(SslVersion::TLS1_2))?;
    tls.set_options(SslOptions::NO_TICKET | SslOptions::NO_RENEGOTIATION);
    tls.set_session_cache_mode(SslSessionCacheMode::OFF);
    tls.set_num_tickets(0)?;
    proxy.add_tls_with_settings("127.0.0.1:8443", None, tls);
    proxy.add_tcp("127.0.0.1:8080");
    server.add_service(proxy);
    std::thread::spawn(move || state::control(active));
    server.run_forever()
}
