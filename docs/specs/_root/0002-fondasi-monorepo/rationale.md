# Alasan keputusan · Membangun satu binary dan tiga aplikasi terpisah

[Kembali ke spesifikasi](index.md)

## Context

Tim Platform menangani bagian ini di `_root`. Memberi tim struktur yang dapat dijalankan dari satu checkout.

Target M1 memerlukan bukti pada batas komponen ini. Binary menampilkan versi secara lokal dan tiga target menghasilkan keluaran terpisah tanpa dependensi privat di situs publik.

## Options considered

### Option 1: Satu workspace per bahasa dan proses terpisah

**Pros**: Satu perubahan kontrak dapat diuji terhadap semua konsumen. (basis: PRD 04, 31, REPO-01, REPO-02)

**Cons**: Perubahan fondasi memicu pemeriksaan lintas target.

### Option 2: Paket mandiri dengan rilis kontrak per konsumen

**Pros**: Tim dapat merilis dengan ritme berbeda. (basis: perbandingan terhadap PRD 04)

**Cons**: Satu pengembang harus menyelaraskan lebih banyak versi.

## Rationale

M0b memutuskan apakah diagnosis cukup jelas untuk membenarkan investasi fondasi. M1 hanya memerlukan tiga kerangka. Konten Website dan Docs menyusul pada M3.

Satu perubahan kontrak dapat diuji terhadap semua konsumen. Pilihan ini penting pada M1 karena memberi tim struktur yang dapat dijalankan dari satu checkout. Paket mandiri dengan rilis kontrak per konsumen juga layak dipertimbangkan. Satu pengembang harus menyelaraskan lebih banyak versi.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 04, 31, REPO-01, REPO-02, REPO-03, UI-00 dan [SCP-0004](../../../scope/_root/fondasi.md#scp-0004).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [SQLx dan driver](https://docs.rs/sqlx/latest/sqlx/database/index.html), [Server tonic](https://docs.rs/tonic/latest/tonic/transport/struct.Server.html) dan [konfigurasi TLS](https://docs.rs/tonic/latest/tonic/transport/server/struct.ServerTlsConfig.html), [Dokumentasi Pingora](https://docs.rs/pingora/latest/pingora/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
