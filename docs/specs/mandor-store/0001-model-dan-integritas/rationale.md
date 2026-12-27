# Alasan keputusan · Menjaga satu tujuan dan bukti lokal yang tahan restart

[Kembali ke spesifikasi](index.md)

## Context

Tim Data menangani bagian ini di `mandor-store`. Menautkan proyek, layanan, operasi dan keadaan aktual secara konsisten.

Target M1 memerlukan bukti pada batas komponen ini. Migrasi bisa diulang, penulisan parsial batal dan dua operasi aktif untuk layanan yang sama ditolak.

## Options considered

### Option 1: Migrasi aditif dengan batas integritas di dua penyimpanan

**Pros**: Penulisan bersamaan dilindungi oleh kendala yang dapat diuji. (basis: PRD 23, DATA-01, DATA-02, DATA-03)

**Cons**: Dua mesin memerlukan dua rangkaian migrasi.

### Option 2: Pengecekan di lapisan layanan saja

**Pros**: Prototipe lebih cepat dibuat. (basis: perbandingan terhadap PRD 23)

**Cons**: Dua transaksi bisa melihat slot bebas.

## Rationale

Penulisan bersamaan dilindungi oleh kendala yang dapat diuji. Pilihan ini penting pada M1 karena menautkan proyek, layanan, operasi dan keadaan aktual secara konsisten. Pengecekan di lapisan layanan saja juga layak dipertimbangkan. Dua transaksi bisa melihat slot bebas.

## References

**Project sources** · [PRD v1.1](../../../prd.md), 23, DATA-01, DATA-02, DATA-03 dan [SCP-0007](../../../scope/mandor-store/scope.md#scp-0007).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [SQLx dan driver](https://docs.rs/sqlx/latest/sqlx/database/index.html). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
