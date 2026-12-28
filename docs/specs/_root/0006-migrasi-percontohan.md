# 0006. Melatih pengalihan satu aplikasi dan jalur kembali

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membuktikan kecocokan layanan tanpa mengambil alih instalasi asal. Migrasi paralel satu API dengan jalur balik menjadi pendekatan yang diusulkan. Operator dapat mengembalikan trafik tanpa memindahkan data aplikasi.

[SCP-0040](../../scope/_root/operasi.md#scp-0040) · M3 · P0 · _root · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 27, 32, MIG-01, MIG-02<br>
Prasyarat teknis · [SCP-0032](../mandor-manager/0008-drain-worker.md), [SCP-0035](0004-backup-dan-upgrade/index.md), [SCP-0037](../docs/0002-panduan-operasi.md).<br>
Area sasaran · `tests/e2e/`, `docs/engineering/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Operasi menangani bagian ini di `_root`. Membuktikan kecocokan layanan tanpa mengambil alih instalasi asal.

Target M3 memerlukan bukti pada batas komponen ini. Kedua arah membuktikan satu konsumen aktif dan rasio 5xx terpisah. Jalur lama tetap tersedia minimal 24 jam dan satu TTL penuh.

## Requirements

**User stories**

Sebagai operator, saya ingin melatih pengalihan satu aplikasi dan jalur kembali. Tujuan saya adalah membuktikan kecocokan layanan tanpa mengambil alih instalasi asal.

**Acceptance criteria**

- **AC-1**: Dua jalur menghasilkan transaksi setara dan simulasi gangguan mengembalikan trafik tanpa dua pelaksana efek bisnis.
- **AC-2**: Satu konsumen aktif di setiap arah. Pengukuran sintetis tidak mengubah rasio nyata. Jalur lama bertahan minimal satu TTL penuh dan 24 jam. Penghapusan memerlukan keputusan terpisah.
- **AC-3**: Kedua arah membuktikan satu konsumen aktif dan rasio 5xx terpisah. Jalur lama tetap tersedia minimal 24 jam dan satu TTL penuh.

## Options considered

### Option 1: Migrasi paralel satu API dengan jalur balik

**Pros**: Operator dapat mengembalikan trafik tanpa memindahkan data aplikasi. (basis: PRD 27, 32, MIG-01, MIG-02)

**Cons**: Dua jalur perlu dijaga selama observasi.

### Option 2: Pengalihan serentak semua aplikasi

**Pros**: Jendela migrasi lebih sedikit. (basis: perbandingan terhadap PRD 27)

**Cons**: Dampak kesalahan pemetaan terlalu luas.

## Decision

**Chosen option**: Option 1, Migrasi paralel satu API dengan jalur balik. (basis: PRD 27, 32, MIG-01, MIG-02)

Mulai dari simulasi approval-api pada Worker terpisah. Petakan proyek, environment, anggota, kuota, digest, nama variabel, replica, resource dan placement dari inventaris Dokploy yang diberikan operator. Masukkan ulang secret lewat kanal resmi. Ubah label Traefik menjadi host dan prefix eksplisit, uji redirect, TLS, ukuran permintaan serta DNS privat. Middleware tanpa padanan dan beban stateful menjadi blocker. Jangan mengambil alih database atau mengubah cluster asal. Pemilik ERP membuktikan skema kompatibel, idempotensi, readiness dan batas drain sebelum perpindahan nyata.

## Rationale

Operator dapat mengembalikan trafik tanpa memindahkan data aplikasi. Pilihan ini penting pada M3 karena membuktikan kecocokan layanan tanpa mengambil alih instalasi asal. Pengalihan serentak semua aplikasi juga layak dipertimbangkan. Dampak kesalahan pemetaan terlalu luas.

## Feature design

Latihan SCP-0040 menggunakan seri buatan. Untuk pilot nyata, [SCP-0041 B06](0007-pilot-internal/index.md) memvalidasi histogram ERP dan baseline 5xx sebelum B07. Sepakati metode sampel untuk layanan sepi sebelum cutover atau pilih API lain. Pertahankan pemisahan kelas OBS-04, termasuk saat transaksi baca REL-04 terus berjalan.

### Satu konsumen aktif di kedua arah

Sebelum cutover maupun failback, pemilik ERP membekukan perubahan dan menonaktifkan seluruh konsumen tunggal serta tugas terjadwal di sisi yang sedang aktif. Rekam ID beban, waktu, pihak yang memeriksa serta bukti proses berhenti atau hak memproses dicabut pada sumber. Bila bukti belum ada, jangan aktifkan konsumen pengganti. Pengalihan LB atau DNS sendiri tidak membuktikan penghentian. Jalur lama boleh tetap tersedia untuk pemulihan, dengan konsumen tetap dinonaktifkan.

Pisahkan transaksi sintetis melalui identitas pengirim uji terpercaya. Untuk tiap jalur dan kelas trafik, hitung persentase respons 5xx dari jumlah 5xx dibagi seluruh respons kelas itu selama lima menit, termasuk 5xx Gateway tanpa hitung ganda. Jika penyebut nol, rasio tidak tersedia. Bandingkan trafik nyata dengan baseline nyata sebelum pengalihan pada jendela setara. Gunakan usulan awal 100 permintaan nyata per jendela untuk keputusan berbasis rasio. Pemilik ERP memvalidasi ambang ini sebelum pilot. Jika kurang, lanjutkan pengamatan tanpa menambah sampel sintetis ke penyebut. Pada latihan tanpa trafik nyata, laporkan hasil sintetis saja dan tandai data nyata belum tersedia. Latihan dapat lulus bila dua seri buatan yang diberi label berbeda membuktikan perhitungan dan keputusan benar. Bukti ini tidak dapat meluluskan pilot ERP. Kegagalan fungsi kritis selalu memicu prosedur kembali tanpa menunggu sampel.

**Data model sketch** dan **State transitions**

Pemetaan → hostname sementara → perubahan dibekukan → pengalihan → observasi → lanjut atau kembali. Satu sisi menjalankan konsumen tunggal.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Simulasi perubahan LB atau DNS | Lokal atau integrasi | host uji, TTL, baseline, persetujuan pemilik | hasil transaksi, selisih rasio 5xx dan keputusan | Operator jaringan bersama pemilik aplikasi. Hanya data sintetis selama latihan. | Mulai prosedur kembali jika fungsi kritis gagal atau 5xx nyata naik lebih dari satu poin persentase selama lima menit dengan sampel memadai. Tahan kelulusan pilot nyata bila sampelnya kurang. Latihan lab menilai keputusan pada data simulasi. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Simulasi perubahan LB atau DNS | hasil transaksi, selisih rasio 5xx dan keputusan | Metrik dua jalur pada jendela lima menit, catatan DNS dan transaksi sintetis |
| Putuskan alih atau kembali | Status konsumen dan dua rasio 5xx | Bukti penghentian atau pencabutan hak dari operator sistem asal dan tujuan. Pembilang serta penyebut nyata dan sintetis berasal dari penghitung trafik terpisah beserta baseline. |
| Verifikasi | prosedur cutover dengan keputusan terpisah | Bukti B01, B02, B03, B04 dan bukti lokal terkait T06, T16 |

**Key invariants** · Satu konsumen aktif di setiap arah. Pengukuran sintetis tidak mengubah rasio nyata. Jalur lama bertahan minimal satu TTL penuh dan 24 jam. Penghapusan memerlukan keputusan terpisah.

**Security model** · Operator jaringan bersama pemilik aplikasi. Hanya data sintetis selama latihan.

**Failure modes** · Mulai prosedur kembali jika fungsi kritis gagal atau 5xx nyata naik lebih dari satu poin persentase selama lima menit dengan sampel memadai. Tahan kelulusan pilot nyata bila sampelnya kurang. Latihan lab menilai keputusan pada data simulasi.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan hasil transaksi, selisih rasio 5xx dan keputusan sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Inventarisasi padanan dan pengecualian. Periksa peta aset dan blocker.
- AC-2 · Tahan bukti penghentian dan pastikan konsumen pengganti tetap nonaktif. Dalam lab, gunakan dua seri data buatan berlabel. Simulasikan kenaikan 5xx kelas pengguna dari 1/100 menjadi 3/100 dalam lima menit sambil menambah 1.000 transaksi sintetis sukses. Pastikan keputusan kembali tetap terpicu. Ulangi dengan sampel kelas pengguna kurang dari ambang dan dengan fungsi kritis gagal.
- AC-3 · Ulangi alih dan kembali ketika volume kurang. Bukti sintetis tidak boleh meluluskan pilot. Kehilangan konsumen tunggal atau kegagalan fungsi kritis menahan keputusan.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0006-migrasi-percontohan.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0032, SCP-0035, SCP-0037 | Inventarisasi padanan dan pengecualian | peta aset dan blocker | AC-1 | 1 |
| B02 | B01 | Siapkan hostname sementara dan baseline per jenis trafik | dua kelas trafik uji dapat dibedakan | AC-1 | 2 |
| B03 | B02 | Latih cutover dan failback dengan bukti penghentian | satu konsumen aktif pada setiap arah | AC-1 | 2 |
| B04 | B03 | Amati dua rasio 5xx selama minimal 24 jam dan satu TTL | dua seri pengukuran serta keputusan kembali | AC-2 | 2 |
| B05 | B04 | Tinjau kesiapan bersama pemilik | prosedur cutover dengan keputusan terpisah | AC-3 | 1 |

## Consequences

**Positive** · Operator dapat mengembalikan trafik tanpa memindahkan data aplikasi.

**Negative / tradeoffs** · Dua jalur perlu dijaga selama observasi.

**Neutral** · Operasi menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan prosedur cutover dengan keputusan terpisah dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 27, 32, MIG-01, MIG-02 dan [SCP-0040](../../scope/_root/operasi.md#scp-0040).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
