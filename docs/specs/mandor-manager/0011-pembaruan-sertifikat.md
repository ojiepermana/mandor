# 0011. Memperbarui sertifikat otomatis di semua Gateway

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menghindari kehilangan layanan ketika penerbit sedang gagal. Order ACME tunggal per domain menjadi pendekatan yang diusulkan. Semua Gateway menyajikan challenge yang sama.

[SCP-0045](../../scope/mandor-manager/scope.md#scp-0045) · M4 · P1 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 15, TLS-02<br>
Prasyarat teknis · [SCP-0044](../mandor-gateway/0004-dua-gateway.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-gateway/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim Jaringan menangani bagian ini di `mandor-manager`. Menghindari kehilangan layanan ketika penerbit sedang gagal.

Target M4 memerlukan bukti pada batas komponen ini. Setelah restart, setiap Gateway menyajikan pasangan rute dan sertifikat produksi yang disahkan dan masih sah. Jika tidak ada pasangan sah, handshake ditolak.

## Requirements

**User stories**

Sebagai operator, saya ingin memperbarui sertifikat otomatis di semua Gateway. Tujuan saya adalah menghindari kehilangan layanan ketika penerbit sedang gagal.

**Acceptance criteria**

- **AC-1**: Dua permintaan serentak menghasilkan satu order. Manager meminta validasi CA hanya setelah seluruh Gateway mengakui challenge yang sama.
- **AC-2**: Hilangnya respons CA tidak memicu order kedua. Hasil staging ditolak di produksi. Kegagalan CA atau Gateway mempertahankan pasangan sah serta memicu peringatan umur sertifikat.
- **AC-3**: Setelah restart, setiap Gateway menyajikan pasangan rute dan sertifikat produksi yang disahkan dan masih sah. Jika tidak ada pasangan sah, handshake ditolak.

## Options considered

### Option 1: Order ACME tunggal per domain

**Pros**: Semua Gateway menyajikan challenge yang sama. (basis: PRD 15, TLS-02)

**Cons**: Validasi bergantung pada konvergensi seluruh anggota.

### Option 2: Pemesanan per Gateway

**Pros**: Pemisahan kerja per host. (basis: perbandingan terhadap PRD 15)

**Cons**: Order ganda bisa bersaing untuk domain yang sama.

## Decision

**Chosen option**: Option 1, Order ACME tunggal per domain. (basis: PRD 15, TLS-02)

Manager memvalidasi domain publik dan memilih profil CA untuk HTTP-01 sebelum mencatat permintaan. Kirim jawaban challenge untuk path /.well-known/acme-challenge/{token} ke listener 80 seluruh Gateway aktif. Tunggu Applied pada anggota wajib sebelum meminta validasi. Hormati Retry-After CA untuk operasi yang aman diulang. Mulai renewal saat sisa sepertiga umur. Validasi hasil mengikuti SCP-0024. Bersihkan challenge terminal dan pertahankan kunci terpisah.

## Rationale

Penerbit dapat menerima permintaan sebelum Manager memperoleh URL. Catatan awal memungkinkan pemulihan yang dapat diaudit. Selama hasil ambigu, operator perlu membantu memverifikasinya. Pemisahan profil mencegah hasil uji masuk ke layanan produksi.

## Feature design

### Rekonsiliasi order dan pemisahan penerbit

Sebelum menghubungi CA, simpan order_id lokal, domain, profil, referensi akun, nama yang diminta, waktu UTC dan status Intent dalam transaksi dengan lock domain. Hanya satu order nonterminal per domain. Catat Sending sebelum permintaan keluar. Jika respons diterima, simpan order_url dan status sebelum melanjutkan. Jika proses terputus pada Sending atau respons hilang, tandai Unknown, pertahankan kunci logis domain dan jangan otomatis membuat order pengganti.

Rekonsiliasi dari riwayat akun CA bila tersedia. Cocokkan profil, akun, nama dan jendela permintaan dengan bukti yang mengidentifikasi tepat satu order. Lanjutkan order yang terkonfirmasi melalui URL miliknya. Bila hasil ambigu atau CA tidak menyediakan daftar, minta operator memverifikasi catatan penerbit dan simpan bukti serta alasan. Hanya bukti bahwa order lama tidak terbentuk atau sudah terminal tanpa hasil yang dapat dipakai mengizinkan order baru. Batas retry [SCP-0020](../mandor-jobs/0001-antrean-dan-replay.md) berlaku untuk operasi yang aman diulang.

Pisahkan direktori CA, akun, kunci, penyimpanan order dan sertifikat, trust store serta sasaran challenge per profil staging atau produksi. Uji lebih dahulu pada domain lab staging. Untuk produksi buat order sendiri dengan profil produksi. Gateway memeriksa kecocokan domain, profil dan rantai. Ikuti urutan [SCP-0024](../mandor-gateway/0003-domain-dan-tls.md) untuk setiap pasangan rute dan sertifikat. Simpan penanda aktivasi tahan gagal, ganti referensi memori secara atomik, kemudian kirim Applied atas pasangan aktif. Tolak hasil staging pada jalur produksi dan pertahankan pasangan lama selama masih sah.

**Data model sketch** dan **State transitions**

Intent → Sending → Pending atau Unknown. Unknown menunggu rekonsiliasi. Pending → challenge siap → validasi → aktif atau gagal. order_url kosong sampai terkonfirmasi. Simpan not_before, not_after dan next_run_at saat tersedia.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/domains/{id}/renew | POST | domain_id, profil CA | order_id, tahap dan waktu renewal | Admin rute berizin mengatur profil CA. Hanya jawaban challenge yang boleh publik. Akun CA memakai referensi kunci eksternal. | Gagal renewal memicu peringatan. Tetap gunakan sertifikat lama selama sah. Lewat expiry Gateway menolak handshake, operator dapat mengimpor pasangan sah. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/domains/{id}/renew | order_id, tahap dan waktu renewal | Tanggal sertifikat, tanggapan CA, ACK per Gateway dan waktu UTC Manager |
| Pulihkan order | Identitas order, kepastian hasil dan profil aktivasi | Intent tersimpan, hasil CA atau bukti operator atas riwayat akun, profil domain, trust store dan Applied dari setiap Gateway wajib. |
| Verifikasi | bukti klien, Applied dan prosedur profil CA | Bukti B01, B02, B03, B04 dan bukti lokal terkait T10, T19 |

**Key invariants** · Hilangnya respons CA tidak memicu order kedua. Hasil staging ditolak di produksi. Kegagalan CA atau Gateway mempertahankan pasangan sah serta memicu peringatan umur sertifikat.

**Security model** · Admin rute berizin mengatur profil CA. Hanya jawaban challenge yang boleh publik. Akun CA memakai referensi kunci eksternal.

**Failure modes** · Gagal renewal memicu peringatan. Tetap gunakan sertifikat lama selama sah. Lewat expiry Gateway menolak handshake, operator dapat mengimpor pasangan sah.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan order_id, tahap dan waktu renewal sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Ajukan dua renewal untuk domain yang sama. Tunda satu ACK challenge dan verifikasi riwayat CA hanya memuat satu order serta belum ada permintaan validasi.
- AC-2 · Hentikan Manager seusai CA menerima order, sebelum order_url tersimpan. Uji satu kecocokan dan riwayat ambigu. Pastikan tidak ada pengiriman ganda. Coba hasil staging pada profil produksi, tunda satu Gateway dan gagalkan renewal mendekati expiry.
- AC-3 · T10, T19 · Putuskan proses saat aktivasi hasil renewal, sebelum dan sesudah penanda tahan gagal. Setelah restart, cocokkan sertifikat yang disajikan ke klien, rute dan Applied setiap Gateway. Ulangi sesudah sertifikat lama habis tanpa pengganti sah.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0011-pembaruan-sertifikat.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0044 | Simpan intent, profil dan kunci order per domain | satu order aktif termasuk saat hasil belum pasti | AC-1 | 2 |
| B02 | B01 | Sebarkan challenge sesuai profil ke dua Gateway | seluruh ACK cocok sebelum validasi | AC-1 | 2 |
| B03 | B02 | Verifikasi profil dan aktifkan hasil renewal | pasangan sah serta jadwal berikutnya | AC-1 | 2 |
| B04 | B03 | Uji respons hilang, profil silang dan kegagalan CA | tanpa order ganda, pasangan sah tetap aktif | AC-2 | 3 |
| B05 | B04 | Latih restart dan dokumentasikan pemulihan order | bukti klien, Applied dan prosedur profil CA | AC-3 | 1 |

## Consequences

**Positive** · Semua Gateway menyajikan challenge yang sama.

**Negative / tradeoffs** · Validasi bergantung pada konvergensi seluruh anggota.

**Neutral** · Jaringan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan bukti klien, Applied dan prosedur profil CA dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 15, TLS-02 dan [SCP-0045](../../scope/mandor-manager/scope.md#scp-0045).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
