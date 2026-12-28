# Scope: website

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 16 | Membuka beranda dan tautan instalasi secara statis · `SCP-0016` | M3 · P0 | in-progress |
| 38 | Menampilkan fitur, arsitektur, unduhan dan riwayat versi · `SCP-0038` | M3 · P0 | in-progress |

## M3

<a id="scp-0016"></a>

### 16. Membuka beranda dan tautan instalasi secara statis · in-progress

Menjelaskan manfaat dan batas produk dengan contoh sintetis.

**Done when:** Pengunjung dapat menjangkau panduan yang sesuai dalam satu klik tanpa JavaScript. Contoh insiden dan status evaluasi terbaca tanpa Manager.

`SCP-0016` · M3 · P0 · Dependensi [SCP-0009](../brand/scope.md#scp-0009) · PRD 19, UI-00, WEB-01, WEB-02 · Area sasaran `apps/website/`, `packages/web-shared/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0016 Membuka beranda dan tautan instalasi secara statis` · [docs/specs/website/0001-beranda-statis.md](../../specs/website/0001-beranda-statis.md)
- [ ] Build it: `/develop SCP-0016 Membuka beranda dan tautan instalasi secara statis`
  - [ ] Contoh diagnosis sintetis dan tautan instalasi satu klik (AC-1)
  - [ ] HTML mandiri serta 404 benar (AC-2)
  - [ ] Hasil uji beranda tanpa skrip (AC-3)
- [ ] Verify it: `/check verify SCP-0016 Membuka beranda dan tautan instalasi secara statis`
- [ ] Test it: `/test SCP-0016 Membuka beranda dan tautan instalasi secara statis`
- [ ] Review it: `/check review SCP-0016 Membuka beranda dan tautan instalasi secara statis`
- [ ] Document it: `/document SCP-0016 Membuka beranda dan tautan instalasi secara statis`

<a id="scp-0038"></a>

### 38. Menampilkan fitur, arsitektur, unduhan dan riwayat versi · in-progress

Membantu pengunjung membedakan kemampuan teruji dan rencana.

**Done when:** Lima halaman statis menjelaskan batas dukungan dan mengaitkan tiap unduhan terverifikasi ke panduan versi yang sesuai.

`SCP-0038` · M3 · P0 · Dependensi [SCP-0028](../mandor-console/scope.md#scp-0028), [SCP-0016](scope.md#scp-0016) · PRD 19, 31, WEB-01, WEB-02 · Area sasaran `apps/website/`, `content/releases/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0038 Menampilkan fitur, arsitektur, unduhan dan riwayat versi` · [docs/specs/website/0002-fitur-dan-unduhan.md](../../specs/website/0002-fitur-dan-unduhan.md)
- [ ] Build it: `/develop SCP-0038 Menampilkan fitur, arsitektur, unduhan dan riwayat versi`
  - [ ] Batas dukungan HTTP stateless dan unduhan sesuai OS serta versi (AC-1)
  - [ ] Tautan salah diblokir (AC-2)
  - [ ] Lima halaman dengan tautan per versi (AC-3)
- [ ] Verify it: `/check verify SCP-0038 Menampilkan fitur, arsitektur, unduhan dan riwayat versi`
- [ ] Test it: `/test SCP-0038 Menampilkan fitur, arsitektur, unduhan dan riwayat versi`
- [ ] Review it: `/check review SCP-0038 Menampilkan fitur, arsitektur, unduhan dan riwayat versi`
- [ ] Document it: `/document SCP-0038 Menampilkan fitur, arsitektur, unduhan dan riwayat versi`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
