# Scope: docs

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 17 | Membuka panduan awal sesuai versi · `SCP-0017` | M3 · P0 | in-progress |
| 37 | Menemukan dan mengikuti panduan pemulihan dari Console · `SCP-0037` | M3 · P0 | in-progress |
| 49 | Menyediakan panduan operasi produksi dan salinan tertutup · `SCP-0049` | M4 · P1 | in-progress |

## M3

<a id="scp-0017"></a>

### 17. Membuka panduan awal sesuai versi · in-progress

Memisahkan panduan berbahasa Indonesia dari catatan internal.

**Done when:** Panduan awal versi stabil dapat diikuti dari VM bersih. Operator menemukan prasyarat yang hilang lewat doctor dan mencatat waktu sampai HTTPS secara terpisah.

`SCP-0017` · M3 · P0 · Dependensi [SCP-0009](../brand/scope.md#scp-0009) · PRD 19, DOC-01, DOC-02, DOC-03, DX-02 · Area sasaran `apps/docs/`, `content/docs/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0017 Membuka panduan awal sesuai versi` · [docs/specs/docs/0001-panduan-berversi.md](../../specs/docs/0001-panduan-berversi.md)
- [ ] Build it: `/develop SCP-0017 Membuka panduan awal sesuai versi`
  - [ ] Panduan doctor, tautan versi stabil dan penanda arsip (AC-1)
  - [ ] Laporan penolakan konten (AC-2)
  - [ ] Panduan awal dan catatan latihan instalasi (AC-3)
- [ ] Verify it: `/check verify SCP-0017 Membuka panduan awal sesuai versi`
- [ ] Test it: `/test SCP-0017 Membuka panduan awal sesuai versi`
- [ ] Review it: `/check review SCP-0017 Membuka panduan awal sesuai versi`
- [ ] Document it: `/document SCP-0017 Membuka panduan awal sesuai versi`

<a id="scp-0037"></a>

### 37. Menemukan dan mengikuti panduan pemulihan dari Console · in-progress

Menyediakan pencarian lokal, referensi tervalidasi dan bantuan sesuai versi.

**Done when:** Di jaringan tertutup, operator dapat mencari rollback sesuai versi, menyalin perintah yang sah, menafsirkan trafik dan mengikuti pemulihan sesuai mode tanpa parameter privat.

`SCP-0037` · M3 · P0 · Dependensi [SCP-0034](../mandor-console/scope.md#scp-0034), [SCP-0035](../_root/operasi.md#scp-0035), [SCP-0017](scope.md#scp-0017) · PRD 19, 24, DOC-01, DOC-02, DOC-03, DOC-04, CLI-04, REPO-04, DX-01, DX-02, OBS-04, REL-04, REL-05 · Area sasaran `apps/docs/`, `content/docs/`, `apps/mandor-console/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console` · [docs/specs/docs/0002-panduan-operasi.md](../../specs/docs/0002-panduan-operasi.md)
- [ ] Build it: `/develop SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`
  - [ ] Latihan instalasi dan pemulihan, referensi CLI serta pencarian per versi (AC-1)
  - [ ] Tautan tersanitasi dan dapat dimatikan (AC-2)
  - [ ] Paket P0 dengan bukti latihan offline (AC-3)
- [ ] Verify it: `/check verify SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`
- [ ] Test it: `/test SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`
- [ ] Review it: `/check review SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`
- [ ] Document it: `/document SCP-0037 Menemukan dan mengikuti panduan pemulihan dari Console`


## M4

<a id="scp-0049"></a>

### 49. Menyediakan panduan operasi produksi dan salinan tertutup · in-progress

Membantu operator menangani kegagalan otomasi dengan panduan yang cocok.

**Done when:** Dengan salinan tertutup, operator menyelesaikan latihan insiden dua Gateway dan mengikuti penanganan persetujuan usang tanpa akses internet.

`SCP-0049` · M4 · P1 · Dependensi [SCP-0048](../mandor-console/scope.md#scp-0048) · PRD 19, 31, DOC-01, DOC-03, DOC-04, REPO-04, DX-01, OBS-04, REL-05 · Area sasaran `apps/docs/`, `content/docs/`, `content/releases/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup` · [docs/specs/docs/0003-panduan-produksi.md](../../specs/docs/0003-panduan-produksi.md)
- [ ] Build it: `/develop SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`
  - [ ] Panduan pemeriksaan ulang persetujuan dan pemulihan produksi (AC-1)
  - [ ] Referensi kandidat cocok (AC-2)
  - [ ] Paket Docs dengan hasil latihan sesuai versi (AC-3)
- [ ] Verify it: `/check verify SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`
- [ ] Test it: `/test SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`
- [ ] Review it: `/check review SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`
- [ ] Document it: `/document SCP-0049 Menyediakan panduan operasi produksi dan salinan tertutup`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
