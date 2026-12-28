# Scope: mandor

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 10 | Menyiapkan instalasi privat yang dapat diulang · `SCP-0010` | M1 · P0 | in-progress |

## M1

<a id="scp-0010"></a>

### 10. Menyiapkan instalasi privat yang dapat diulang · in-progress

Memisahkan proses dan izin host sejak instalasi pertama.

**Done when:** Dua init mempertahankan identitas. Pemeriksaan lokal tanpa Manager tidak mengubah host dan restart Manager tidak memutus listener Gateway.

`SCP-0010` · M1 · P0 · Dependensi [SCP-0007](../mandor-store/scope.md#scp-0007), [SCP-0008](../mandor-contracts/scope.md#scp-0008) · PRD 04, 05, 06, CLI-01, NODE-01, NET-01, NET-02, DX-02 · Area sasaran `apps/mandor/`, `deploy/config/`, `deploy/systemd/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0010 Menyiapkan instalasi privat yang dapat diulang` · [docs/specs/mandor/0001-instalasi-lokal.md](../../specs/mandor/0001-instalasi-lokal.md)
- [ ] Build it: `/develop SCP-0010 Menyiapkan instalasi privat yang dapat diulang`
  - [ ] Pemeriksaan lokal tanpa mutasi, satu identitas dan unit per peran (AC-1)
  - [ ] Matriks akses dan jejak kelangsungan listener (AC-2)
  - [ ] Panduan standalone dengan hasil pemeriksaan lokal (AC-3)
- [ ] Verify it: `/check verify SCP-0010 Menyiapkan instalasi privat yang dapat diulang`
- [ ] Test it: `/test SCP-0010 Menyiapkan instalasi privat yang dapat diulang`
- [ ] Review it: `/check review SCP-0010 Menyiapkan instalasi privat yang dapat diulang`
- [ ] Document it: `/document SCP-0010 Menyiapkan instalasi privat yang dapat diulang`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
