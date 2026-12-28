# 0001. Mengganti sertifikat satu dari dua domain saat trafik aktif

**Date**: 2026-12-27  
**Status**: Accepted

## Summary

Menguji isolasi domain serta kesinambungan koneksi. Rotasi di memori per nama domain menjadi pendekatan yang diusulkan. Satu domain bisa diperbarui tanpa mengganggu koneksi lain.

[SCP-0002](../../scope/mandor-gateway/scope.md#scp-0002) · M0 · P0 · mandor-gateway · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 14, 15, 32, GW-01, GW-02, TLS-01<br>
Prasyarat teknis · profil lab terisolasi, akses uji dan izin pemilik sarana.<br>
Area sasaran · `crates/mandor-gateway/`, `tests/contract/`.

[Hasil lab lokal 28 Desember 2026](../../scope/index/SCP-0002/final-report.md) mencakup keputusan kompatibilitas M0. Profil Kiri Linux arm64 menggantikan VM Proxmox untuk percobaan ini.

## Context

Tim Jaringan menangani bagian ini di `mandor-gateway`. Menguji isolasi domain serta kesinambungan koneksi.

Belum ada bukti kemampuan di sistem sasaran. Hasil pengamatan harus dapat diulang sebelum konfigurasi dipakai.

## Requirements

**User stories**

Sebagai operator, saya ingin mengganti sertifikat satu dari dua domain saat trafik aktif. Tujuan saya adalah menguji isolasi domain serta kesinambungan koneksi.

**Acceptance criteria**

- **AC-1**: Semua koneksi baru ke A sesudah aktivasi mendapat sertifikat baru dan seluruh koneksi B tetap memakai sertifikat B.
- **AC-2**: SNI asing, pasangan salah dan sertifikat kedaluwarsa ditolak. Rotasi normal tidak menyebabkan salah tujuan atau putus koneksi. Crash tidak boleh mengaktifkan pasangan parsial.
- **AC-3**: Rotasi A mempertahankan koneksi dan sertifikat B. Setelah crash, klien hanya melihat pasangan rute dan sertifikat yang disahkan, dan ACK cocok dengan pasangan aktif.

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

**Satu titik commit untuk rute dan sertifikat pada B04.** Kedua bagian boleh tiba dalam urutan apa pun. Validasi dan simpan kandidat lengkap secara tahan gagal. Periksa versi dasar di bawah kunci aktivasi grup dan tahan sejenak handshake serta pemilihan rute baru yang terdampak. Koneksi dan permintaan berjalan tetap memegang referensinya. Tulis satu penanda persisten secara atomik untuk grup, epoch, versi, checksum snapshot dan versi sertifikat per domain. Ini titik commit. Ganti referensi memori ke pasangan yang sama, buka kembali akses lalu kirim Applied setelah membaca versi aktif. Domain B yang tidak berubah tetap memakai sertifikat B. Jika gagal setelah commit, tahan akses terdampak sampai memori sesuai dengan penanda.

Saat restart, baca hanya pasangan yang ditunjuk penanda. Sebelum commit gunakan pasangan lama, setelah commit gunakan yang baru meskipun ACK hilang. Jangan buka trafik tanpa snapshot sah. Tolak handshake nama yang sertifikatnya tidak sah. Ulangi pengiriman versi dan checksum identik untuk mengonfirmasi keadaan aktual tanpa aktivasi ganda. M0 memakai snapshot lab dan penerima ACK tiruan. Ulangi T10 pada distribusi Manager di M2.

**Data model sketch** dan **State transitions**

Kandidat per nama dan versi. Validasi pasangan → simpan → commit penanda → tukar referensi → konfirmasi. Penolakan sebelum commit mempertahankan versi aktif.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Lab listener Pingora | Lokal atau integrasi | nama, rantai, referensi kunci, rute | sertifikat aktif, kode HTTP, putus koneksi | Kunci uji terpisah dari rute. Hanya Gateway lab dapat membacanya. | Jaringan menahan konfigurasi produksi jika ada salah rute, putus akibat rotasi atau kunci salah diterima. Uji backend TLS alternatif dengan matriks sama sebelum mengusulkan penggantian. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Lab listener Pingora | sertifikat aktif, kode HTTP, putus koneksi | Transkrip handshake klien, identitas backend, penghitung koneksi dan catatan aktivasi |
| Verifikasi | matriks rotasi dan crash T10 lab | Bukti B01, B02, B03, B04 dan bukti lokal terkait T10. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Tidak ada salah tujuan atau putus akibat rotasi. SNI asing, pasangan salah dan sertifikat kedaluwarsa tidak pernah dilayani.

**Security model** · Kunci uji terpisah dari rute. Hanya Gateway lab dapat membacanya.

**Failure modes** · Jaringan menahan konfigurasi produksi jika ada salah rute, putus akibat rotasi atau kunci salah diterima. Uji backend TLS alternatif dengan matriks sama sebelum mengusulkan penggantian.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan sertifikat aktif, kode HTTP, putus koneksi sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Selama trafik A dan B, bandingkan sidik sertifikat baru A dan identitas backend dengan klien yang mempertahankan koneksi lama. Konfirmasi B tidak berubah.
- AC-2 · Uji nama tidak dikenal, Host ambigu, pasangan salah dan sertifikat kedaluwarsa. Verifikasi penolakan serta kelangsungan pasangan sah sebelumnya.
- AC-3 · T10 · Untuk kedua urutan kedatangan, matikan Gateway sebelum dan sesudah penulisan penanda, pertukaran memori dan pengiriman ACK. Setelah tiap restart, cocokkan penanda, identitas backend dari klien, sidik sertifikat A dan B serta ACK hasil sinkronisasi. Pisahkan putus saat crash dari uji rotasi normal.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-gateway/0001-rotasi-dua-domain.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | Lab siap | Catat versi dan hubungkan dua nama lab | dua respons dengan identitas pembeda | AC-1 | 1 |
| B02 | B01 | Putar A di bawah beban dan ukur koneksi | jejak handshake serta kontinuitas A dan B | AC-1 | 2 |
| B03 | B02 | Uji ketidakcocokan nama, masa berlaku dan kunci | matriks penolakan TLS | AC-2 | 1 |
| B04 | B03 | Matikan proses di setiap batas aktivasi bersama | jejak penanda, pasangan aktif dan ACK dua urutan | AC-2 | 2 |
| B05 | B04 | Bandingkan pemulihan dari sisi klien dan tulis prosedur | matriks rotasi dan crash T10 lab | AC-3 | 1 |

## Consequences

**Positive** · Satu domain bisa diperbarui tanpa mengganggu koneksi lain.

**Negative / tradeoffs** · Aktivasi dan penyimpanan harus tetap selaras saat proses mati.

**Neutral** · Jaringan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [x] Pemilik Jaringan mencatat versi, cakupan lulus, kegagalan dan keputusan sebelum fondasi disetujui untuk implementasi.

## References

**Project sources** · [PRD v1.2](../../prd.md), 14, 15, 32, GW-01, GW-02, TLS-01 dan [SCP-0002](../../scope/mandor-gateway/scope.md#scp-0002).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Dokumentasi Pingora](https://docs.rs/pingora/latest/pingora/). Cakupan sumber sebatas mekanisme, versi yang diuji tercantum di laporan lab.
