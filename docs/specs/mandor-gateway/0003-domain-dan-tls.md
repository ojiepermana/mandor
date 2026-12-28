# 0003. Melayani HTTPS dengan sertifikat impor

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengikat domain terverifikasi ke sertifikat yang dapat diganti tanpa mengganggu domain lain. Kunci terpisah dari snapshot rute menjadi pendekatan yang diusulkan. Material TLS hanya sampai ke Gateway berwenang.

[SCP-0024](../../scope/mandor-gateway/scope.md#scp-0024) · M2 · P0 · mandor-gateway · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 15, TLS-01, GW-02<br>
Prasyarat teknis · [SCP-0019](../mandor-manager/0004-versi-secret.md), [SCP-0023](0002-snapshot-dan-rute.md).<br>
Area sasaran · `crates/mandor-gateway/`, `crates/mandor-manager/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Jaringan menangani bagian ini di `mandor-gateway`. Mengikat domain terverifikasi ke sertifikat yang dapat diganti tanpa mengganggu domain lain.

Target M2 memerlukan bukti pada batas komponen ini. Rotasi sah mempertahankan koneksi. Setelah restart, kedua domain memakai pasangan rute dan sertifikat sesuai penanda aktif. Nama asing dan sertifikat kedaluwarsa tertolak.

## Requirements

**User stories**

Sebagai operator, saya ingin melayani HTTPS dengan sertifikat impor. Tujuan saya adalah mengikat domain terverifikasi ke sertifikat yang dapat diganti tanpa mengganggu domain lain.

**Acceptance criteria**

- **AC-1**: Kedua domain sah menjawab HTTPS dan rotasi A tidak mengubah koneksi yang sudah terbentuk atau sertifikat B.
- **AC-2**: SNI asing, Host tidak sesuai, chain tidak sah dan sertifikat kedaluwarsa tertolak.
- **AC-3**: Rotasi sah mempertahankan koneksi. Setelah restart, kedua domain memakai pasangan rute dan sertifikat sesuai penanda aktif. Nama asing dan sertifikat kedaluwarsa tertolak.

## Options considered

### Option 1: Kunci terpisah dari snapshot rute

**Pros**: Material TLS hanya sampai ke Gateway berwenang. (basis: PRD 15, TLS-01, GW-02)

**Cons**: Aktivasi harus menunggu dua jenis data.

### Option 2: Distribusi bundle rute dan kunci bersama

**Pros**: Satu unit distribusi. (basis: perbandingan terhadap PRD 15)

**Cons**: Kunci ikut tersebar dalam catatan perubahan rute.

## Decision

**Chosen option**: Option 1, Kunci terpisah dari snapshot rute. (basis: PRD 15, TLS-01, GW-02)

Verifikasi domain publik dengan tantangan TXT dari Manager atau gunakan zona internal yang disahkan admin. POST /domains/{id}/certificates menerima chain dan key melalui HTTPS. Validasi pasangan, SAN, masa berlaku dan trust store. Kirim material terenkripsi melalui kanal terpisah ke identitas mTLS yang diizinkan. Pingora memakai hasil M0 dengan minimum TLS 1.2 dan preferensi 1.3. SNI memilih pasangan menurut penanda aktivasi per domain SCP-0002. Host harus sesuai kebijakan nama, tanpa fallback sertifikat global.

## Rationale

Material TLS hanya sampai ke Gateway berwenang. Pilihan ini penting pada M2 karena mengikat domain terverifikasi ke sertifikat yang dapat diganti tanpa mengganggu domain lain. Distribusi bundle rute dan kunci bersama juga layak dipertimbangkan. Kunci ikut tersebar dalam catatan perubahan rute.

## Feature design

**Aktivasi bersama.** Kandidat snapshot dan material sertifikat boleh tiba dalam urutan apa pun. Ikuti [SCP-0002](0001-rotasi-dua-domain.md). Validasi dan simpan kedua bagian, tulis penanda persisten pasangan yang cocok, tukar referensi memori lalu konfirmasi versi aktif melalui Applied. Saat restart, pulihkan hanya pasangan aktif yang sah. Jika salah satu belum tersedia, tahan kandidat, laporkan penyebab sebelum tenggat ACK dan pertahankan pasangan sah lama. Uji kedua urutan dan restart di antaranya.

### Batas kepercayaan sertifikat

Saat ACME ditambahkan pada [SCP-0045](../mandor-manager/0011-pembaruan-sertifikat.md), kaitkan versi sertifikat dengan profil penerbit, domain dan trust store yang disetujui. Terapkan pemeriksaan profil terhadap jalur impor, pemulihan maupun pembaruan. Materi staging tidak boleh menggantikan pasangan aktif produksi. Laporkan alasan penolakan tanpa nilai kunci.

**Data model sketch** dan **State transitions**

Domain pending → terverifikasi → aktif atau kedaluwarsa. certificates menyimpan domain_id, versi, SAN, not_after dan referensi kunci. Snapshot hanya memuat ID versi.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/domains | POST | host, listener, environment_id | domain_id, status verifikasi, versi sertifikat | Pemilik proyek berizin rute dan admin zona. Private key tidak tersedia pada API baca. | Tolak pasangan salah sebelum aktivasi, pertahankan versi lama yang sah. Jika semua kedaluwarsa, hentikan handshake nama tersebut. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/domains | domain_id, status verifikasi, versi sertifikat | TXT DNS atau zona admin, metadata chain dan ACK Gateway |
| Verifikasi | matriks pasangan aktif dari klien dan ACK | Bukti B01, B02, B03, B04 dan bukti lokal terkait T10. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · SNI asing, Host tidak sesuai, chain tidak sah dan sertifikat kedaluwarsa tertolak.

**Security model** · Pemilik proyek berizin rute dan admin zona. Private key tidak tersedia pada API baca.

**Failure modes** · Tolak pasangan salah sebelum aktivasi, pertahankan versi lama yang sah. Jika semua kedaluwarsa, hentikan handshake nama tersebut.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan domain_id, status verifikasi, versi sertifikat sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Hubungkan dua domain terverifikasi dan putar sertifikat A saat trafik aktif. Periksa sidik sertifikat A pada koneksi baru, koneksi lama A tetap hidup dan B tetap sama.
- AC-2 · Ulangi matriks M0 memakai distribusi Manager, cabut akses satu Gateway dan pastikan material baru tidak dikirim ke sana. Uji SNI, Host dan pasangan kedaluwarsa.
- AC-3 · T10 · Balik urutan pengiriman snapshot dan material TLS. Matikan Gateway di setiap sisi commit, pertukaran memori dan Applied. Bandingkan sidik sertifikat serta identitas backend dari dua klien dengan penanda dan ACK setelah restart. Jika sertifikat A kedaluwarsa saat mati, tolak handshake A dan periksa B masih dilayani.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-gateway/0003-domain-dan-tls.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0019, SCP-0023 | Tambah relasi domain dan sertifikat | kepemilikan domain tersimpan | AC-1 | 1 |
| B02 | B01 | Validasi TXT dan impor pasangan | rantai dan SAN sesuai | AC-1 | 2 |
| B03 | B02 | Distribusikan referensi dan aktifkan SNI | dua handshake sah | AC-1 | 2 |
| B04 | B03 | Uji rotasi dan kedaluwarsa | penolakan tanpa salah sertifikat | AC-2 | 2 |
| B05 | B04 | Verifikasi pemulihan dan tulis prosedur rotasi | matriks pasangan aktif dari klien dan ACK | AC-3 | 1 |

## Consequences

**Positive** · Material TLS hanya sampai ke Gateway berwenang.

**Negative / tradeoffs** · Aktivasi harus menunggu dua jenis data.

**Neutral** · Jaringan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan dan jejak aktivasi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 15, TLS-01, GW-02 dan [SCP-0024](../../scope/mandor-gateway/scope.md#scp-0024).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Dokumentasi Pingora](https://docs.rs/pingora/latest/pingora/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
