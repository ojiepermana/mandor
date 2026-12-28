# 0008. Memulihkan data Manager ke titik waktu pilihan

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengukur kehilangan data dan waktu pemulihan pada skala acuan. Pencadangan dasar mingguan dan arsip WAL kontinu menjadi pendekatan yang diusulkan. Pemulihan dapat diarahkan ke titik sebelum insiden.

[SCP-0047](../../scope/_root/operasi.md#scp-0047) · M4 · P1 · _root · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 26, DR-01, DR-02<br>
Prasyarat teknis · [SCP-0041](0007-pilot-internal/index.md).<br>
Area sasaran · `tests/failure/`, `docs/engineering/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim Data menangani bagian ini di `_root`. Mengukur kehilangan data dan waktu pemulihan pada skala acuan.

Target M4 memerlukan bukti pada batas komponen ini. Simulasi bulanan membuktikan RPO maksimal 15 menit dan RTO maksimal 60 menit dengan salinan terpisah.

## Requirements

**User stories**

Sebagai pengelola data, saya ingin memulihkan data Manager ke titik waktu pilihan. Tujuan saya adalah mengukur kehilangan data dan waktu pemulihan pada skala acuan.

**Acceptance criteria**

- **AC-1**: Pada profil referensi, kehilangan maksimal 15 menit dan pemulihan maksimal 60 menit termasuk verifikasi kendali.
- **AC-2**: Restore titik pilihan menyertakan marker sebelum target dan mengecualikan perubahan sesudah target. Rantai tidak utuh tidak dinyatakan sukses.
- **AC-3**: Simulasi bulanan membuktikan RPO maksimal 15 menit dan RTO maksimal 60 menit dengan salinan terpisah.

## Options considered

### Option 1: Pencadangan dasar mingguan dan arsip WAL kontinu

**Pros**: Pemulihan dapat diarahkan ke titik sebelum insiden. (basis: PRD 26, DR-01, DR-02)

**Cons**: Arsip harus dipantau dan diuji setiap bulan.

### Option 2: Backup harian saja

**Pros**: Operasi sederhana dan cukup untuk latihan P0. (basis: perbandingan terhadap PRD 26)

**Cons**: Jendela kehilangan data dapat melampaui 15 menit.

## Decision

**Chosen option**: Option 1, Pencadangan dasar mingguan dan arsip WAL kontinu. (basis: PRD 26, DR-01, DR-02)

Simpan backup dasar dan rangkaian WAL (catatan perubahan PostgreSQL) terenkripsi di lokasi terpisah selama 30 hari. Pertahankan basis yang diperlukan untuk awal jendela. Verifikasi rantai dan pemulihan kunci terpisah. Ukur ketertinggalan dari posisi WAL terakhir yang dipastikan tersedia di lokasi pemulihan. Latihan bulanan memakai profil bagian 28, titik waktu pilihan sebelum perubahan sintetis serta pemulihan terbaru untuk mengukur kehilangan. Gunakan isolasi penulis dan penerbitan epoch SCP-0035.

## Rationale

Pemulihan dapat diarahkan ke titik sebelum insiden. Pilihan ini penting pada M4 karena mengukur kehilangan data dan waktu pemulihan pada skala acuan. Backup harian saja juga layak dipertimbangkan. Jendela kehilangan data dapat melampaui 15 menit.

## Feature design

### Pengukuran pada trafik sepi

Tulis transaksi penanda bertimestamp UTC setiap menit. Simpan waktu gangguan secara independen saat latihan. Ukur RPO dari penanda terakhir yang benar-benar pulih pada pemulihan terbaru dan ukur RTO sampai kendali terbukti berfungsi. Penanda yang hilang membuat hasil belum dapat disahkan. Jangan memulihkan penghitung epoch eksternal dari arsip WAL. Uji kembalinya node yang diisolasi sesuai [SCP-0035](0004-backup-dan-upgrade/index.md).

**Data model sketch** dan **State transitions**

Arsip diperiksa → restore terpisah → baca saja → rekonsiliasi → verifikasi tulis. Rekam titik target, waktu gangguan dan waktu layanan pulih.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| Latihan PITR | Lokal atau integrasi | base_backup_id, target UTC, posisi WAL | RPO, RTO, bukti transaksi terakhir | Admin pemulihan dan pemilik kunci meninjau hasil. Aset aplikasi di luar backup Manager. | WAL terputus atau tertinggal menandai target berisiko. Tahan mutasi bila integritas belum terbukti, pulihkan salinan lengkap sebelumnya dan ulangi latihan. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| Latihan PITR | RPO, RTO, bukti transaksi terakhir | Marker transaksi tiap menit. RPO dari waktu gangguan dikurangi marker terakhir yang pulih pada uji terbaru. RTO sampai mutasi uji dan pembacaan node berhasil |
| Verifikasi | laporan RPO dan RTO | Bukti B01, B02, B03, B04 dan bukti lokal terkait T19 |

**Key invariants** · Restore titik pilihan menyertakan marker sebelum target dan mengecualikan perubahan sesudah target. Rantai tidak utuh tidak dinyatakan sukses.

**Security model** · Admin pemulihan dan pemilik kunci meninjau hasil. Aset aplikasi di luar backup Manager.

**Failure modes** · WAL terputus atau tertinggal menandai target berisiko. Tahan mutasi bila integritas belum terbukti, pulihkan salinan lengkap sebelumnya dan ulangi latihan.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan RPO, RTO, bukti transaksi terakhir sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Siapkan salinan dasar mingguan serta retensi. Periksa arsip terenkripsi di lokasi kedua.
- AC-2 · Hilangkan satu segmen dari salinan latihan lalu ulangi dengan arsip lengkap dan CA yang dipulihkan.
- AC-3 · Ukur RPO dan RTO T19. Setelah restore, pastikan data trafik lama tampak usang sampai laporan baru diterima dan bukti skema diverifikasi kembali.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0008-pemulihan-titik-waktu.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0041 | Siapkan salinan dasar mingguan serta retensi | arsip terenkripsi di lokasi kedua | AC-1 | 1 |
| B02 | B01 | Arsipkan WAL dan tulis penanda setiap menit | rantai WAL, penanda dan alarm teruji | AC-1 | 2 |
| B03 | B02 | Pulihkan ke target dan titik terbaru | dua hasil marker terpisah | AC-1 | 2 |
| B04 | B03 | Uji putus rantai dan rekonsiliasi | penahanan aman saat data kurang | AC-2 | 2 |
| B05 | B04 | Rekam simulasi dan jadwal bulanan | laporan RPO dan RTO | AC-3 | 1 |

## Consequences

**Positive** · Pemulihan dapat diarahkan ke titik sebelum insiden.

**Negative / tradeoffs** · Arsip harus dipantau dan diuji setiap bulan.

**Neutral** · Data menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan laporan RPO dan RTO dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 26, DR-01, DR-02 dan [SCP-0047](../../scope/_root/operasi.md#scp-0047).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
