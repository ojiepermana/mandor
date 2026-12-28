# Alasan keputusan · Membatasi sesi dan perubahan sesuai peran

[Kembali ke spesifikasi](index.md)

## Context

Tim Keamanan menangani bagian ini di `mandor-manager`. Memberi admin pertama akses terlacak dan melindungi proyek lain.

Target M1 memerlukan bukti pada batas komponen ini. Pencabutan peran mengakhiri sesi serta stream terkait. Audit menunjukkan keputusan dan cakupan tanpa membocorkan data proyek lain.

## Options considered

### Option 1: OIDC terpusat dengan pemeriksaan izin setiap aksi

**Pros**: Pencabutan hak dapat langsung memutus stream. (basis: PRD 06, 18, NODE-01, IAM-01)

**Cons**: Setiap akses membutuhkan status sesi terkini.

### Option 2: Cache izin sepanjang sesi

**Pros**: Mengurangi pembacaan layanan identitas. (basis: perbandingan terhadap PRD 06)

**Cons**: Perubahan hak terlambat berlaku.

## Rationale

Pencabutan hak dapat langsung memutus stream. Pilihan ini penting pada M1 karena memberi admin pertama akses terlacak dan melindungi proyek lain. Cache izin sepanjang sesi juga layak dipertimbangkan. Perubahan hak terlambat berlaku.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 06, 18, NODE-01, IAM-01, IAM-02, IAM-04 dan [SCP-0011](../../../scope/mandor-manager/scope.md#scp-0011).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · [OWASP dan perlindungan CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [RFC 8252 untuk aplikasi native](https://www.rfc-editor.org/info/rfc8252/). Cakupan sumber sebatas mekanisme, versi menunggu pengujian.
