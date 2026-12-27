# 0002. Membangun satu binary dan tiga aplikasi terpisah

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memberi tim struktur yang dapat dijalankan dari satu checkout. Satu workspace per bahasa dan proses terpisah menjadi pendekatan yang diusulkan. Satu perubahan kontrak dapat diuji terhadap semua konsumen.

[SCP-0004](../../../scope/_root/fondasi.md#scp-0004) · M1 · P0 · _root · ARCHITECTURE · GA · Tracer Bullet  
[PRD v1.1](../../../prd.md) · 04, 31, REPO-01, REPO-02, REPO-03, UI-00  
Prasyarat teknis · [SCP-0001](../../mandor-runtime-kiri/0001-pemulihan-linux.md), [SCP-0002](../../mandor-gateway/0001-rotasi-dua-domain.md), [SCP-0003](../0001-kompatibilitas-web.md).  
Area sasaran · `apps/mandor/`, `crates/`, `packages/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai pengelola platform, saya ingin membangun satu binary dan tiga aplikasi terpisah. Saya perlu memberi tim struktur yang dapat dijalankan dari satu checkout.

**Acceptance criteria**

- **AC-1**: Dari checkout bersih, versi dan bantuan lokal dapat dibaca tanpa Manager serta tiga target web dapat dijalankan sendiri.
- **AC-2**: Artefak publik tidak mengakses API privat. Perubahan proses admin tidak menggabungkan listener admin dan aplikasi.
- **AC-3**: Binary menampilkan versi secara lokal dan tiga target menghasilkan keluaran terpisah tanpa dependensi privat di situs publik.

## Decision

**Chosen option**: Option 1, Satu workspace per bahasa dan proses terpisah. (basis: PRD 04, 31, REPO-01, REPO-02)

Satu Cargo workspace dengan apps/mandor sebagai perangkai binary, satu Angular workspace dengan tiga keluaran. Manager memuat aset Console sesuai versi pada origin admin. Gateway memproses trafik tanpa panggilan Manager atau database per permintaan. Node memulai koneksi kendali. Registry memisahkan distribusi image dari kontrol. Tidak ada Docker Engine wajib, Swarm, Kubernetes, Redis atau broker. Pada M1 binary hanya mengaktifkan jalur yang sudah tersedia. Proses P1 tetap dinonaktifkan. Kontrak dan model berdiri sendiri, tanpa impor silang implementasi daemon. Bagian ini membatasi hasil integrasi yang harus bisa didemokan, rincian scaffold diturunkan saat implementasi.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Proposed stack

| Layer | Choice | Reason |
| --- | --- | --- |
| Runtime | Rust, Cargo.lock dan rust-toolchain.toml | Satu binary Linux dengan akun proses berbeda. |
| API | Axum, REST, SSE, OpenAPI 3.x | CLI dan Console berbagi aturan Manager. |
| Data | SQLx bertipe PostgreSQL dan SQLite | Manager dan Worker memerlukan transaksi berbeda. Kueri serta migrasi dipisahkan. |
| Identitas | OIDC Code dan PKCE, sesi pada Manager | IdP lab dapat diganti. Produksi menuntut MFA dan penyimpanan kunci eksternal. |
| Node | tonic, protobuf, gRPC dengan mTLS | Dua pihak memverifikasi identitas. Node membuka koneksi keluar. |
| Job | PostgreSQL, outbox dan lease | Penjadwalan dapat dipulihkan tanpa broker. |
| Host | Linux, systemd, Kiri Runtime | Worker mengendalikan proses lokal melalui Agent saja. |
| Trafik | Pingora, kandidat OpenSSL | Rotasi per nama menunggu M0. LB terpisah pada P1. |
| Web | Angular dengan @ojiepermana/angular@latest saat resolusi, Bun terkunci | Ketiga aplikasi berbagi token dan versi yang teruji. |
| Penyimpanan | Registry OCI dan backup terenkripsi di luar host | Digest lama dan salinan pemulihan harus tetap tersedia. |
| Observasi | Event, log terbatas, metrik per menit. OpenTelemetry Collector P1 | Pisahkan beban telemetri dan kendali. |

Dalam lab, Website, Docs dan Console memakai port 4200, 4201 dan 4202 lewat `bun run dev:website`, `dev:docs` dan `dev:console`. Target `build:website`, `build:docs` dan `build:console` menulis `dist/website`, `dist/docs` dan `dist/mandor-console` secara terpisah. Konfigurasi proxy Console memilih Manager atau mock secara eksplisit. Demo memakai Manager nyata. `cargo build --release --locked -p mandor` menghasilkan binary Linux. Nomor PRD bukan versi produk.

**Data model sketch** dan **State transitions**

Satu revisi sumber menghasilkan binary dan tiga direktori keluaran. Identitas rilis produk berbeda dari commit Website.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Build workspace | Lokal atau integrasi | checkout, lockfile, target Linux | versi, peta dependensi, empat keluaran | Artefak publik hanya memuat materi publik. Larang SDK privat, endpoint admin dan dokumen internal. | Versi M0 yang tidak tersedia menahan build baru. Kembalikan lock teruji bila ada dan catat perbedaan sebelum mencoba lagi. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Build workspace | versi, peta dependensi, empat keluaran | Cargo metadata, target angular.json, commit dan direktori dist |
| Verifikasi | laporan build monorepo | Bukti B01, B02, B03 dan bukti lokal terkait T27 |

**Key invariants** · Artefak publik tidak mengakses API privat. Perubahan proses admin tidak menggabungkan listener admin dan aplikasi.

**Security model** · Artefak publik hanya memuat materi publik. Larang SDK privat, endpoint admin dan dokumen internal.

**Failure modes** · Versi M0 yang tidak tersedia menahan build baru. Kembalikan lock teruji bila ada dan catat perbedaan sebelum mencoba lagi.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan versi, peta dependensi, empat keluaran sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Satukan target Rust dan bukti versi lokal. Periksa binary mandor dapat diidentifikasi.
- AC-2 · Putus akses Manager, buka kedua situs dan jalankan bantuan terminal.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T27. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0002-fondasi-monorepo/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0001, SCP-0002, SCP-0003 | Satukan target Rust dan bukti versi lokal | binary mandor dapat diidentifikasi | AC-1 | 1 |
| B02 | B01 | Buktikan tiga target web terisolasi | tiga keluaran terpisah | AC-1 | 2 |
| B03 | B02 | Periksa batas dependensi dan jalur aset | graf konsumen tervalidasi | AC-2 | 1 |
| B04 | B03 | Ulangi build bersih dan catat cara reproduksi | laporan build monorepo | AC-3 | 1 |

## Consequences

**Positive** · Satu perubahan kontrak dapat diuji terhadap semua konsumen.

**Negative / tradeoffs** · Perubahan fondasi memicu pemeriksaan lintas target.

**Neutral** · Platform menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan laporan build monorepo dalam tinjauan GA dan catatan rilis.
- [ ] Pencarian Agent Skills dan server MCP ditunda ke sesi implementasi. Panduan Rust dan Angular dapat memeriksa konvensi. Koneksi MCP lab baca saja dapat membantu mengecek skema dan dokumentasi tanpa akses produksi.
