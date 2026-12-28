import gzip, hashlib, io, json, ssl, tarfile
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def digest(b):
    return "sha256:" + hashlib.sha256(b).hexdigest()


def encode(x):
    return json.dumps(x, separators=(",", ":")).encode()


raw = io.BytesIO()
with tarfile.open(fileobj=raw, mode="w") as t:
    for name, data in [
        ("bin/busybox", Path("busybox").read_bytes()),
        ("www/health", b"ok\n"),
    ]:
        e = tarfile.TarInfo(name)
        e.mode = 0o755
        e.size = len(data)
        t.addfile(e, io.BytesIO(data))
layer = gzip.compress(raw.getvalue(), mtime=0)
cfg = encode(
    dict(
        architecture="amd64",
        os="linux",
        rootfs=dict(type="layers", diff_ids=[digest(raw.getvalue())]),
        config=dict(Cmd=["/bin/busybox", "httpd", "-f", "-p", "8080", "-h", "/www"]),
    )
)


def desc(b, m):
    return dict(mediaType="application/vnd.docker." + m, digest=digest(b), size=len(b))


mt = "application/vnd.docker.distribution.manifest.v2+json"
manifest = encode(
    dict(
        schemaVersion=2,
        mediaType=mt,
        config=desc(cfg, "container.image.v1+json"),
        layers=[desc(layer, "image.rootfs.diff.tar.gzip")],
    )
)
prefix = "/v2/mandor/probe/"
files = {
    "/v2/": b"{}",
    prefix + "manifests/" + digest(manifest): manifest,
    prefix + "manifests/lab": manifest,
    **{prefix + "blobs/" + digest(b): b for b in (cfg, layer)},
}
Path("digest").write_text(digest(manifest))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = files.get(self.path.split("?")[0])
        if data is None:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Docker-Distribution-API-Version", "registry/2.0")
        self.send_header(
            "Content-Type", mt if data == manifest else "application/octet-stream"
        )
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Docker-Content-Digest", digest(data))
        self.end_headers()
        if self.command == "GET":
            self.wfile.write(data)

    do_HEAD = do_GET


s = ThreadingHTTPServer(("127.0.0.1", 5443), Handler)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain("crt", "key")
s.socket = ctx.wrap_socket(s.socket, server_side=True)
s.serve_forever()
