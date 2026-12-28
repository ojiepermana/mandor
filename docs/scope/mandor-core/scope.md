# Scope: mandor-core

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 6 | Memvalidasi satu manifest layanan bersama · `SCP-0006` | M1 · P0 | in-progress |

## M1

<a id="scp-0006"></a>

### 6. Memvalidasi satu manifest layanan bersama · in-progress

Memberi pengguna hasil validasi yang sama di semua antarmuka.

**Done when:** Kedua klien memperoleh tiga slot puncak untuk contoh HTTP stateless dan bidang kesalahan yang sama untuk kunci ganda, nilai salah dan beban di luar cakupan.

`SCP-0006` · M1 · P0 · Dependensi [SCP-0005](../_root/fondasi.md#scp-0005) · PRD 08, 23, 24, APP-01, SPEC-01, SPEC-02 · Area sasaran `crates/mandor-core/`, `contracts/schema/`, `examples/approval-api/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0006 Memvalidasi satu manifest layanan bersama` · [docs/specs/mandor-core/0001-identitas-manifest.md](../../specs/mandor-core/0001-identitas-manifest.md)
- [ ] Build it: `/develop SCP-0006 Memvalidasi satu manifest layanan bersama`
  - [ ] Tipe service dan revisi tanpa dependensi proses serta fixture bersama dan tiga slot terhitung (AC-1)
  - [ ] Penolakan non-HTTP dan ekspor revisi tanpa nilai secret (AC-2)
  - [ ] Matriks bidang kesalahan dan hitungan puncak lintas klien (AC-3)
- [ ] Verify it: `/check verify SCP-0006 Memvalidasi satu manifest layanan bersama`
- [ ] Test it: `/test SCP-0006 Memvalidasi satu manifest layanan bersama`
- [ ] Review it: `/check review SCP-0006 Memvalidasi satu manifest layanan bersama`
- [ ] Document it: `/document SCP-0006 Memvalidasi satu manifest layanan bersama`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
