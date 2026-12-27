# Scope: mandor-contracts

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 8 | Menyamakan kontrak klien dan node · `SCP-0008` | M1 · P0 | in-progress |

## M1

<a id="scp-0008"></a>

### 8. Menyamakan kontrak klien dan node · in-progress

Mencegah perbedaan arti antara penerimaan perintah dan hasil aktual.

**Done when:** Dua versi protokol berdampingan, klien memakai operasi yang sama dan putus sambung tidak menggandakan event.

`SCP-0008` · M1 · P0 · Dependensi [SCP-0006](../mandor-core/scope.md#scp-0006) · PRD 04, 21, 22, API-01, API-02, CLI-06, RPC-01, RPC-02, RPC-03 · Area sasaran `crates/mandor-contracts/`, `contracts/openapi/`, `contracts/proto/`, `packages/mandor-sdk/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0008 Menyamakan kontrak klien dan node` · [docs/specs/mandor-contracts/0001-kontrak-kendali/index.md](../../specs/mandor-contracts/0001-kontrak-kendali/index.md)
- [ ] Build it: `/develop SCP-0008 Menyamakan kontrak klien dan node`
  - [ ] OpenAPI dengan contoh data dan error serta dua konsumen terkompilasi (AC-1)
  - [ ] Rekaman resync tanpa duplikasi (AC-2)
  - [ ] Matriks klien dan protokol (AC-3)
- [ ] Verify it: `/check verify SCP-0008 Menyamakan kontrak klien dan node`
- [ ] Test it: `/test SCP-0008 Menyamakan kontrak klien dan node`
- [ ] Review it: `/check review SCP-0008 Menyamakan kontrak klien dan node`
- [ ] Document it: `/document SCP-0008 Menyamakan kontrak klien dan node`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
