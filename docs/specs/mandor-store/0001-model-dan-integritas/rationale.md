# Alasan keputusan · Menjaga satu tujuan dan bukti lokal yang tahan restart

[Kembali ke spesifikasi](index.md)

## Context

Tim Data menangani bagian ini di `mandor-store`. Menautkan proyek, layanan, operasi dan keadaan aktual secara konsisten.

Target M1 memerlukan bukti pada batas komponen ini. Migrasi berulang menjaga skema. Dua penulis pada satu layanan menghasilkan satu deployment, dan simulasi publikasi dua layanan mempertahankan kedua perubahan tanpa outbox parsial.

## Options considered

### Option 1: Migrasi aditif dengan batas integritas di dua penyimpanan

**Pros**: Penulisan bersamaan dilindungi oleh kendala yang dapat diuji. (basis: PRD 14, 23, DATA-01, DATA-02, DATA-03, GW-04)

**Cons**: Dua mesin memerlukan dua rangkaian migrasi.

### Option 2: Pengecekan di lapisan layanan saja

**Pros**: Prototipe lebih cepat dibuat. (basis: perbandingan terhadap PRD 23)

**Cons**: Dua transaksi bisa melihat slot bebas. Dua layanan juga dapat menghasilkan snapshot penuh yang masing-masing menghilangkan perubahan layanan lain.

## Rationale

Keunikan deployment per layanan melindungi A dari penulis kedua untuk A. Saat A dan B berbagi grup Gateway, keduanya dapat memulai publikasi dari versi dasar yang sama. Penguncian singkat per grup dan epoch disertai pemeriksaan versi mencegah perubahan salah satu layanan hilang. Batasi transaksi pada penulisan keputusan dan outbox agar ACK yang terlambat tidak menghalangi publikasi B.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 14, 23, DATA-01, DATA-02, DATA-03, GW-04 dan [SCP-0007](../../../scope/mandor-store/scope.md#scp-0007).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [SQLx dan driver](https://docs.rs/sqlx/latest/sqlx/database/index.html). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
