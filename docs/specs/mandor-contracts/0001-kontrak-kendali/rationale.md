# Alasan keputusan · Menyamakan kontrak klien dan node

[Kembali ke spesifikasi](index.md)

## Context

Tim Backend menangani bagian ini di `mandor-contracts`. Mencegah perbedaan arti antara penerimaan perintah dan hasil aktual.

Target M1 memerlukan bukti pada batas komponen ini. Dua versi protokol berdampingan, klien memakai operasi yang sama dan putus sambung tidak menggandakan event.

## Options considered

### Option 1: Kontrak berversi dan binding hasil generator

**Pros**: Satu bentuk operasi dapat dibandingkan lintas bahasa. (basis: PRD 04, 21, 22, API-01)

**Cons**: Perubahan kecil memerlukan regenerasi dan pemeriksaan.

### Option 2: Model klien manual per bahasa

**Pros**: Iterasi awal lebih ringan. (basis: perbandingan terhadap PRD 04)

**Cons**: Perubahan tipe atau kode error mudah tertinggal.

## Rationale

Satu bentuk operasi dapat dibandingkan lintas bahasa. Pilihan ini penting pada M1 karena mencegah perbedaan arti antara penerimaan perintah dan hasil aktual. Model klien manual per bahasa juga layak dipertimbangkan. Perubahan tipe atau kode error mudah tertinggal.

## References

**Project sources** · [PRD v1.1](../../../prd.md), 04, 21, 22, API-01, API-02, CLI-06, RPC-01, RPC-02, RPC-03 dan [SCP-0008](../../../scope/mandor-contracts/scope.md#scp-0008).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [Server tonic](https://docs.rs/tonic/latest/tonic/transport/struct.Server.html) dan [konfigurasi TLS](https://docs.rs/tonic/latest/tonic/transport/server/struct.ServerTlsConfig.html). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
