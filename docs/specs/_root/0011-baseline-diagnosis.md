# 0011. Mengukur diagnosis awal di lab sintetis

**Status**: In Progress

## Summary

Siapkan lab lokal terisolasi untuk mengukur cara kerja operator sebelum ia melihat prototipe Mandor.

[SCP-0059](../../scope/_root/fondasi.md#scp-0059) · M0 · P0 · _root · CROSS-CUTTING · GA · Tracer Bullet

[PRD v1.2](../../prd.md) · 01, 25, DX-01

Prasyarat teknis · lab lokal terisolasi untuk B01. QA membekukan protokol pada B02. Operator hadir pada B03.

Area sasaran · `docs/engineering/` dan perangkat uji lokal di `tests/`.

## Requirements

**User stories**

Sebagai operator siaga saya perlu mengidentifikasi revisi dan tindakan aman berdasarkan bukti yang tersedia.

**Acceptance criteria**

- **AC-1**: Profil dan hasil pengukuran sintetis dapat direproduksi di lab lokal terisolasi tanpa akses produksi.
- **AC-2**: Sesi QA AI independen untuk eksplorasi membekukan pasangan kasus tersamar, rubrik, tenggat dan penilaian tindakan berbahaya sebelum sesi serta menyimpan kunci jawaban terpisah.
- **AC-3**: Baseline eksploratif merekam proses saat ini dari minimal satu operator manusia independen sebelum paparan prototipe, termasuk durasi, hasil tiap percobaan dan batas interpretasi.

## Decision

Ukur proses yang dipakai operator dengan kasus tersamar. Pembanding dari perkiraan tim saja tidak dapat dipakai untuk klaim relatif.

## Feature design

### B01 · Profil dan pengukuran lab

Gunakan lab lokal terisolasi dengan `approval-api` HTTP stateless sintetis, PostgreSQL berisi data dummy dan generator trafik sintetis. Jangan mengakses produksi. B01 dapat dimulai tanpa data ERP atau kehadiran operator.

Catat [profil lab](../../engineering/scp-0059-b01.md), versi komponen, parameter beban dan cara menyiapkan, menjalankan ulang serta menghentikan percobaan. Ulangi dengan konfigurasi dan data awal yang sama. Cocokkan jumlah permintaan, respons dan 5xx dengan catatan klien per jendela lima menit. Pisahkan probe. Catat latensi, kegagalan, selisih, cakupan dan batas interpretasi. Jangan mencatat rahasia, isi permintaan atau identitas pribadi. Tahan AC-1 bila isolasi atau pengulangan belum terbukti.

Pada M3, SCP-0041 B06 memerlukan keputusan pemilik ERP atas API HTTP stateless berisiko rendah, histogram permintaan nyata per lima menit saat sibuk dan sepi, baseline 5xx yang sebanding dan kecukupan sampel. Tahan B07 bila bukti atau izin belum lengkap. Trafik sintetis dan probe tidak dihitung sebagai sampel nyata. Lihat [prosedur pilot](0007-pilot-internal/index.md).

### B02 · Protokol sebelum pengukuran manusia

QA mengesahkan versi protokol dan menyimpan kunci di luar materi peserta. Catat bukti pengesahan sebelum B03. Untuk M0 dan M0b saja, sesi QA AI baru yang terpisah dari pembuat memeriksa teknis, kesetaraan dan rubrik secara privat, lalu membekukan paket secara eksplisit. Sesudah B03, QA AI menilai register privat menurut rubrik beku. Pemeriksaan otomatis tidak cukup. Sebelum setiap T29, QA manusia independen wajib mengesahkan pasangan baru. Bukti eksplorasi tidak berlaku untuk penerimaan atau klaim 10×.

QA menyiapkan pasangan insiden pada layanan setara dengan variasi nama, nomor revisi dan data. Gunakan sedikitnya empat jenis, yaitu kegagalan readiness, fungsi bisnis gagal walau siap, ACK belum pasti dan data trafik usang. Profil estimasi penerimaan memakai lima operator independen dengan empat pasangan masing-masing (20 percobaan Mandor dan 20 pembanding). Satu kegagalan dari 20 menghasilkan 95%. Bekukan jumlah dan pembagian peserta sebelum pengukuran. Bila profil berubah, laporkan penyebut aktual dan kalibrasi ulang biaya tanpa mengubah ambang KPI. Seimbangkan urutan alat semaksimal mungkin. Tetapkan batas waktu yang sama sebelum membuka kasus. Bandingkan ulang pada T29 dengan pasangan baru agar ingatan dan perubahan proses tidak menguntungkan salah satu alat.

### B03 · Baseline eksploratif

Ukur proses saat ini di lab dengan minimal satu operator manusia independen yang tidak membangun fitur dan belum melihat prototipe. Agen dan skrip tidak dapat menggantikan peserta. Tanpa sesi sah, tahan B03 dan M0b. Beri label eksploratif pada hasil.

QA menyimpan kunci, rincian insiden dan jawaban peserta di luar Git dan percakapan. Bagikan hanya rekap tersanitasi dan referensi bukti tanpa isi jawaban. Ikuti [rencana sesi M0](../../engineering/scp-0059-b01.md#rencana-sesi-m0) untuk pembanding.

Dalam register QA terbatas, catat ID peserta samaran, jenis, varian, urutan, waktu mulai, waktu identifikasi, diagnosis, persetujuan dan pulih jika relevan, bantuan, SSH, timeout serta tindakan. Tindakan berbahaya mencakup melepas port dengan status tidak pasti atau memulihkan ke skema yang tidak kompatibel. QA menyimpan kunci jawaban terpisah. Ikuti definisi penyebut, median dan kegagalan di [PRD §01](../../prd.md#01-hasil-yang-ingin-dicapai). Jangan menyimpan log pengguna atau kredensial.

**Critical test scenarios**

- AC-1 · Jalankan ulang beban yang sama. Periksa hitungan klien, pisahkan probe dan buktikan bahwa 1.000 permintaan sintetis menyumbang nol permintaan pengguna nyata.
- AC-2 · Tukar urutan alat dan pastikan rubrik, tenggat dan tingkat kesulitan tetap sama.
- AC-3 · Pertahankan percobaan timeout dalam penyebut. Tanpa pasangan benar, tandai hasil belum terukur.

## Build plan

Estimasi dalam hari orang untuk satu pelaksana. Setiap hasil adalah prasyarat tugas berikutnya.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | Lab lokal terisolasi | Ukur trafik sintetis di lab lokal terisolasi | profil, prosedur ulang dan hasil trafik sintetis | AC-1 | 1 |
| B02 | B01 | Bekukan rubrik dan pasangan insiden | protokol beku, kunci QA terpisah dan tenggat | AC-2 | 1 |
| B03 | B02 | Ukur proses saat ini bersama operator manusia independen | register eksploratif per percobaan | AC-3 | 1 |

## Consequences

Pengesahan QA dan sesi operator memerlukan koordinasi. Catat waktu tunggu terpisah.

## Follow-up

- [ ] Tautkan temuan ke T29 dan catat keputusan lanjut, ulang atau tahan beserta pemiliknya.
