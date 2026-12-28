# Scope: mandor-cli

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 12 | Memilih instalasi dan memeriksa Worker lewat terminal · `SCP-0012` | M1 · P0 | in-progress |
| 26 | Merilis dari terminal dan melanjutkan pemantauan · `SCP-0026` | M2 · P0 | in-progress |

## M1

<a id="scp-0012"></a>

### 12. Memilih instalasi dan memeriksa Worker lewat terminal · in-progress

Membawa identitas operator ke server yang dipilih secara eksplisit.

**Done when:** Login dan logout membatasi akses ke instalasi terpilih. Doctor berjalan lokal tanpa Manager, sedangkan --online memeriksa izin dan hasil JSON tetap dapat diurai.

`SCP-0012` · M1 · P0 · Dependensi [SCP-0011](../mandor-manager/scope.md#scp-0011) · PRD 04, CLI-01, CLI-02, CLI-03, CLI-05, CLI-06, DX-02 · Area sasaran `crates/mandor-cli/`, `crates/mandor-client/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0012 Memilih instalasi dan memeriksa Worker lewat terminal` · [docs/specs/mandor-cli/0001-konteks-dan-node.md](../../specs/mandor-cli/0001-konteks-dan-node.md)
- [ ] Build it: `/develop SCP-0012 Memilih instalasi dan memeriksa Worker lewat terminal`
  - [ ] Pemeriksaan lokal tanpa jaringan serta daftar node sesuai izin setelah login (AC-1)
  - [ ] Transkrip CLI dengan penolakan tersanitasi (AC-2)
  - [ ] Referensi login dan diagnosis tanpa mutasi (AC-3)
- [ ] Verify it: `/check verify SCP-0012 Memilih instalasi dan memeriksa Worker lewat terminal`
- [ ] Test it: `/test SCP-0012 Memilih instalasi dan memeriksa Worker lewat terminal`
- [ ] Review it: `/check review SCP-0012 Memilih instalasi dan memeriksa Worker lewat terminal`
- [ ] Document it: `/document SCP-0012 Memilih instalasi dan memeriksa Worker lewat terminal`


## M2

<a id="scp-0026"></a>

### 26. Merilis dari terminal dan melanjutkan pemantauan · in-progress

Membuat hasil rilis dapat diperiksa lagi setelah jaringan terputus.

**Done when:** Preview tidak membuat job. Deploy memakai digest yang ditinjau. Sesudah koneksi putus, operator dapat menemukan kembali ID, trafik per revisi dan langkah aman tanpa mengulang efek.

`SCP-0026` · M2 · P0 · Dependensi [SCP-0025](../mandor-manager/scope.md#scp-0025) · PRD 04, CLI-03, CLI-04, CLI-05, CLI-06, DX-01, OBS-04, REL-04, REL-05 · Area sasaran `crates/mandor-cli/`, `crates/mandor-client/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0026 Merilis dari terminal dan melanjutkan pemantauan` · [docs/specs/mandor-cli/0002-deploy-terminal.md](../../specs/mandor-cli/0002-deploy-terminal.md)
- [ ] Build it: `/develop SCP-0026 Merilis dari terminal dan melanjutkan pemantauan`
  - [ ] Target tervalidasi, digest sesuai preview dan diagnosis per ID rilis (AC-1)
  - [ ] Kode keluar dan hasil kedua klien setara (AC-2)
  - [ ] Transkrip rilis dengan ID preview yang sama (AC-3)
- [ ] Verify it: `/check verify SCP-0026 Merilis dari terminal dan melanjutkan pemantauan`
- [ ] Test it: `/test SCP-0026 Merilis dari terminal dan melanjutkan pemantauan`
- [ ] Review it: `/check review SCP-0026 Merilis dari terminal dan melanjutkan pemantauan`
- [ ] Document it: `/document SCP-0026 Merilis dari terminal dan melanjutkan pemantauan`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
