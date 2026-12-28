# Scope: mandor-jobs

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 20 | Memulihkan job tanpa mengulangi efek · `SCP-0020` | M2 · P0 | in-progress |

## M2

<a id="scp-0020"></a>

### 20. Memulihkan job tanpa mengulangi efek · in-progress

Menghindari rilis ganda saat respons hilang atau pemilik tugas mati.

**Done when:** Seratus replay sesudah respons 202 hilang memberi satu deployment dan satu efek per langkah. Klaim lama tertolak dan retry manual meninggalkan jejak audit.

`SCP-0020` · M2 · P0 · Dependensi [SCP-0018](../mandor-manager/scope.md#scp-0018) · PRD 10, 21, 22, 23, REC-01, REC-02, REC-03, API-02, DATA-02 · Area sasaran `crates/mandor-jobs/`, `crates/mandor-manager/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0020 Memulihkan job tanpa mengulangi efek` · [docs/specs/mandor-jobs/0001-antrean-dan-replay.md](../../specs/mandor-jobs/0001-antrean-dan-replay.md)
- [ ] Build it: `/develop SCP-0020 Memulihkan job tanpa mengulangi efek`
  - [ ] Antrean jatuh tempo terindeks serta command tetap lintas percobaan (AC-1)
  - [ ] Jumlah efek dan jadwal terbukti (AC-2)
  - [ ] Pemulihan manual memakai kunci efek semula dan tercatat di audit (AC-3)
- [ ] Verify it: `/check verify SCP-0020 Memulihkan job tanpa mengulangi efek`
- [ ] Test it: `/test SCP-0020 Memulihkan job tanpa mengulangi efek`
- [ ] Review it: `/check review SCP-0020 Memulihkan job tanpa mengulangi efek`
- [ ] Document it: `/document SCP-0020 Memulihkan job tanpa mengulangi efek`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
