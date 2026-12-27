# 0001. Mengganti sertifikat satu dari dua domain saat trafik aktif

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menguji isolasi domain serta kesinambungan koneksi. Rotasi di memori per nama domain menjadi pendekatan yang diusulkan. Satu domain bisa diperbarui tanpa mengganggu koneksi lain.

[SCP-0002](../../scope/mandor-gateway/scope.md#scp-0002) · M0 · P0 · mandor-gateway · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 14, 15, 32, GW-01, TLS-01  
Prasyarat teknis · profil lab terisolasi, akses uji dan izin pemilik sarana.  
Area sasaran · `crates/mandor-gateway/`, `tests/contract/`.

Rencana percobaan. Belum ada hasil. Batasnya lab sintetis dan keputusan kompatibilitas.

## Context

Tim Jaringan menangani bagian ini di `mandor-gateway`. Menguji isolasi domain serta kesinambungan koneksi.

Belum ada bukti kemampuan di sistem sasaran. Hasil pengamatan harus dapat diulang sebelum konfigurasi dipakai.

## Requirements

**User stories**

Sebagai operator, saya ingin mengganti sertifikat satu dari dua domain saat trafik aktif. Tujuan saya adalah menguji isolasi domain serta kesinambungan koneksi.

**Acceptance criteria**

- **AC-1**: Semua koneksi baru ke A sesudah aktivasi mendapat sertifikat baru dan seluruh koneksi B tetap memakai sertifikat B.
- **AC-2**: Tidak ada salah tujuan atau putus akibat rotasi. SNI asing, pasangan salah dan sertifikat kedaluwarsa tidak pernah dilayani.
- **AC-3**: Rotasi tidak memutus koneksi yang sudah terbentuk, domain kedua tetap sama dan kunci salah ditolak.

## Options considered

### Option 1: Rotasi di memori per nama domain

**Pros**: Satu domain bisa diperbarui tanpa mengganggu koneksi lain. (basis: PRD 14, 15, 32, GW-01)

**Cons**: Aktivasi dan penyimpanan harus tetap selaras saat proses mati.

### Option 2: Memuat ulang satu kumpulan sertifikat

**Pros**: Satu paket mudah diperiksa sebelum aktivasi. (basis: perbandingan terhadap PRD 14)

**Cons**: Lebih sulit membatasi dampak satu berkas yang salah.

## Decision

**Chosen option**: Option 1, Rotasi di memori per nama domain. (basis: PRD 14, 15, 32, GW-01)

VM Linux Proxmox dengan Pingora, dua nama lab berbeda, satu listener, dua backend pembeda, CA uji dan klien terpisah. Kandidat awal OpenSSL. Rekam fitur kompilasi, versi, rantai, SAN dan sidik sertifikat publik. Jalankan TLS 1.2 dan 1.3, akses HTTP dan HTTPS, 100 permintaan per detik terbagi rata selama lima menit. Pertahankan satu koneksi tiap nama. Setelah pemanasan ganti sertifikat A, ulangi dengan pasangan salah lalu kedaluwarsa. Uji sambungan baru, Host ambigu, SNI asing, kesesuaian nama dan pemulihan proses dari aktivasi terakhir. Ambang beban ini usulan lab, pengukuran NFR terpisah.

## Rationale

Satu domain bisa diperbarui tanpa mengganggu koneksi lain. Pilihan ini penting pada M0 karena menguji isolasi domain serta kesinambungan koneksi. Memuat ulang satu kumpulan sertifikat juga layak dipertimbangkan. Lebih sulit membatasi dampak satu berkas yang salah.

## Feature design

**Bukti B04.** Setelah kandidat tervalidasi tersimpan, kunci aktivasi per domain, blokir sejenak handshake baru untuk nama itu, lalu tulis penanda versi aktif secara atomik dan tahan gagal. Ini titik commit. Perbarui referensi memori, buka kembali handshake lalu konfirmasi. Uji proses mati sebelum dan sesudah commit. Recovery hanya memuat penanda persisten yang sertifikatnya masih sah. Jika tidak sah, tolak handshake domain tersebut.

**Data model sketch** dan **State transitions**

Kandidat per nama dan versi. Validasi → simpan → aktif → konfirmasi. Kandidat gagal mempertahankan versi aktif.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Lab listener Pingora | Lokal atau integrasi | nama, rantai, referensi kunci, rute | sertifikat aktif, kode HTTP, putus koneksi | Kunci uji terpisah dari rute. Hanya Gateway lab dapat membacanya. | Jaringan menahan konfigurasi produksi jika ada salah rute, putus akibat rotasi atau kunci salah diterima. Uji backend TLS alternatif dengan matriks sama sebelum mengusulkan penggantian. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Lab listener Pingora | sertifikat aktif, kode HTTP, putus koneksi | Transkrip handshake klien, identitas backend, penghitung koneksi dan catatan aktivasi |
| Verifikasi | batas dukungan dan prosedur rotasi | Bukti B01, B02, B03, B04 dan bukti lokal terkait T10 |

**Key invariants** · Tidak ada salah tujuan atau putus akibat rotasi. SNI asing, pasangan salah dan sertifikat kedaluwarsa tidak pernah dilayani.

**Security model** · Kunci uji terpisah dari rute. Hanya Gateway lab dapat membacanya.

**Failure modes** · Jaringan menahan konfigurasi produksi jika ada salah rute, putus akibat rotasi atau kunci salah diterima. Uji backend TLS alternatif dengan matriks sama sebelum mengusulkan penggantian.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan sertifikat aktif, kode HTTP, putus koneksi sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Catat versi dan hubungkan dua nama lab. Periksa dua respons dengan identitas pembeda.
- AC-2 · Coba kembali kandidat rusak setelah proses hidup lagi. Klien harus tetap menerima pasangan sah terakhir bila masih berlaku.
- AC-3 · Tinjau bukti lab sebelum mengusulkan konfigurasi untuk T10. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-gateway/0001-rotasi-dua-domain.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | Lab siap | Catat versi dan hubungkan dua nama lab | dua respons dengan identitas pembeda | AC-1 | 1 |
| B02 | B01 | Putar A di bawah beban dan ukur koneksi | jejak handshake serta kontinuitas A dan B | AC-1 | 2 |
| B03 | B02 | Uji ketidakcocokan nama, masa berlaku dan kunci | matriks penolakan TLS | AC-2 | 1 |
| B04 | B03 | Pulihkan proses setelah aktivasi | catatan pemilihan versi terakhir | AC-2 | 1 |
| B05 | B04 | Tinjau laporan dan dokumentasikan keputusan | batas dukungan dan prosedur rotasi | AC-3 | 1 |

## Consequences

**Positive** · Satu domain bisa diperbarui tanpa mengganggu koneksi lain.

**Negative / tradeoffs** · Aktivasi dan penyimpanan harus tetap selaras saat proses mati.

**Neutral** · Jaringan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Pemilik Jaringan mencatat versi, cakupan lulus, kegagalan dan keputusan sebelum fondasi disetujui untuk implementasi.

## References

**Project sources** · [PRD v1.1](../../prd.md), 14, 15, 32, GW-01, TLS-01 dan [SCP-0002](../../scope/mandor-gateway/scope.md#scp-0002).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Dokumentasi Pingora](https://docs.rs/pingora/latest/pingora/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
