# 0001. Menyiapkan instalasi privat yang dapat diulang

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memisahkan proses dan izin host sejak instalasi pertama. Bootstrap lokal idempoten dan unit per peran menjadi pendekatan yang diusulkan. Restart administrasi dapat diisolasi.

[SCP-0010](../../scope/mandor/scope.md#scp-0010) · M1 · P0 · mandor · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 04, 05, 06, CLI-01, NODE-01, NET-01, NET-02, DX-02<br>
Prasyarat teknis · [SCP-0007](../mandor-store/0001-model-dan-integritas/index.md), [SCP-0008](../mandor-contracts/0001-kontrak-kendali/index.md).<br>
Area sasaran · `apps/mandor/`, `deploy/config/`, `deploy/systemd/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Platform menangani bagian ini di `mandor`. Memisahkan proses dan izin host sejak instalasi pertama.

Target M1 memerlukan bukti pada batas komponen ini. Dua init mempertahankan identitas. Pemeriksaan lokal tanpa Manager tidak mengubah host dan restart Manager tidak memutus listener Gateway.

## Requirements

**User stories**

Sebagai pengelola platform, saya perlu mengetahui prasyarat yang kurang di host baru sebelum membuat identitas atau mengubah layanan.

**Acceptance criteria**

- **AC-1**: Dua init menggunakan ID sama. Restart Manager membiarkan listener Gateway aktif saat sudah terpasang.
- **AC-2**: Firewall menolak akses selain listener publik 80 dan 443. Satu IP publik tetap memakai alamat VPN terpisah dan terowongan privat lintas lokasi.
- **AC-3**: Dua init mempertahankan identitas. Pemeriksaan lokal tanpa Manager tidak mengubah host dan restart Manager tidak memutus listener Gateway.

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

### Pemeriksaan sebelum instalasi

Pisahkan pemeriksaan lokal dari efek samping init. Sediakan hasil per prasyarat untuk `mandor doctor` di [SCP-0012](../mandor-cli/0001-konteks-dan-node.md). Cek sistem operasi, arsitektur, systemd, unit, path, izin akun, port lokal dan konfigurasi sesuai peran. Laporkan referensi yang hilang tanpa membaca atau mencetak nilai secret. Jangan membuka socket runtime atas nama CLI. Jika pemeriksaan membutuhkan Manager atau izin lain, tandai belum diperiksa dan sebutkan langkah lanjut.

Jalankan pemeriksaan lokal sebelum ada Manager, tanpa panggilan keluar, penulisan konfigurasi, migrasi, pembuatan identitas atau perubahan proses. Bandingkan daftar unit, berkas, identitas dan versi skema sebelum dan sesudah. Pemeriksaan jarak jauh hanya melalui opsi eksplisit di CLI. Catat awal latihan dari VM bersih pada T30, terpisah dari waktu rilis pertama di §01.

**Data model sketch** dan **State transitions**

Instalasi unik per database. Baru → siap bootstrap → terkunci. Identitas terpasang tidak ditimpa.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Pemeriksaan lokal untuk mandor doctor | Lokal, baca saja | peran, konfigurasi | prasyarat, alasan, saran | Izin akun pemanggil | Data tak terjangkau ditandai belum diperiksa. |
| mandor init dan standalone | Lokal atau integrasi | config, fingerprint instalasi | installation_id, hasil preflight, status unit | Konsol lokal admin saja, socket hanya Agent. VPN admin 443, mTLS privat 7443, PostgreSQL 5432 untuk Manager dan backup. | Konfigurasi tidak konsisten menahan start. Perbaiki referensi dan jalankan ulang tanpa inisialisasi ganda. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| mandor init dan standalone | installation_id, hasil preflight, status unit | Baris instalasi dan migrasi, status systemd dan cek koneksi |
| Verifikasi | panduan standalone dengan hasil pemeriksaan lokal | Bukti B01–B04 untuk T21, T30. Saat penerimaan, sertakan candidate_id, kasus, putaran dan hasil klien serta inventaris sebelum dan sesudah yang telah disaring. |

**Key invariants** · Firewall menolak akses selain listener publik 80 dan 443. Satu IP publik tetap memakai alamat VPN terpisah dan terowongan privat lintas lokasi.

**Security model** · Konsol lokal admin saja, socket hanya Agent. VPN admin 443, mTLS privat 7443, PostgreSQL 5432 untuk Manager dan backup.

**Failure modes** · Konfigurasi tidak konsisten menahan start. Perbaiki referensi dan jalankan ulang tanpa inisialisasi ganda.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan installation_id, hasil preflight, status unit sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Jalankan init dua kali. Periksa ID, epoch dan jumlah migrasi. Restart Manager setelah Gateway aktif dan pantau listener.
- AC-2 · Periksa batas listener publik dan administrasi dari jaringan yang diizinkan dan jaringan luar. Kirim SIGTERM ke Agent lalu periksa identitas serta proses aplikasi setelah start ulang.
- AC-3 · T21, T30 · Ambil inventaris host baru. Jalankan pemeriksaan lokal dengan Manager mati dan konfigurasi belum lengkap. Cocokkan inventaris sebelum dan sesudah, perbaiki kekurangan lalu jalankan init dua kali. Verifikasi satu installation_id dan listener Gateway yang tetap aktif selama restart Manager.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor/0001-instalasi-lokal.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0007, SCP-0008 | Pisahkan validasi lokal hanya baca dari init dan migrasi | pemeriksaan tanpa mutasi dan satu identitas instalasi | AC-1 | 2 |
| B02 | B01 | Rangkai unit dan akun terpisah | status foreground per peran | AC-1 | 2 |
| B03 | B02 | Uji isolasi alamat, SIGTERM dan restart Manager | matriks akses dan jejak kelangsungan listener | AC-2 | 1 |
| B04 | B03 | Uji panduan dari host baru dan bandingkan inventaris | panduan standalone dengan hasil pemeriksaan lokal | AC-3 | 1 |

## Consequences

**Positive** · Restart administrasi dapat diisolasi.

**Negative / tradeoffs** · Operator memelihara akun serta direktori per proses.

**Neutral** · Platform menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan standalone dengan hasil pemeriksaan lokal dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 04, 05, 06, CLI-01, NODE-01, NET-01, NET-02, DX-02 dan [SCP-0010](../../scope/mandor/scope.md#scp-0010).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Server tonic](https://docs.rs/tonic/latest/tonic/transport/struct.Server.html) dan [konfigurasi TLS](https://docs.rs/tonic/latest/tonic/transport/server/struct.ServerTlsConfig.html). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
