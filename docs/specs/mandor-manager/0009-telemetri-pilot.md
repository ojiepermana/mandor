# 0009. Menelusuri insiden lewat log dan metrik terbatas

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif. Log lokal terbatas dengan agregat terpusat menjadi pendekatan yang diusulkan. Log padat tidak mengambil kapasitas kendali.

[SCP-0033](../../scope/mandor-manager/scope.md#scp-0033) · M3 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 01, 25, OBS-01, OBS-02, OBS-03, RPC-03, CLI-03, DX-01, OBS-04<br>
Prasyarat teknis · [SCP-0028](../mandor-console/0003-linimasa-https.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-agent/`, `crates/mandor-cli/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Operasi menangani bagian ini di `mandor-manager`. Menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif.

Target M3 memerlukan bukti pada batas komponen ini. Kedua klien menyajikan revisi, waktu bukti dan langkah aman yang sama. Nol trafik hanya tampil dari data lengkap dan segar. Diagnosis tanpa bukti cukup menyebut pemeriksaan yang masih diperlukan.

## Requirements

**User stories**

Sebagai operator, saya ingin menelusuri insiden lewat log dan metrik terbatas. Tujuan saya adalah menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif.

**Acceptance criteria**

- **AC-1**: Penghitung per revisi dan slot cocok dengan respons klien saat versi bercampur. Replay tidak menggandakan hasil. Satu gangguan membuka satu insiden dengan penanda pulih.
- **AC-2**: Banjir log tidak menahan heartbeat. Batas simpan dan stream ditegakkan. Laporan hilang atau berumur lebih dari 15 detik terlihat usang. Disk penuh tidak membolehkan mutasi tanpa jurnal.
- **AC-3**: Kedua klien menyajikan revisi, waktu bukti dan langkah aman yang sama. Nol trafik hanya tampil dari data lengkap dan segar. Diagnosis tanpa bukti cukup menyebut pemeriksaan yang masih diperlukan.

## Options considered

### Option 1: Log lokal terbatas dengan agregat terpusat

**Pros**: Log padat tidak mengambil kapasitas kendali. (basis: PRD 25, OBS-01, OBS-02, OBS-03)

**Cons**: Baris lama dapat hilang dan memerlukan tanda Gap.

### Option 2: Semua stdout di Manager

**Pros**: Pencarian lintas host sederhana. (basis: perbandingan terhadap PRD 25)

**Cons**: Lonjakan keluaran membebani database kendali.

## Decision

**Chosen option**: Option 1, Log lokal terbatas dengan agregat terpusat. (basis: PRD 25, OBS-01, OBS-02, OBS-03)

Redaksi sebelum simpan. Ring buffer per service maksimum 24 jam atau 100 MiB, batas host profil lab 1 GiB dapat diturunkan pemilik. Log CLI --follow memakai satu objek per baris, --tail maksimal 1000, pause serta Gap berbasis seq. Maksimum 10 stream per pengguna. Manager menyimpan event 90 hari, audit 365 hari dan metrik per menit 14 hari. P0 pemangkasan operasional terkontrol, P1 otomatis. Rekam umur job, retry, selisih replica, durasi tahap, heartbeat, uptime, CPU, RAM, disk, crash, Ready, RPS, p50/p95/p99, 4xx, 5xx, TLS, ACK dan koneksi drain.

## Rationale

Log padat tidak mengambil kapasitas kendali. Pilihan ini penting pada M3 karena menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif. Semua stdout di Manager juga layak dipertimbangkan. Lonjakan keluaran membebani database kendali.

## Feature design

**Ambang.** Peringatan saat offline 60 detik, disk di atas 80% selama lima menit, TLS tersisa 14 hari atau job tanpa kemajuan lima menit. Kritis saat upstream sehat nol selama 15 detik, TLS tersisa tiga hari atau 5xx melebihi 5% pada sedikitnya 100 request selama lima menit. Gunakan jumlah error dibagi seluruh request pada jendela yang sama. Alarm pulih ketika kondisi tidak lagi terpenuhi dan observasi lengkap serta segar.

Untuk pengalihan [SCP-0040](../_root/0006-migrasi-percontohan.md), pisahkan penghitung berdasarkan jalur dan asal trafik yang ditetapkan sumber uji tepercaya. Hitung selisih persentase 5xx terhadap baseline pengguna. Kenaikan lebih dari satu poin persentase selama lima menit dengan sampel memadai memicu prosedur kembali walaupun ambang peringatan kritis 5% belum tercapai.

### Agregat dan diagnosis per revisi

Gunakan laporan [SCP-0023](../mandor-gateway/0002-snapshot-dan-rute.md) sejak M2. Untuk riwayat M3, simpan cuplikan jendela pada batas menit sesuai retensi agregat dan tandai cakupannya. Angka dari jendela lima menit yang saling tumpang tindih tidak boleh dijumlahkan. Untuk keputusan langsung, pakai laporan mutakhir setiap lima detik, terpisah dari antrean kendali.

- Deduplikasi berdasarkan Gateway, epoch, identitas proses dan seq. Gabungkan hanya laporan terbaru tiap anggota yang melayani jendela UTC yang sama. Pertahankan identitas revisi saat pemilihan tujuan sampai permintaan selesai. Bila cakupan terputus, tandai data parsial hingga ada laporan lengkap.
- Pisahkan `user`, `synthetic` dan `probe` per layanan, revisi dan slot. Gunakan `forwarded` untuk permintaan yang diteruskan, `responses` untuk respons aplikasi dan `app_5xx` untuk bagian respons aplikasi yang gagal. `gateway_errors` mencatat kegagalan Gateway. Tanpa tujuan terpilih, pertahankan kegagalan pada tingkat rute. `last_response_at` boleh kosong. `observed_at` menunjukkan waktu observasi.
- Jika laporan hilang atau lebih tua dari 15 detik, tampilkan cakupan dan waktu bukti terakhir. Jangan menyatakan nol atau menutup insiden atas dasar data usang. Jika laporan lengkap dan segar tetapi penyebut nol, tampilkan bahwa rasio belum tersedia. Saat migrasi, hitung 5xx aplikasi serta 5xx yang dihasilkan Gateway masing-masing satu kali terhadap seluruh permintaan kelas dan jalur yang sama.
- Pada kontrak inspeksi [SCP-0025](0005-rilis-dua-slot/index.md), gunakan aturan deterministik untuk membedakan gangguan proses, kesiapan, rute, fungsi bisnis dan ketidaklengkapan data. Isi `diagnosis.code`, `evidence`, `next_action` serta `observed_at`. Kaitkan alasan dengan bukti yang diizinkan dan kelayakan rollback. Rekomendasi tidak menjalankan operasi. Untuk T29, simpan jawaban operator dan waktu secara terpisah dari hasil teknis.

**Data model sketch** dan **State transitions**

Insiden unik per jenis dan resource saat terbuka. Normal → peringatan atau kritis → pulih. Cuplikan lokal memiliki stream_id dan seq.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/services/{id}/logs | GET | tail, cursor, follow | baris teredaksi, Gap, waktu terakhir | Izin log per service saat buka dan selama stream. Auditor hanya ekspor audit. | 429 pada stream berlebih. Disk penuh membekukan mutasi yang tidak dapat dijurnal. Pisahkan antrean kendali dan putus konsumen log lambat. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/services/{id}/logs | baris teredaksi, Gap, waktu terakhir | Spool Agent dan jumlah seq terlewat. Korelasikan lewat peristiwa tersanitasi tanpa menjadikan request_id sebagai label metrik |
| Verifikasi | jejak waktu, alasan dan langkah tanpa mutasi | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T06, T14, T15, T22, T29 |

**Key invariants** · Banjir log tidak menahan heartbeat. Batas simpan dan stream ditegakkan. Laporan hilang atau berumur lebih dari 15 detik terlihat usang. Disk penuh tidak membolehkan mutasi tanpa jurnal.

**Security model** · Izin log per service saat buka dan selama stream. Auditor hanya ekspor audit.

**Failure modes** · 429 pada stream berlebih. Disk penuh membekukan mutasi yang tidak dapat dijurnal. Pisahkan antrean kendali dan putus konsumen log lambat.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan baris teredaksi, Gap, waktu terakhir sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Kirim 100 permintaan lab saat dua revisi aktif, putar rute sebelum seluruh respons selesai lalu ulangi satu laporan. Cocokkan tiap kelas dengan hasil klien dan pastikan insiden yang sama hanya terbuka satu kali sampai pulih.
- AC-2 · Hentikan satu Worker ketika log sintetis membanjir, penuhkan disk dan coba buka stream ke-11. Verifikasi Gap, heartbeat node lain, 429 dan penahanan mutasi. Setelah sinkronisasi, periksa jurnal dan waktu pemulihan.
- AC-3 · T06, T14, T15, T22, T29 · Bandingkan CLI dan Console saat hanya ada probe, saat laporan hilang dan saat data berusia 16 detik. Minta operator menyebut revisi atau batas informasi, waktu bukti dan tindakan aman. Pastikan inspeksi tidak membuat job.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0009-telemetri-pilot.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0028 | Hubungkan agregat per revisi dan deduplikasi laporan | penghitung lima menit cocok dengan klien | AC-1 | 2 |
| B02 | B01 | Batasi dan redaksi spool | buffer lokal dengan batas host | AC-1 | 2 |
| B03 | B02 | Hubungkan live tail dan CLI | Gap dan batas pengguna terlihat | AC-1 | 2 |
| B04 | B03 | Evaluasi ambang serta deduplikasi | satu insiden dan status pulih | AC-1 | 2 |
| B05 | B04 | Uji banjir log, disk penuh dan laporan hilang | heartbeat lancar dan cakupan usang terlihat | AC-2 | 3 |
| B06 | B05 | Uji diagnosis dua klien dan dokumentasikan retensi | jejak waktu, alasan dan langkah tanpa mutasi | AC-3 | 1 |

## Consequences

**Positive** · Log padat tidak mengambil kapasitas kendali.

**Negative / tradeoffs** · Baris lama dapat hilang dan memerlukan tanda Gap.

**Neutral** · Operasi menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan jejak waktu, alasan dan langkah tanpa mutasi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 01, 25, OBS-01, OBS-02, OBS-03, RPC-03, CLI-03, DX-01, OBS-04 dan [SCP-0033](../../scope/mandor-manager/scope.md#scp-0033).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
