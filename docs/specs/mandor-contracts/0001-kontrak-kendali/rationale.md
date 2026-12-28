# Alasan keputusan · Menyamakan kontrak klien dan node

[Kembali ke spesifikasi](index.md)

## Context

Tim Backend menangani bagian ini di `mandor-contracts`. Mencegah perbedaan arti antara penerimaan perintah dan hasil aktual.

Target M1 memerlukan bukti pada batas komponen ini. Dua versi protokol dapat berdampingan. Setelah reconnect, kedua klien membaca satu deployment dengan digest, trafik per revisi, diagnosis dan kelayakan rollback yang sama tanpa event ganda.

## Options considered

### Option 1: Kontrak berversi dan binding hasil generator

**Pros**: Satu bentuk operasi dapat dibandingkan lintas bahasa. (basis: PRD 04, 21, 22, API-01)

**Cons**: Perubahan kecil memerlukan regenerasi dan pemeriksaan.

### Option 2: Model klien manual per bahasa

**Pros**: Iterasi awal lebih ringan. (basis: perbandingan terhadap PRD 04)

**Cons**: Perubahan tipe atau kode error mudah tertinggal.

## Rationale

Satu model bersama menjaga arti informasi yang hilang. Misalnya, hasil probe sehat dan ACK lengkap bisa muncul bersamaan dengan laporan trafik yang terlambat. Bila salah satu klien mengubah laporan yang hilang menjadi nol, operator bisa mengambil keputusan berbeda dari dua tampilan yang seharusnya setara. Generator dan contoh uji bersama menjaga bentuk serta makna respons.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 04, 11, 21, 22, 25, API-01, API-02, CLI-06, RPC-01, RPC-02, RPC-03, DX-01, DX-02, OBS-04, REL-05 dan [SCP-0008](../../../scope/mandor-contracts/scope.md#scp-0008).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Server tonic](https://docs.rs/tonic/latest/tonic/transport/struct.Server.html) dan [konfigurasi TLS](https://docs.rs/tonic/latest/tonic/transport/server/struct.ServerTlsConfig.html). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
