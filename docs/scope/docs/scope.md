# Scope: docs

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 17 | Membuka panduan awal sesuai versi · `SCP-0017` | M1 · P0 | in-progress |
| 37 | Menemukan dan mengikuti panduan pemulihan dari Console · `SCP-0037` | M3 · P0 | in-progress |
| 49 | Menyediakan panduan operasi produksi dan salinan tertutup · `SCP-0049` | M4 · P1 | in-progress |

## M1

<a id="scp-0017"></a>

### 17. Membuka panduan awal sesuai versi · in-progress

Memisahkan panduan berbahasa Indonesia dari catatan internal.

**Done when:** Quickstart memiliki alamat stabil, versi lama bertanda dan versi pratinjau tidak masuk indeks publik.

`SCP-0017` · M1 · P0 · Dependensi [SCP-0009](../brand/scope.md#scp-0009) · PRD 19, DOC-01, DOC-02, DOC-03 · Area sasaran `apps/docs/`, `content/docs/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0017 Membuka panduan awal sesuai versi` · [docs/specs/docs/0001-panduan-berversi.md](../../specs/docs/0001-panduan-berversi.md)
- [ ] Build it: `/develop SCP-0017 Membuka panduan awal sesuai versi`
  - [ ] Quickstart dari Markdown serta tautan berurutan dengan versi stabil (AC-1)
  - [ ] Laporan penolakan konten (AC-2)
  - [ ] Panduan awal berversi (AC-3)
- [ ] Verify it: `/check verify SCP-0017 Membuka panduan awal sesuai versi`
- [ ] Test it: `/test SCP-0017 Membuka panduan awal sesuai versi`
- [ ] Review it: `/check review SCP-0017 Membuka panduan awal sesuai versi`
- [ ] Document it: `/document SCP-0017 Membuka panduan awal sesuai versi`


## M3

<a id="scp-0037"></a>

### 37. Menemukan dan mengikuti panduan pemulihan dari Console · in-progress

Menyediakan pencarian lokal, referensi tervalidasi dan bantuan sesuai versi.

**Done when:** Pengguna dapat mencari rollback pada salinan statis tertutup, menyalin perintah sah dan berpindah versi tanpa parameter privat.

`SCP-0037` · M3 · P0 · Dependensi [SCP-0034](../mandor-console/scope.md#scp-0034), [SCP-0035](../_root/operasi.md#scp-0035), [SCP-0017](scope.md#scp-0017) · PRD 19, 24, DOC-01, DOC-02, DOC-03, DOC-04, CLI-04, REPO-04 · Area sasaran `apps/docs/`, `content/docs/`, `apps/mandor-console/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console` · [docs/specs/docs/0002-panduan-operasi.md](../../specs/docs/0002-panduan-operasi.md)
- [ ] Build it: `/develop SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`
  - [ ] Langkah dua klien dan prosedur batal serta pencarian lokal per versi (AC-1)
  - [ ] Tautan tersanitasi dan dapat dimatikan (AC-2)
  - [ ] Salinan statis P0 siap diuji (AC-3)
- [ ] Verify it: `/check verify SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`
- [ ] Test it: `/test SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`
- [ ] Review it: `/check review SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`
- [ ] Document it: `/document SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`


## M4

<a id="scp-0049"></a>

### 49. Menyediakan panduan operasi produksi dan salinan tertutup · in-progress

Membantu operator menangani kegagalan otomasi dengan panduan yang cocok.

**Done when:** Panduan versi kandidat lulus pemeriksaan perintah dan dapat diikuti saat akses internet dimatikan.

`SCP-0049` · M4 · P1 · Dependensi [SCP-0048](../mandor-console/scope.md#scp-0048) · PRD 19, 31, DOC-01, DOC-03, DOC-04, REPO-04 · Area sasaran `apps/docs/`, `content/docs/`, `content/releases/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup` · [docs/specs/docs/0003-panduan-produksi.md](../../specs/docs/0003-panduan-produksi.md)
- [ ] Build it: `/develop SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`
  - [ ] Panduan promosi, pemulihan dan drain mencakup penahanan operasi (AC-1)
  - [ ] Perintah dan tautan sesuai rilis (AC-2)
  - [ ] Salinan tertutup dapat dipakai (AC-3)
- [ ] Verify it: `/check verify SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`
- [ ] Test it: `/test SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`
- [ ] Review it: `/check review SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`
- [ ] Document it: `/document SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
