# 0003. Menolak perubahan yang melanggar standar proyek

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membuat hasil pemeriksaan lokal dan integrasi otomatis dapat dibandingkan. Satu pemeriksaan lokal dan CI yang setara menjadi pendekatan yang diusulkan. Kesalahan dapat diulang oleh penulis perubahan.

[SCP-0005](../../scope/_root/fondasi.md#scp-0005) · M1 · P0 · _root · CROSS-CUTTING · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 31, REPO-03, REPO-04  
Prasyarat teknis · [SCP-0004](0002-fondasi-monorepo/index.md).  
Area sasaran · `scripts/`, `.github/workflows/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Platform menangani bagian ini di `_root`. Membuat hasil pemeriksaan lokal dan integrasi otomatis dapat dibandingkan.

Target M1 memerlukan bukti pada batas komponen ini. Kesalahan format, lint dan impor terlarang membuat pemeriksaan gagal dengan lokasi yang jelas.

## Requirements

**User stories**

Sebagai pengelola platform, saya ingin menolak perubahan yang melanggar standar proyek. Tujuan saya adalah membuat hasil pemeriksaan lokal dan integrasi otomatis dapat dibandingkan.

**Acceptance criteria**

- **AC-1**: Checkout bersih memberi status format, lint, tipe dan uji unit yang sama secara lokal dan di CI.
- **AC-2**: Impor SDK dari situs publik serta impor runtime dari Manager memblokir perubahan dan menunjukkan asalnya.
- **AC-3**: Kesalahan format, lint dan impor terlarang membuat pemeriksaan gagal dengan lokasi yang jelas.

## Options considered

### Option 1: Satu pemeriksaan lokal dan CI yang setara

**Pros**: Kesalahan dapat diulang oleh penulis perubahan. (basis: PRD 31, REPO-03, REPO-04)

**Cons**: Pemeriksaan bersama menambah waktu setiap perubahan.

### Option 2: Daftar periksa manual

**Pros**: Mudah diberlakukan di awal. (basis: perbandingan terhadap PRD 31)

**Cons**: Pelanggaran impor bisa lolos saat peninjau berganti.

## Decision

**Chosen option**: Option 1, Satu pemeriksaan lokal dan CI yang setara. (basis: PRD 31, REPO-03, REPO-04)

Setelah fondasi nyata, /audit dapat merekam pilihan di AGENTS.md sebelum /develop tooling. Periksa format Rust dan web, lint, pemeriksaan tipe ketat, dependensi antarproses serta paket privat. Sediakan jalur singkat lokal dan pemeriksaan lengkap pada perubahan bersama. Pisahkan uji Linux khusus dari uji tanpa host. Bukti untuk tiap perubahan mencakup uji penerimaan, otorisasi, dampak migrasi, telemetri, pemulihan dan catatan rilis.

## Rationale

Kesalahan dapat diulang oleh penulis perubahan. Pilihan ini penting pada M1 karena membuat hasil pemeriksaan lokal dan integrasi otomatis dapat dibandingkan. Daftar periksa manual juga layak dipertimbangkan. Pelanggaran impor bisa lolos saat peninjau berganti.

## Standard definition

**Canonical pattern** · Perubahan brand → build ketiga aplikasi → pemeriksaan impor → bukti per target.

**Replaces** · Pemeriksaan lokal yang tidak dijalankan CI.

**Enforcement** · Lint dan graf dependensi pada `.github/workflows/` memblokir keluaran tidak sah. `cargo test --workspace --locked` hanya mengandalkan runner biasa.

**Rollout** · Seluruh perubahan sejak fondasi tersedia. **Exceptions** · Uji yang membutuhkan VM terpisah mempunyai runner khusus dan tetap menjadi syarat rilis.

**Data model sketch** dan **State transitions**

Satu laporan per commit, target dan pemeriksaan. Menunggu → lulus atau gagal.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| CI perubahan | Lokal atau integrasi | commit, daftar path, profil | hasil per target, lokasi pelanggaran | Runner perubahan tidak menerima kunci publikasi. Log menyaring konfigurasi. | Kegagalan lint atau target wajib yang hilang menahan penggabungan. Ulangi pemeriksaan pada commit yang diperbaiki. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| CI perubahan | hasil per target, lokasi pelanggaran | Graf impor, keluaran lint dan status tiap proses |
| Verifikasi | hasil lokal dan CI setara | Bukti B01, B02, B03 dan bukti lokal terkait T27, T28 |

**Key invariants** · Impor SDK dari situs publik serta impor runtime dari Manager memblokir perubahan dan menunjukkan asalnya.

**Security model** · Runner perubahan tidak menerima kunci publikasi. Log menyaring konfigurasi.

**Failure modes** · Kegagalan lint atau target wajib yang hilang menahan penggabungan. Ulangi pemeriksaan pada commit yang diperbaiki.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan hasil per target, lokasi pelanggaran sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Catat standar dari fondasi aktual. Periksa konvensi dan pemilik per area.
- AC-2 · Bandingkan laporan sebelum dan sesudah memperbaiki impor terlarang.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T27, T28. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0003-standar-perubahan.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0004 | Catat standar dari fondasi aktual | konvensi dan pemilik per area | AC-1 | 1 |
| B02 | B01 | Hubungkan pemeriksaan lokal | laporan format dan lint | AC-1 | 1 |
| B03 | B02 | Pasang pemeriksaan graf impor | contoh pelanggaran tertolak | AC-2 | 1 |
| B04 | B03 | Ulangi di CI serta tinjau petunjuk perbaikan | hasil lokal dan CI setara | AC-3 | 1 |

## Consequences

**Positive** · Kesalahan dapat diulang oleh penulis perubahan.

**Negative / tradeoffs** · Pemeriksaan bersama menambah waktu setiap perubahan.

**Neutral** · Platform menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan hasil lokal dan CI setara dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 31, REPO-03, REPO-04 dan [SCP-0005](../../scope/_root/fondasi.md#scp-0005).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
