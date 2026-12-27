# Scope: mandor-store

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 7 | Menjaga satu tujuan dan bukti lokal yang tahan restart · `SCP-0007` | M1 · P0 | in-progress |

## M1

<a id="scp-0007"></a>

### 7. Menjaga satu tujuan dan bukti lokal yang tahan restart · in-progress

Menautkan proyek, layanan, operasi dan keadaan aktual secara konsisten.

**Done when:** Migrasi bisa diulang, penulisan parsial batal dan dua operasi aktif untuk layanan yang sama ditolak.

`SCP-0007` · M1 · P0 · Dependensi [SCP-0006](../mandor-core/scope.md#scp-0006) · PRD 23, DATA-01, DATA-02, DATA-03 · Area sasaran `crates/mandor-store/`, `migrations/postgres/`, `migrations/sqlite/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0007 Menjaga satu tujuan dan bukti lokal yang tahan restart` · [docs/specs/mandor-store/0001-model-dan-integritas/index.md](../../specs/mandor-store/0001-model-dan-integritas/index.md)
- [ ] Build it: `/develop SCP-0007 Menjaga satu tujuan dan bukti lokal yang tahan restart`
  - [ ] Peta tabel dengan pemilik tiap fase serta jurnal dan watermark tahan reboot (AC-1)
  - [ ] Bukti satu penulis dan nol residu (AC-2)
  - [ ] Laporan migrasi dua mesin (AC-3)
- [ ] Verify it: `/check verify SCP-0007 Menjaga satu tujuan dan bukti lokal yang tahan restart`
- [ ] Test it: `/test SCP-0007 Menjaga satu tujuan dan bukti lokal yang tahan restart`
- [ ] Review it: `/check review SCP-0007 Menjaga satu tujuan dan bukti lokal yang tahan restart`
- [ ] Document it: `/document SCP-0007 Menjaga satu tujuan dan bukti lokal yang tahan restart`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
