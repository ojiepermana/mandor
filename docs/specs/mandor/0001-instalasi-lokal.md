# 0001. Menyiapkan instalasi privat yang dapat diulang

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memisahkan proses dan izin host sejak instalasi pertama. Bootstrap lokal idempoten dan unit per peran menjadi pendekatan yang diusulkan. Restart administrasi dapat diisolasi.

[SCP-0010](../../scope/mandor/scope.md#scp-0010) · M1 · P0 · mandor · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 04, 05, 06, CLI-01, NODE-01, NET-01, NET-02  
Prasyarat teknis · [SCP-0007](../mandor-store/0001-model-dan-integritas/index.md), [SCP-0008](../mandor-contracts/0001-kontrak-kendali/index.md).  
Area sasaran · `apps/mandor/`, `deploy/config/`, `deploy/systemd/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Platform menangani bagian ini di `mandor`. Memisahkan proses dan izin host sejak instalasi pertama.

Target M1 memerlukan bukti pada batas komponen ini. Dua inisialisasi mempertahankan identitas yang sama dan restart administrasi tidak menghentikan proses lain.

## Requirements

**User stories**

Sebagai pengelola platform, saya ingin menyiapkan instalasi privat yang dapat diulang. Tujuan saya adalah memisahkan proses dan izin host sejak instalasi pertama.

**Acceptance criteria**

- **AC-1**: Dua init menggunakan ID sama. Restart Manager membiarkan listener Gateway aktif saat sudah terpasang.
- **AC-2**: Firewall menolak akses selain listener publik 80 dan 443. Satu IP publik tetap memakai alamat VPN terpisah dan terowongan privat lintas lokasi.
- **AC-3**: Dua inisialisasi mempertahankan identitas yang sama dan restart administrasi tidak menghentikan proses lain.

## Options considered

### Option 1: Bootstrap lokal idempoten dan unit per peran

**Pros**: Restart administrasi dapat diisolasi. (basis: PRD 04, 05, 06, CLI-01)

**Cons**: Operator memelihara akun serta direktori per proses.

### Option 2: Satu supervisor induk untuk evaluasi

**Pros**: Menyederhanakan start lokal. (basis: perbandingan terhadap PRD 04)

**Cons**: Satu siklus hidup dapat mengganggu listener lain.

## Decision

**Chosen option**: Option 1, Bootstrap lokal idempoten dan unit per peran. (basis: PRD 04, 05, 06, CLI-01)

Mandor init memeriksa binary terverifikasi, konfigurasi /etc/mandor/manager.yaml, PostgreSQL, migrasi satu kali, issuer OIDC, grup admin awal, CA node dan key_ref eksternal. Simpan installation_id secara atomik. Bootstrap lokal ditutup setelah admin pertama terikat. mandor standalone mengatur mandor-manager.service, mandor-agent.service dan mandor-gateway.service secara terpisah. mandor-build.service hanya P1. Subperintah manager, worker start, gateway dan build start berjalan di foreground. Pisahkan /etc/mandor/, /var/lib/mandor/ dan /run/mandor/ per akun. SIGTERM menghentikan penerimaan job dan menyimpan progres sampai batas shutdown. Menghentikan Agent tidak menghapus container atau identitas.

## Rationale

Restart administrasi dapat diisolasi. Pilihan ini penting pada M1 karena memisahkan proses dan izin host sejak instalasi pertama. Satu supervisor induk untuk evaluasi juga layak dipertimbangkan. Satu siklus hidup dapat mengganggu listener lain.

## Feature design

### Identitas instalasi setelah pemulihan

Catat epoch awal untuk installation_id pada aktivasi pertama. Pengulangan init tidak boleh mereset masa kendali. Gunakan catatan terpisah dari PostgreSQL dan salinan VM sebagai sumber urutan sesuai [SCP-0035](../_root/0004-backup-dan-upgrade/index.md). Pada lab, gunakan penyimpanan uji terisolasi. Setelah restore, jika penghitung tidak tepercaya, tampilkan alasan mode baca saja. Uji init berulang dengan penghitung yang sudah lebih tinggi.

**Data model sketch** dan **State transitions**

Instalasi unik per database. Baru → siap bootstrap → terkunci. Identitas terpasang tidak ditimpa.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| mandor init dan standalone | Lokal atau integrasi | config, fingerprint instalasi | installation_id, hasil preflight, status unit | Konsol lokal admin saja, socket hanya Agent. VPN admin 443, mTLS privat 7443, PostgreSQL 5432 untuk Manager dan backup. | Konfigurasi tidak konsisten menahan start. Perbaiki referensi dan jalankan ulang tanpa inisialisasi ganda. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| mandor init dan standalone | installation_id, hasil preflight, status unit | Baris instalasi dan migrasi, status systemd dan cek koneksi |
| Verifikasi | petunjuk standalone teruji | Bukti B01, B02, B03 dan bukti lokal terkait T21 |

**Key invariants** · Firewall menolak akses selain listener publik 80 dan 443. Satu IP publik tetap memakai alamat VPN terpisah dan terowongan privat lintas lokasi.

**Security model** · Konsol lokal admin saja, socket hanya Agent. VPN admin 443, mTLS privat 7443, PostgreSQL 5432 untuk Manager dan backup.

**Failure modes** · Konfigurasi tidak konsisten menahan start. Perbaiki referensi dan jalankan ulang tanpa inisialisasi ganda.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan installation_id, hasil preflight, status unit sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Validasi bootstrap dan migrasi awal. Periksa identitas tersimpan sekali.
- AC-2 · Kirim SIGTERM ke Agent dan periksa identitas serta proses aplikasi sesudah start ulang.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T21. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor/0001-instalasi-lokal.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0007, SCP-0008 | Validasi bootstrap dan migrasi awal | identitas tersimpan sekali | AC-1 | 1 |
| B02 | B01 | Rangkai unit dan akun terpisah | status foreground per peran | AC-1 | 2 |
| B03 | B02 | Uji isolasi alamat dan SIGTERM | matriks akses dan jejak shutdown | AC-2 | 1 |
| B04 | B03 | Dokumentasikan instalasi dan pemulihan | petunjuk standalone teruji | AC-3 | 1 |

## Consequences

**Positive** · Restart administrasi dapat diisolasi.

**Negative / tradeoffs** · Operator memelihara akun serta direktori per proses.

**Neutral** · Platform menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan petunjuk standalone teruji dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 04, 05, 06, CLI-01, NODE-01, NET-01, NET-02 dan [SCP-0010](../../scope/mandor/scope.md#scp-0010).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Server tonic](https://docs.rs/tonic/latest/tonic/transport/struct.Server.html) dan [konfigurasi TLS](https://docs.rs/tonic/latest/tonic/transport/server/struct.ServerTlsConfig.html). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
