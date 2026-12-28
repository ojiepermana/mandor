//! Synthetic Manager input on stdin. Only the marker commits a staged pair.
use openssl::{
    asn1::Asn1Time,
    pkey::{PKey, Private},
    sha::sha256,
    stack::Stack,
    x509::{X509, X509PurposeId, X509StoreContext, store::X509StoreBuilder},
};
use serde::{Deserialize, Serialize};
use serde_json::json;
use std::{
    fs::{self, File},
    io::{self, BufRead, Write},
    sync::{Arc, RwLock},
};

type Result<T> = std::result::Result<T, Box<dyn std::error::Error>>;
pub type Active = Arc<RwLock<Snapshot>>;

#[derive(Clone, Copy)]
pub struct Route {
    pub name: &'static str,
    pub port: u16,
    pub revision: u32,
}

pub struct Site {
    pub route: Route,
    pub cert: X509,
    pub key: PKey<Private>,
}

#[derive(Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
struct Endpoint {
    port: u16,
    revision: u32,
    certificate: String,
    fingerprint: String,
}

#[derive(Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
struct Routes {
    group: String,
    epoch: u32,
    base: u32,
    version: u32,
    a: Endpoint,
    b: Endpoint,
}

#[derive(Serialize, Deserialize, PartialEq)]
struct Marker {
    group: String,
    epoch: u32,
    version: u32,
    checksum: String,
    a: String,
    b: String,
}

pub struct Snapshot {
    marker: Marker,
    sites: [Site; 2],
}

fn checksum(bytes: &[u8]) -> String {
    sha256(bytes)
        .iter()
        .map(|byte| format!("{byte:02x}"))
        .collect()
}

impl Site {
    pub fn valid_now(&self) -> bool {
        Asn1Time::days_from_now(0)
            .is_ok_and(|now| self.cert.not_before() <= now && self.cert.not_after() > now)
    }

    fn load(name: &'static str, port: u16, endpoint: Endpoint) -> Result<Self> {
        let id = endpoint.certificate;
        if endpoint.port != port
            || endpoint.revision == 0
            || id.is_empty()
            || !id.bytes().all(|b| b.is_ascii_alphanumeric())
        {
            return Err("inventory".into());
        }
        let cert = X509::from_pem(&fs::read(format!("vault/{id}.crt"))?)?;
        let key = PKey::private_key_from_pem(&fs::read(format!("vault/{id}.key"))?)?;
        let route = Route {
            name,
            port,
            revision: endpoint.revision,
        };
        let site = Self { route, cert, key };
        if !site.valid_now() {
            return Err("expired".into());
        }
        if !site.cert.public_key()?.public_eq(&site.key) {
            return Err("key".into());
        }
        if !site
            .cert
            .subject_alt_names()
            .is_some_and(|names| names.iter().any(|n| n.dnsname() == Some(name)))
        {
            return Err("san".into());
        }
        let mut store = X509StoreBuilder::new()?;
        store.add_cert(X509::from_pem(&fs::read("ca.crt")?)?)?;
        store.set_purpose(X509PurposeId::SSL_SERVER)?;
        let chain = Stack::new()?;
        if !X509StoreContext::new()?
            .init(&store.build(), &site.cert, &chain, |ctx| ctx.verify_cert())?
        {
            return Err("chain".into());
        }
        if checksum(&site.cert.to_der()?) != endpoint.fingerprint {
            return Err("fingerprint".into());
        }
        Ok(site)
    }
}

impl Snapshot {
    pub fn find(&self, name: &str) -> Option<&Site> {
        self.sites
            .iter()
            .find(|s| s.route.name.eq_ignore_ascii_case(name))
    }

    fn load(r: Routes, digest: String) -> Result<Self> {
        if r.group != "lab" || r.epoch != 1 || r.base.checked_add(1) != Some(r.version) {
            return Err("version".into());
        }
        let marker = Marker {
            group: r.group,
            epoch: r.epoch,
            version: r.version,
            checksum: digest,
            a: r.a.certificate.clone(),
            b: r.b.certificate.clone(),
        };
        Ok(Self {
            marker,
            sites: [
                Site::load("a.test", 9101, r.a)?,
                Site::load("b.test", 9102, r.b)?,
            ],
        })
    }
}

fn durable(path: &str, bytes: &[u8]) -> Result<()> {
    let temp = format!("{path}.pending");
    let mut file = File::create(&temp)?;
    file.write_all(bytes)?;
    file.sync_all()?;
    fs::rename(temp, path)?;
    // After a rename, uncertainty about durability is fatal. Do not serve the old pair.
    File::open(".")
        .and_then(|f| f.sync_all())
        .unwrap_or_else(|_| std::process::exit(74));
    Ok(())
}

fn save_candidate(r: Routes, digest: &str) -> Result<Snapshot> {
    let bytes = serde_json::to_vec(&r)?;
    if checksum(&bytes) != digest {
        return Err("checksum".into());
    }
    let next = Snapshot::load(r, digest.to_owned())?;
    durable(&format!("{digest}.json"), &bytes)?;
    Ok(next)
}

pub fn recover() -> Result<Active> {
    // Explicit provisioning is a separate operation. Never fall back on restart.
    if std::env::args().nth(1).as_deref() == Some("init") {
        if std::path::Path::new("active").try_exists()? {
            return Err("already initialized".into());
        }
        let bytes = fs::read("initial.json")?;
        let first = save_candidate(serde_json::from_slice(&bytes)?, &checksum(&bytes))?;
        if first.marker.version != 1 {
            return Err("initial version".into());
        }
        durable("active", &serde_json::to_vec(&first.marker)?)?;
        std::process::exit(0);
    }
    let marker: Marker = serde_json::from_slice(&fs::read("active")?)?;
    if marker.checksum.len() != 64 || !marker.checksum.bytes().all(|x| x.is_ascii_hexdigit()) {
        return Err("bad marker".into());
    }
    let bytes = fs::read(format!("{}.json", marker.checksum))?;
    let recovered = Snapshot::load(serde_json::from_slice(&bytes)?, checksum(&bytes))?;
    if recovered.marker != marker {
        return Err("invalid snapshot".into());
    }
    Ok(Arc::new(RwLock::new(recovered)))
}

#[derive(Deserialize)]
struct Bundle {
    version: u32,
    a: String,
    b: String,
}

#[derive(Deserialize)]
#[serde(tag = "type", rename_all = "lowercase")]
enum Input {
    Route { routes: Routes, checksum: String },
    Cert(Bundle),
    Inspect,
}

#[derive(Default)]
struct Pending {
    route: Option<(Routes, String)>,
    cert: Option<Bundle>,
}

fn boundary(point: &str) {
    if std::env::var("CRASH_AT").as_deref() == Ok(point) {
        println!("{}", json!({"boundary":point}));
        loop {
            std::thread::park()
        }
    }
}

impl Pending {
    fn accept(&mut self, active: &Active, input: Input) -> Result<()> {
        match input {
            Input::Route { routes, checksum } => self.route = Some((routes, checksum)),
            Input::Cert(cert) => self.cert = Some(cert),
            Input::Inspect => {
                println!("{}", json!({"active":active.read().unwrap().marker}));
                return Ok(());
            }
        }
        if self.route.is_none() || self.cert.is_none() {
            println!("{}", json!({"staged":true}));
            return Ok(());
        }
        let (r, digest) = self.route.take().unwrap();
        let bundle = self.cert.take().unwrap();
        if bundle.version != r.version || bundle.a != r.a.certificate || bundle.b != r.b.certificate
        {
            return Err("pair".into());
        }
        let base = r.base;
        let next = save_candidate(r, &digest)?;
        let mut current = active.write().unwrap();
        let replay = current.marker == next.marker;
        if !replay {
            if current.marker.version != base {
                return Err("stale".into());
            }
            boundary("before_marker");
            durable("active", &serde_json::to_vec(&next.marker)?)?;
            boundary("after_marker");
            boundary("before_swap");
            *current = next;
            boundary("after_swap");
        }
        drop(current);
        boundary("before_ack");
        println!(
            "{}",
            json!({"applied":active.read().unwrap().marker,"replay":replay})
        );
        boundary("after_ack");
        Ok(())
    }
}

pub fn control(active: Active) {
    let mut pending = Pending::default();
    for line in io::stdin().lock().lines().map_while(|r| r.ok()) {
        let outcome = serde_json::from_str(&line)
            .map_err(|_| "input".into())
            .and_then(|input| pending.accept(&active, input));
        if let Err(err) = outcome {
            pending = Pending::default();
            println!("{}", json!({"rejected":err.to_string()}));
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn stage_requires_both_parts() {
        let cert: Input =
            serde_json::from_str(r#"{"type":"cert","version":2,"a":"a2","b":"b1"}"#).unwrap();
        assert!(matches!(cert, Input::Cert(Bundle { version: 2, .. })));
        assert!(serde_json::from_str::<Input>(r#"{"type":"cert","version":2,"a":"a2"}"#).is_err());
    }
}
