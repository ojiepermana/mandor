# Scope: mandor-scheduler

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 21 | Memesan slot dan port secara atomik · `SCP-0021` | M2 · P0 | in-progress |

## M2

<a id="scp-0021"></a>

### 21. Memesan slot dan port secara atomik · in-progress

Menjelaskan kapasitas saat dua layanan berebut tempat yang sama.

**Done when:** Satu reservasi menang pada slot terakhir. Layanan lain melihat kekurangan terukur atau aturan pemisahan yang menahannya dan dijadwalkan ulang ketika kapasitas sesuai tersedia.

`SCP-0021` · M2 · P0 · Dependensi [SCP-0020](../mandor-jobs/scope.md#scp-0020) · PRD 09, 13, SCH-01, SCH-02, SCH-03, NET-04, NET-05 · Area sasaran `crates/mandor-scheduler/`, `crates/mandor-store/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0021 Memesan slot dan port secara atomik` · [docs/specs/mandor-scheduler/0001-kapasitas-dan-port.md](../../specs/mandor-scheduler/0001-kapasitas-dan-port.md)
- [ ] Build it: `/develop SCP-0021 Memesan slot dan port secara atomik`
  - [ ] Kendala unik port dan reservasi serta satu transaksi penempatan (AC-1)
  - [ ] Pemenang tunggal dan PendingCapacity (AC-2)
  - [ ] Satu penempatan baru setelah kuota dan port sah tersedia (AC-3)
- [ ] Verify it: `/check verify SCP-0021 Memesan slot dan port secara atomik`
- [ ] Test it: `/test SCP-0021 Memesan slot dan port secara atomik`
- [ ] Review it: `/check review SCP-0021 Memesan slot dan port secara atomik`
- [ ] Document it: `/document SCP-0021 Memesan slot dan port secara atomik`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
