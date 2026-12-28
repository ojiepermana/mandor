# 0001. Menyatukan tema dan aksesibilitas tiga aplikasi

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menyediakan kerangka publik dan privat yang konsisten dan terpisah. Tema resmi dengan tabel status ringkas menjadi pendekatan yang diusulkan. Status dan tindakan tetap terbaca dalam dua tema.

[SCP-0009](../../../scope/brand/scope.md#scp-0009) · M1 · P0 · brand · CROSS-CUTTING · GA · Tracer Bullet<br>
[PRD v1.2](../../../prd.md) · 19, 20, UI-00, UI-01, UI-02, UI-05, WEB-02<br>
Prasyarat teknis · [SCP-0005](../../_root/0003-standar-perubahan.md).<br>
Area sasaran · `packages/brand/`, `packages/web-shared/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai operator, saya perlu membaca status dan kembali ke tindakan yang sama sesudah menutup dialog, termasuk saat koneksi putus.

**Acceptance criteria**

- **AC-1**: Tiga ukuran layar pada dua tema mendukung keyboard penuh, pembaca layar, fokus terlihat dan kontras AA.
- **AC-2**: Warna tidak menjadi satu tanda tunggal. Nilai kosong tidak menjadi nol dan dialog berisiko menyebut target eksplisit.
- **AC-3**: Enam kombinasi layar dan tema menjaga fokus, kontras AA dan label status. Ketiga kerangka terpisah dapat dibangun sejak M1.

## Decision

**Chosen option**: Option 1, Tema resmi dengan tabel status ringkas. (basis: PRD 19, 20, UI-00, UI-01)

Arah desain berasal dari pilihan pengguna dan token publik @ojiepermana/angular. Brand mengatur tipografi, warna semantik, ikon dan jarak resmi. Header publik mengutamakan Mulai instalasi, navigasi Docs dan versi. Shell admin mempertahankan proyek serta environment aktif di atas judul Page. Urutan kerja mengikuti masalah, bukti, lalu tindakan aman. Tabel rapat dapat digulir dalam kontainer. Pada 390 px tampilkan status dan aksi sebelum detail, 768 px navigasi ringkas, 1440 px navigasi tetap. Gunakan ilustrasi alur dan data sintetis. Setiap grafik punya tabel dan nilai teks.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Standard definition

**Canonical pattern** · ShellApp → Page → tabel status → dialog. Situs publik memakai ShellWeb bila tersedia. **Replaces** · Salinan tema, root barrel dan impor internal. **Enforcement** · CI memeriksa subpath, kontras, fokus dan ukuran bundle. **Rollout** · Pada M1 bangun tiga kerangka dengan data contoh. Isi Website dan Docs masuk M3. **Exceptions** · Kebutuhan khusus Mandor hanya melalui wrapper lokal setelah kekurangan dicatat.

**Komponen publik.** Di bawah `@ojiepermana/angular`, gunakan `/theme/shell/app` dengan provideShellApp, `/theme/shell/web` dengan provideShellWeb, `/theme/page`, `/theme/styles`, `/navigation`, `/component/button`, `/component/dialog`, tabel dan formulir terverifikasi, serta `/chart/bar` dan `/chart/line`. Angular standalone, lazy routes, signals untuk tampilan, RxJS untuk pembatalan. Tidak ada aset pengguna nyata. Spesifikasi ini menjadi acuan desain bersama.

**Data model sketch** dan **State transitions**

Tema dan preferensi lokal. Status muat → isi, kosong, gagal atau Terputus dengan waktu terakhir. Perubahan scope membatalkan stream.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Render komponen | Lokal atau integrasi | tema, lebar, peran, status | label, fokus, navigasi dan warna | Publik memakai brand dan web-shared saja. Console memakai brand dan SDK, hak tetap diperiksa Manager. | Bila ekspor hilang, catat celah dan tahan penggunaan komponen hingga ada pembungkus lokal teruji. Kembalikan fokus ketika dialog ditutup. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Render komponen | label, fokus, navigasi dan warna | Token package brand, izin dari Manager, rute aktif dan state signal |
| Verifikasi | laporan aksesibilitas dan inventaris komponen | Bukti B01–B04 untuk T13, T25, T27. Saat penerimaan, sertakan candidate_id, kasus, putaran dan hasil klien serta inventaris sebelum dan sesudah yang telah disaring. |

**Key invariants** · Warna tidak menjadi satu tanda tunggal. Nilai kosong tidak menjadi nol dan dialog berisiko menyebut target eksplisit.

**Security model** · Publik memakai brand dan web-shared saja. Console memakai brand dan SDK, hak tetap diperiksa Manager.

**Failure modes** · Bila ekspor hilang, catat celah dan tahan penggunaan komponen hingga ada pembungkus lokal teruji. Kembalikan fokus ketika dialog ditutup.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan label, fokus, navigasi dan warna sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Uji keyboard, pembaca layar dan kontras AA pada 390, 768 dan 1440 px di kedua tema. Verifikasi navigasi pada kerangka publik dan privat.
- AC-2 · Buka dialog dari keyboard, batalkan, putus stream dan periksa fokus serta teks waktu.
- AC-3 · T13, T25, T27 · Bangun tiga kerangka dari checkout bersih. Di tiap lebar dan tema, buka dialog dengan keyboard, batalkan dan pastikan fokus kembali. Putuskan data uji dan dengarkan label waktu terakhir. Periksa bahwa kedua hasil publik bebas SDK privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/brand/0001-bahasa-tampilan/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0005 | Petakan token dan komposisi shell | pedoman tema brand | AC-1 | 1 |
| B02 | B01 | Hubungkan halaman contoh per target | tiga shell terpisah | AC-1 | 2 |
| B03 | B02 | Uji urutan fokus dan pembacaan status usang | matriks fokus, waktu dan label status | AC-2 | 1 |
| B04 | B03 | Periksa tiga hasil build dan enam kombinasi layar | laporan aksesibilitas dan inventaris komponen | AC-3 | 1 |

## Consequences

**Positive** · Status dan tindakan tetap terbaca dalam dua tema.

**Negative / tradeoffs** · Perubahan token perlu diuji pada tiga target.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan laporan aksesibilitas dan inventaris komponen dalam tinjauan GA dan catatan rilis.
