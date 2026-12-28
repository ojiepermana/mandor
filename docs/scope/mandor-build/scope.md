# Scope: mandor-build

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 42 | Menghasilkan digest dari satu commit tepercaya · `SCP-0042` | M4 · P1 | in-progress |

## M4

<a id="scp-0042"></a>

### 42. Menghasilkan digest dari satu commit tepercaya · in-progress

Mengisolasi pembuatan image dari Worker dan kredensial produksi.

**Done when:** Delivery berulang memberi satu build. Bila HEAD berganti, hasil lama dengan digest sama tetap Superseded. Kegagalan push mempertahankan rilis aktif dan operator dapat menelusuri asal image.

`SCP-0042` · M4 · P1 · Dependensi [SCP-0041](../_root/operasi.md#scp-0041) · PRD 04, 16, 25, CLI-01, BLD-02, BLD-03, OBS-01 · Area sasaran `crates/mandor-build/`, `crates/mandor-manager/`, `deploy/systemd/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0042 Menghasilkan digest dari satu commit tepercaya` · [docs/specs/mandor-build/0001-build-terisolasi.md](../../specs/mandor-build/0001-build-terisolasi.md)
- [ ] Build it: `/develop SCP-0042 Menghasilkan digest dari satu commit tepercaya`
  - [ ] Hasil build terverifikasi dan sesuai HEAD saat ditautkan (AC-1)
  - [ ] Webhook lama dan kegagalan push tidak mengubah produksi (AC-2)
  - [ ] Asal image terlacak dan digest produksi tetap saat push gagal (AC-3)
- [ ] Verify it: `/check verify SCP-0042 Menghasilkan digest dari satu commit tepercaya`
- [ ] Test it: `/test SCP-0042 Menghasilkan digest dari satu commit tepercaya`
- [ ] Review it: `/check review SCP-0042 Menghasilkan digest dari satu commit tepercaya`
- [ ] Document it: `/document SCP-0042 Menghasilkan digest dari satu commit tepercaya`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
