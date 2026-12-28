# Scope: mandor-runtime-kiri

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 1 | Membuktikan pemulihan container pada Worker Linux · `SCP-0001` | M0 · P0 | done |

## M0

<a id="scp-0001"></a>

### 1. Membuktikan pemulihan container pada Worker Linux · done

Menentukan runtime yang layak untuk aplikasi privat sebelum memberi akses host. [Hasil lab](../index/SCP-0001/final-report.md) · [Cara mengulang](../../../tests/contract/kiri/README.md)

**Done when:** Sembilan restart memenuhi batas resource dan menghasilkan satu assignment per putaran. Setelah reboot, proses yang memerlukan berkas menunggu pemulihan tmpfs, lalu lulus tiga probe baru.

`SCP-0001` · M0 · P0 · Dependensi tanpa pendahulu · PRD 07, 17, 32, KIR-01, KIR-02, SEC-03 · Area sasaran `crates/mandor-runtime-kiri/`, `tests/contract/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0001 Membuktikan pemulihan container pada Worker Linux` · [docs/specs/mandor-runtime-kiri/0001-pemulihan-linux.md](../../specs/mandor-runtime-kiri/0001-pemulihan-linux.md)
- [x] Build it: `/develop SCP-0001 Membuktikan pemulihan container pada Worker Linux`
  - [x] Sembilan jejak restart, batas resource dan probe pada satu assignment (AC-1)
  - [x] Hasil penolakan serta bukti stop (AC-2)
  - [x] Keputusan per versi dengan bukti start sesudah pemulihan tmpfs (AC-3)
- [x] Verify it: `/check verify SCP-0001 Membuktikan pemulihan container pada Worker Linux`
- [x] Test it: `/test SCP-0001 Membuktikan pemulihan container pada Worker Linux`
- [x] Review it: `/check review SCP-0001 Membuktikan pemulihan container pada Worker Linux`
- [x] Document it: `/document SCP-0001 Membuktikan pemulihan container pada Worker Linux`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
