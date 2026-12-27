# Scope: mandor-agent

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 14 | Menjalankan satu replica contoh pada host pilihan · `SCP-0014` | M1 · P0 | in-progress |
| 22 | Menyediakan dua endpoint privat terverifikasi · `SCP-0022` | M2 · P0 | in-progress |
| 31 | Pulih dari crash dan putus kendali tanpa duplikasi · `SCP-0031` | M3 · P0 | in-progress |

## M1

<a id="scp-0014"></a>

### 14. Menjalankan satu replica contoh pada host pilihan · in-progress

Menguji satu perintah nyata dari Manager sampai bukti probe lokal.

**Done when:** Satu slot tetap tunggal sesudah pengiriman ulang dan proses hidup dengan probe gagal tidak berstatus Ready.

`SCP-0014` · M1 · P0 · Dependensi [SCP-0013](../mandor-manager/scope.md#scp-0013) · PRD 07, 10, 15, 17, 23, KIR-01, REC-01, SEC-02, DATA-03 · Area sasaran `crates/mandor-agent/`, `crates/mandor-runtime-kiri/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0014 Menjalankan satu replica contoh pada host pilihan` · [docs/specs/mandor-agent/0001-replica-pertama.md](../../specs/mandor-agent/0001-replica-pertama.md)
- [ ] Build it: `/develop SCP-0014 Menjalankan satu replica contoh pada host pilihan`
  - [ ] Penempatan lab tercatat serta dua kondisi terpisah (AC-1)
  - [ ] Satu objek setelah replay (AC-2)
  - [ ] Bukti operasi satu slot (AC-3)
- [ ] Verify it: `/check verify SCP-0014 Menjalankan satu replica contoh pada host pilihan`
- [ ] Test it: `/test SCP-0014 Menjalankan satu replica contoh pada host pilihan`
- [ ] Review it: `/check review SCP-0014 Menjalankan satu replica contoh pada host pilihan`
- [ ] Document it: `/document SCP-0014 Menjalankan satu replica contoh pada host pilihan`


## M2

<a id="scp-0022"></a>

### 22. Menyediakan dua endpoint privat terverifikasi · in-progress

Menghubungkan hasil penempatan dengan alamat yang benar pada Worker.

**Done when:** Dua slot melewati probe lokal, akses luar ditolak setelah reboot dan konflik port tidak menghentikan pemiliknya.

`SCP-0022` · M2 · P0 · Dependensi [SCP-0019](../mandor-manager/scope.md#scp-0019), [SCP-0021](../mandor-scheduler/scope.md#scp-0021) · PRD 07, 13, 15, 17, NET-04, NET-05, KIR-01, SEC-02 · Area sasaran `crates/mandor-agent/`, `crates/mandor-runtime-kiri/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0022 Menyediakan dua endpoint privat terverifikasi` · [docs/specs/mandor-agent/0002-endpoint-privat.md](../../specs/mandor-agent/0002-endpoint-privat.md)
- [ ] Build it: `/develop SCP-0022 Menyediakan dua endpoint privat terverifikasi`
  - [ ] Alamat milik Worker terverifikasi serta ambang kesiapan terukur (AC-1)
  - [ ] Matriks akses jaringan (AC-2)
  - [ ] Prosedur pemulihan endpoint (AC-3)
- [ ] Verify it: `/check verify SCP-0022 Menyediakan dua endpoint privat terverifikasi`
- [ ] Test it: `/test SCP-0022 Menyediakan dua endpoint privat terverifikasi`
- [ ] Review it: `/check review SCP-0022 Menyediakan dua endpoint privat terverifikasi`
- [ ] Document it: `/document SCP-0022 Menyediakan dua endpoint privat terverifikasi`


## M3

<a id="scp-0031"></a>

### 31. Pulih dari crash dan putus kendali tanpa duplikasi · in-progress

Membedakan putus jaringan dari host mati.

**Done when:** Trafik bertahan 30 menit tanpa Manager, tugas lama tertolak dan pemindahan berisiko tetap diblokir.

`SCP-0031` · M3 · P0 · Dependensi [SCP-0029](../mandor-manager/scope.md#scp-0029) · PRD 07, 10, 12, 13, KIR-02, FAIL-01, FAIL-02, FAIL-03, NET-05, REC-03 · Area sasaran `crates/mandor-agent/`, `crates/mandor-manager/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0031 Pulih dari crash dan putus kendali tanpa duplikasi` · [docs/specs/mandor-agent/0003-pulih-setelah-partisi.md](../../specs/mandor-agent/0003-pulih-setelah-partisi.md)
- [ ] Build it: `/develop SCP-0031 Pulih dari crash dan putus kendali tanpa duplikasi`
  - [ ] Timeline batas 30, 60 dan 120 detik serta objek asing tetap utuh (AC-1)
  - [ ] Trafik klien dan jumlah assignment (AC-2)
  - [ ] Panduan pemulihan tanpa duplikasi (AC-3)
- [ ] Verify it: `/check verify SCP-0031 Pulih dari crash dan putus kendali tanpa duplikasi`
- [ ] Test it: `/test SCP-0031 Pulih dari crash dan putus kendali tanpa duplikasi`
- [ ] Review it: `/check review SCP-0031 Pulih dari crash dan putus kendali tanpa duplikasi`
- [ ] Document it: `/document SCP-0031 Pulih dari crash dan putus kendali tanpa duplikasi`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
