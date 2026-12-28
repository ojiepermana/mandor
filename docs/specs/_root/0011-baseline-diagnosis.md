# 0011. Mengukur diagnosis awal dan memilih calon pilot

**Status**: Proposed

## Summary

Menyiapkan pembanding yang adil dan memeriksa apakah trafik API cukup untuk keputusan pilot.

[SCP-0059](../../scope/_root/fondasi.md#scp-0059) · M0 · P0 · _root · CROSS-CUTTING · GA · Tracer Bullet

[PRD v1.2](../../prd.md) · 01, 27, 32, DX-01, MIG-02

Prasyarat teknis · profil lab acuan, pemilik ERP dan operator penguji.

Area sasaran · `docs/engineering/`.

## Requirements

**User stories**

Sebagai operator siaga saya perlu mengidentifikasi revisi dan tindakan aman berdasarkan bukti yang tersedia.

**Acceptance criteria**

- **AC-1**: Pemilik menetapkan API HTTP stateless, profil trafik dan keputusan kecukupan sampel.
- **AC-2**: QA menyepakati pasangan kasus, rubrik, timeout dan penilaian tindakan berbahaya sebelum sesi.
- **AC-3**: Baseline proses saat ini memuat durasi, hasil setiap percobaan dan batas interpretasi.

## Decision

Ukur proses yang dipakai operator dengan kasus tersamar. Pembanding dari perkiraan tim saja tidak dapat dipakai untuk klaim relatif.

## Feature design

### Protokol sebelum melihat hasil

Pemilik ERP menyerahkan histogram agregat per lima menit, periode sibuk dan sepi serta baseline 5xx pada jendela sebanding. Jangan mengakses produksi untuk percobaan. Usulan 100 permintaan nyata per lima menit perlu divalidasi. Bila layanan hanya menerima 50 per jendela, pilih calon lain atau sahkan metode sampel yang memadai sebelum cutover. Tanpa bukti cukup, catat blocker pilot. Simulasi tetap dapat berlangsung bila rubrik dan baseline operator tersedia.

QA menyiapkan pasangan insiden pada layanan setara dengan variasi nama, nomor revisi dan data. Gunakan sedikitnya empat jenis, yaitu kegagalan readiness, fungsi bisnis gagal walau siap, ACK belum pasti dan data trafik usang. Profil estimasi penerimaan memakai lima operator independen dengan empat pasangan masing-masing (20 percobaan Mandor dan 20 pembanding). Satu kegagalan dari 20 menghasilkan 95%. Bekukan jumlah dan pembagian peserta sebelum pengukuran. Bila profil berubah, laporkan penyebut aktual dan kalibrasi ulang biaya tanpa mengubah ambang KPI. Seimbangkan urutan alat semaksimal mungkin. Tetapkan batas waktu yang sama sebelum membuka kasus. Baseline awal untuk M0b bisa memakai satu operator dan harus diberi label eksploratif. Bandingkan ulang pada T29 dengan pasangan baru agar ingatan dan perubahan proses tidak menguntungkan salah satu alat.

Catat ID peserta samaran, jenis, varian, urutan, waktu mulai, waktu identifikasi, diagnosis, persetujuan dan pulih jika relevan, bantuan, SSH, timeout serta tindakan. Tindakan berbahaya mencakup melepas port dengan status tidak pasti atau memulihkan ke skema yang tidak kompatibel. QA menyimpan kunci jawaban terpisah. Ikuti definisi penyebut, median dan kegagalan di [PRD §01](../../prd.md#01-hasil-yang-ingin-dicapai). Jangan menyimpan log pengguna atau kredensial.

**Critical test scenarios**

- AC-1 · Bandingkan 50 permintaan nyata dan 1.000 sampel sintetis. Hanya seri nyata masuk keputusan sampel pengguna.
- AC-2 · Tukar urutan alat dan pastikan rubrik, tenggat dan tingkat kesulitan tetap sama.
- AC-3 · Pertahankan percobaan timeout dalam penyebut. Tanpa pasangan benar, tandai hasil belum terukur.

## Build plan

Estimasi dalam hari orang untuk satu pelaksana. Setiap hasil adalah prasyarat tugas berikutnya.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | Profil dan operator | Tinjau calon API dan histogram trafik | profil tersanitasi dan keputusan sampel | AC-1 | 1 |
| B02 | B01 | Bekukan rubrik dan pasangan insiden | kunci jawaban, jenis dan batas waktu | AC-2 | 1 |
| B03 | B02 | Ukur cara kerja saat ini | register baseline per percobaan | AC-3 | 1 |

## Consequences

Sesi operator dan data agregat memerlukan koordinasi. Catat waktu tunggu terpisah.

## Follow-up

- [ ] Tautkan temuan ke T29 dan catat keputusan lanjut, ulang atau tahan beserta pemiliknya.
