ARG RUST_IMAGE=rust:bookworm@sha256:ee8a3230f0354f37138a93947f3e75893448215e160623e125340aa2da114b1d
FROM ${RUST_IMAGE} AS deps
RUN apt-get update && apt-get install -y --no-install-recommends cmake \
    && rm -rf /var/lib/apt/lists/*
ENV OPENSSL_NO_VENDOR=1
WORKDIR /lab
COPY Cargo.toml Cargo.lock ./
RUN mkdir src && echo 'fn main() {}' > src/main.rs && cargo build --locked -j 2 && rm src/main.rs
FROM deps AS lab
RUN rustup component add clippy rustfmt
COPY src src/
RUN touch src/main.rs && cargo fmt --check && cargo clippy --frozen --all-targets -- -D warnings \
    && cargo build --frozen -j 2 && cargo test --frozen -j 2
FROM ${RUST_IMAGE}
COPY --from=lab /lab/target/debug/gateway-lab /lab/gateway-lab
COPY Cargo.toml Cargo.lock *.py /lab/
WORKDIR /state
ENTRYPOINT ["python3", "-u", "/lab/run.py"]
