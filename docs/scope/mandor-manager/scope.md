# Scope: mandor-manager

[Indeks monorepo](../index.md) memuat pemilik dan urutan kerja lintas area.

**Build approach:** Tracer Bullet (satu tindakan nyata melewati setiap lapisan sebelum menambah kemampuan).

**Workflow:** GA (verifikasi, pengujian, tinjauan independen dan dokumentasi).

Anda dapat menyesuaikan urutan kerja setelah dependensi terpenuhi. Nomor dan ID tetap. Bukti penerimaan produk mengikuti [PRD](../../prd.md).

## At a glance

| # | Feature | Phase | Status |
| --- | --- | --- | --- |
| 11 | Membatasi sesi dan perubahan sesuai peran · `SCP-0011` | M1 · P0 | in-progress |
| 13 | Mendaftarkan dua Worker dengan identitas terpisah · `SCP-0013` | M1 · P0 | in-progress |
| 18 | Mengunci digest dari draft proyek · `SCP-0018` | M2 · P0 | in-progress |
| 19 | Memasang versi secret khusus assignment · `SCP-0019` | M2 · P0 | in-progress |
| 25 | Menyelesaikan rilis dua slot setelah bukti trafik · `SCP-0025` | M2 · P0 | in-progress |
| 29 | Mengembalikan revisi sehat setelah kegagalan sebagian · `SCP-0029` | M3 · P0 | in-progress |
| 30 | Mempromosikan digest, mengubah skala dan menghapus layanan · `SCP-0030` | M3 · P0 | in-progress |
| 32 | Mengosongkan Worker setelah kapasitas terbukti · `SCP-0032` | M3 · P0 | in-progress |
| 33 | Menelusuri insiden lewat log dan metrik terbatas · `SCP-0033` | M3 · P0 | in-progress |
| 43 | Menahan perubahan produksi sampai disetujui pemeriksa kedua · `SCP-0043` | M4 · P1 | in-progress |
| 45 | Memperbarui sertifikat otomatis di semua Gateway · `SCP-0045` | M4 · P1 | in-progress |
| 46 | Menjadwalkan drain dan mengirim peringatan terdeduplikasi · `SCP-0046` | M4 · P1 | in-progress |

## M1

<a id="scp-0011"></a>

### 11. Membatasi sesi dan perubahan sesuai peran · in-progress

Memberi admin pertama akses terlacak dan melindungi proyek lain.

**Done when:** Pencabutan peran mengakhiri sesi serta stream terkait. Audit menunjukkan keputusan dan cakupan tanpa membocorkan data proyek lain.

`SCP-0011` · M1 · P0 · Dependensi [SCP-0010](../mandor/scope.md#scp-0010) · PRD 06, 18, NODE-01, IAM-01, IAM-02, IAM-04 · Area sasaran `crates/mandor-manager/`, `apps/mandor-console/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0011 Membatasi sesi dan perubahan sesuai peran` · [docs/specs/mandor-manager/0001-akses-dan-audit/index.md](../../specs/mandor-manager/0001-akses-dan-audit/index.md)
- [ ] Build it: `/develop SCP-0011 Membatasi sesi dan perubahan sesuai peran`
  - [ ] Identitas terhubung ke proyek serta matriks lima peran dan dua environment (AC-1)
  - [ ] Stream lama berakhir dan aksi ditolak serta jejak penolakan tanpa mutasi (AC-2)
  - [ ] Sesi tercabut, stream berhenti dan bukti audit terpisah per proyek (AC-3)
- [ ] Verify it: `/check verify SCP-0011 Membatasi sesi dan perubahan sesuai peran`
- [ ] Test it: `/test SCP-0011 Membatasi sesi dan perubahan sesuai peran`
- [ ] Review it: `/check review SCP-0011 Membatasi sesi dan perubahan sesuai peran`
- [ ] Document it: `/document SCP-0011 Membatasi sesi dan perubahan sesuai peran`

<a id="scp-0013"></a>

### 13. Mendaftarkan dua Worker dengan identitas terpisah · in-progress

Mengikat peran dan kemampuan tiap host pada satu sesi sah.

**Done when:** Setelah respons join hilang, Worker yang sah mendapat kembali sertifikat yang sama. Pencabutan mengakhiri sesi dan menolak koneksi ulang.

`SCP-0013` · M1 · P0 · Dependensi [SCP-0012](../mandor-cli/scope.md#scp-0012) · PRD 01, 05, 06, 22, NODE-02, NODE-03, NET-01, RPC-01, RPC-02, DX-02 · Area sasaran `crates/mandor-manager/`, `crates/mandor-agent/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah` · [docs/specs/mandor-manager/0002-registrasi-node.md](../../specs/mandor-manager/0002-registrasi-node.md)
- [ ] Build it: `/develop SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`
  - [ ] Kendala konsumsi atomik serta dua Worker dengan inventaris (AC-1)
  - [ ] Tepat satu pemenang dan denial tercatat serta tidak ada sesi lama aktif (AC-2)
  - [ ] Pemulihan respons hilang mengembalikan sertifikat yang sama dan revoke memutus akses (AC-3)
- [ ] Verify it: `/check verify SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`
- [ ] Test it: `/test SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`
- [ ] Review it: `/check review SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`
- [ ] Document it: `/document SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`


## M2

<a id="scp-0018"></a>

### 18. Mengunci digest dari draft proyek · in-progress

Memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi.

**Done when:** Preview mengunci digest selama lima menit. Kelayakan rollback menampilkan target, alasan dan bukti pemilik ERP. Perubahan bukti memerlukan peninjauan ulang.

`SCP-0018` · M2 · P0 · Dependensi [SCP-0015](../mandor-console/scope.md#scp-0015) · PRD 08, 11, 16, 21, 24, APP-01, APP-02, BLD-01, SPEC-02, API-01, REL-05 · Area sasaran `crates/mandor-manager/`, `crates/mandor-core/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0018 Mengunci digest dari draft proyek` · [docs/specs/mandor-manager/0003-draft-dan-preview.md](../../specs/mandor-manager/0003-draft-dan-preview.md)
- [ ] Build it: `/develop SCP-0018 Mengunci digest dari draft proyek`
  - [ ] Dua jalur preview memberi digest, kapasitas dan kelayakan rollback tanpa reservasi (AC-1)
  - [ ] Input ganda, beban non-HTTP dan perubahan usang ditolak (AC-2)
  - [ ] Tag berubah tidak mengganti digest dan bukti lama tidak mengizinkan eksekusi baru (AC-3)
- [ ] Verify it: `/check verify SCP-0018 Mengunci digest dari draft proyek`
- [ ] Test it: `/test SCP-0018 Mengunci digest dari draft proyek`
- [ ] Review it: `/check review SCP-0018 Mengunci digest dari draft proyek`
- [ ] Document it: `/document SCP-0018 Mengunci digest dari draft proyek`

<a id="scp-0019"></a>

### 19. Memasang versi secret khusus assignment · in-progress

Membatasi pemakaian nilai terlindungi pada beban yang berhak.

**Done when:** Setelah reboot tanpa tmpfs, proses yang memerlukan secret tetap tertahan. Ketika sumber resmi pulih, satu proses mulai dengan versi yang sah dan menunggu probe baru sebelum melayani trafik.

`SCP-0019` · M2 · P0 · Dependensi [SCP-0018](scope.md#scp-0018) · PRD 17, SEC-01, SEC-02, SEC-03 · Area sasaran `crates/mandor-manager/`, `crates/mandor-agent/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0019 Memasang versi secret khusus assignment` · [docs/specs/mandor-manager/0004-versi-secret.md](../../specs/mandor-manager/0004-versi-secret.md)
- [ ] Build it: `/develop SCP-0019 Memasang versi secret khusus assignment`
  - [ ] Versi per revisi tetap dan pencabutan menahan rollback terkait (AC-1)
  - [ ] Nilai sintetis tidak muncul di keluaran atau penyimpanan terbuka (AC-2)
  - [ ] Reboot tanpa tmpfs menahan start hingga sumber pulih lalu satu proses lulus probe (AC-3)
- [ ] Verify it: `/check verify SCP-0019 Memasang versi secret khusus assignment`
- [ ] Test it: `/test SCP-0019 Memasang versi secret khusus assignment`
- [ ] Review it: `/check review SCP-0019 Memasang versi secret khusus assignment`
- [ ] Document it: `/document SCP-0019 Memasang versi secret khusus assignment`

<a id="scp-0025"></a>

### 25. Menyelesaikan rilis dua slot setelah bukti trafik · in-progress

Mengaitkan progres deploy dengan kesiapan dari jalur pengguna.

**Done when:** Rilis memerlukan dua slot sehat, rute terkonfirmasi, drain selesai dan 60 detik observasi akhir tanpa gangguan. Kegagalan pada detik ke-59 mencegah sukses.

`SCP-0025` · M2 · P0 · Dependensi [SCP-0022](../mandor-agent/scope.md#scp-0022), [SCP-0024](../mandor-gateway/scope.md#scp-0024) · PRD 01, 03, 11, 14, 15, 21, 25, US-01, REL-01, REL-02, API-01, API-02, DX-01, OBS-04, REL-04, REL-05, GW-04 · Area sasaran `crates/mandor-manager/`, `crates/mandor-jobs/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik` · [docs/specs/mandor-manager/0005-rilis-dua-slot/index.md](../../specs/mandor-manager/0005-rilis-dua-slot/index.md)
- [ ] Build it: `/develop SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`
  - [ ] Satu ID menghubungkan respons HTTPS dan penghitung per revisi di dua klien (AC-1)
  - [ ] ACK tertunda atau uji fungsi gagal melindungi slot sehat tanpa menimpa rute lain (AC-2)
  - [ ] Gangguan detik ke-59 menahan sukses dan menunjukkan alasan di kedua klien (AC-3)
- [ ] Verify it: `/check verify SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`
- [ ] Test it: `/test SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`
- [ ] Review it: `/check review SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`
- [ ] Document it: `/document SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`


## M3

<a id="scp-0029"></a>

### 29. Mengembalikan revisi sehat setelah kegagalan sebagian · in-progress

Menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal.

**Done when:** Perubahan skema ERP atau pencabutan secret setelah preview menghentikan otomasi yang tidak lagi layak. Kedua klien menampilkan mode, alasan, bukti dan tindakan aman.

`SCP-0029` · M3 · P0 · Dependensi [SCP-0028](../mandor-console/scope.md#scp-0028) · PRD 01, 03, 11, 14, US-02, REL-01, REL-02, REL-03, CLI-03, DX-01, REL-04, REL-05, GW-04 · Area sasaran `crates/mandor-manager/`, `crates/mandor-jobs/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian` · [docs/specs/mandor-manager/0006-pemulihan-rilis.md](../../specs/mandor-manager/0006-pemulihan-rilis.md)
- [ ] Build it: `/develop SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`
  - [ ] Kompensasi dalam lima menit dengan image lokal menjaga rute layanan lain (AC-1)
  - [ ] Bukti ACK dan fungsi melindungi slot sehat atau memicu intervensi (AC-2)
  - [ ] Perubahan bukti skema atau secret menghentikan otomasi dan menjelaskan pilihan aman (AC-3)
- [ ] Verify it: `/check verify SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`
- [ ] Test it: `/test SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`
- [ ] Review it: `/check review SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`
- [ ] Document it: `/document SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`

<a id="scp-0030"></a>

### 30. Mempromosikan digest, mengubah skala dan menghapus layanan · in-progress

Melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan.

**Done when:** Penghapusan tetap Deleting sampai rute ditarik, koneksi selesai dan proses berhenti. Saat dilanjutkan, satu penghapusan tuntas dengan jejak audit yang tetap dapat dibaca.

`SCP-0030` · M3 · P0 · Dependensi [SCP-0029](scope.md#scp-0029) · PRD 08, 11, APP-02, APP-03, REL-03, CLI-03, REL-05 · Area sasaran `crates/mandor-manager/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan` · [docs/specs/mandor-manager/0007-siklus-layanan.md](../../specs/mandor-manager/0007-siklus-layanan.md)
- [ ] Build it: `/develop SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`
  - [ ] Digest tetap dan bukti rollback milik lingkungan tujuan (AC-1)
  - [ ] Kekurangan secret atau konfirmasi menghentikan aksi dan tercatat (AC-2)
  - [ ] Proses hapus dapat dilanjutkan setelah ACK lengkap dan audit tetap terbaca (AC-3)
- [ ] Verify it: `/check verify SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`
- [ ] Test it: `/test SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`
- [ ] Review it: `/check review SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`
- [ ] Document it: `/document SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`

<a id="scp-0032"></a>

### 32. Mengosongkan Worker setelah kapasitas terbukti · in-progress

Memberi operator pratinjau dampak perawatan host.

**Done when:** Izin perawatan tetap tertahan selama ada reservasi, instruksi tertunda, koneksi, proses atau port yang belum aman. Setelah pemeriksaan lengkap, Worker tetap Cordoned.

`SCP-0032` · M3 · P0 · Dependensi [SCP-0030](scope.md#scp-0030), [SCP-0031](../mandor-agent/scope.md#scp-0031) · PRD 03, 04, 06, US-03, CLI-03, NODE-02, NET-04 · Area sasaran `crates/mandor-manager/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0032 Mengosongkan Worker setelah kapasitas terbukti` · [docs/specs/mandor-manager/0008-drain-worker.md](../../specs/mandor-manager/0008-drain-worker.md)
- [ ] Build it: `/develop SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`
  - [ ] Cordon dan reservasi menggunakan inventaris yang konsisten (AC-1)
  - [ ] Kedua urutan commit dan pelanjutan drain aman (AC-2)
  - [ ] Setelah restart, perawatan tetap tertahan sampai seluruh bukti lengkap (AC-3)
- [ ] Verify it: `/check verify SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`
- [ ] Test it: `/test SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`
- [ ] Review it: `/check review SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`
- [ ] Document it: `/document SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`

<a id="scp-0033"></a>

### 33. Menelusuri insiden lewat log dan metrik terbatas · in-progress

Menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif.

**Done when:** Kedua klien menyajikan revisi, waktu bukti dan langkah aman yang sama. Nol trafik hanya tampil dari data lengkap dan segar. Diagnosis tanpa bukti cukup menyebut pemeriksaan yang masih diperlukan.

`SCP-0033` · M3 · P0 · Dependensi [SCP-0028](../mandor-console/scope.md#scp-0028) · PRD 01, 25, OBS-01, OBS-02, OBS-03, RPC-03, CLI-03, DX-01, OBS-04 · Area sasaran `crates/mandor-manager/`, `crates/mandor-agent/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0033 Menelusuri insiden lewat log dan metrik terbatas` · [docs/specs/mandor-manager/0009-telemetri-pilot.md](../../specs/mandor-manager/0009-telemetri-pilot.md)
- [ ] Build it: `/develop SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`
  - [ ] Agregat tiap revisi cocok dengan klien dan replay tidak menggandakan hasil (AC-1)
  - [ ] Heartbeat tetap lancar dan laporan hilang terlihat usang (AC-2)
  - [ ] Dua klien membedakan nol dari data usang dan memberi langkah aman (AC-3)
- [ ] Verify it: `/check verify SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`
- [ ] Test it: `/test SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`
- [ ] Review it: `/check review SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`
- [ ] Document it: `/document SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`


## M4

<a id="scp-0043"></a>

### 43. Menahan perubahan produksi sampai disetujui pemeriksa kedua · in-progress

Mengikat persetujuan dan otomasi terbatas pada perubahan yang tepat.

**Done when:** Perubahan bukti kompatibilitas, versi skema atau target rollback menggugurkan persetujuan lama meski digest tetap. Keputusan baru memerlukan pemeriksa berbeda dan MFA.

`SCP-0043` · M4 · P1 · Dependensi [SCP-0041](../_root/operasi.md#scp-0041) · PRD 04, 11, 18, IAM-03, CLI-05, IAM-04, REL-05 · Area sasaran `crates/mandor-manager/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua` · [docs/specs/mandor-manager/0010-persetujuan-produksi.md](../../specs/mandor-manager/0010-persetujuan-produksi.md)
- [ ] Build it: `/develop SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`
  - [ ] Identitas sumber dan dua aktor diperiksa hingga konsumsi izin (AC-1)
  - [ ] Perubahan SHA dan persetujuan pemilik token ditolak (AC-2)
  - [ ] Bukti atau target pemulihan berubah memerlukan persetujuan baru (AC-3)
- [ ] Verify it: `/check verify SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`
- [ ] Test it: `/test SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`
- [ ] Review it: `/check review SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`
- [ ] Document it: `/document SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`

<a id="scp-0045"></a>

### 45. Memperbarui sertifikat otomatis di semua Gateway · in-progress

Menghindari kehilangan layanan ketika penerbit sedang gagal.

**Done when:** Setelah restart, setiap Gateway menyajikan pasangan rute dan sertifikat produksi yang disahkan dan masih sah. Jika tidak ada pasangan sah, handshake ditolak.

`SCP-0045` · M4 · P1 · Dependensi [SCP-0044](../mandor-gateway/scope.md#scp-0044) · PRD 15, TLS-02 · Area sasaran `crates/mandor-manager/`, `crates/mandor-gateway/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0045 Memperbarui sertifikat otomatis di semua Gateway` · [docs/specs/mandor-manager/0011-pembaruan-sertifikat.md](../../specs/mandor-manager/0011-pembaruan-sertifikat.md)
- [ ] Build it: `/develop SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`
  - [ ] Satu order dan seluruh ACK sesuai profil sebelum validasi (AC-1)
  - [ ] Hasil ambigu dan sertifikat staging tidak mengganti pasangan produksi (AC-2)
  - [ ] Sesudah restart, pasangan aktif dan Applied cocok dengan bukti klien (AC-3)
- [ ] Verify it: `/check verify SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`
- [ ] Test it: `/test SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`
- [ ] Review it: `/check review SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`
- [ ] Document it: `/document SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`

<a id="scp-0046"></a>

### 46. Menjadwalkan drain dan mengirim peringatan terdeduplikasi · in-progress

Mengotomatiskan pemeliharaan, retensi dan ekspor telemetri.

**Done when:** Klaim ganda tertolak dan slot baru menunggu jendela sah. Pengiriman ulang memakai ID semula. Retensi menjaga bukti dan digest yang masih dirujuk.

`SCP-0046` · M4 · P1 · Dependensi [SCP-0044](../mandor-gateway/scope.md#scp-0044) · PRD 02, 25, OBS-01, OBS-02, OBS-03, US-03 · Area sasaran `crates/mandor-manager/`, `crates/mandor-jobs/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi` · [docs/specs/mandor-manager/0012-operasi-terjadwal.md](../../specs/mandor-manager/0012-operasi-terjadwal.md)
- [ ] Build it: `/develop SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`
  - [ ] Satu klaim per jadwal, retensi terukur dan notifikasi hingga pulih (AC-1)
  - [ ] Balapan pembatalan dan akhir jendela menahan perpindahan berikut (AC-2)
  - [ ] Notifikasi terdeduplikasi dan bukti pemulihan terlindungi saat pemangkasan (AC-3)
- [ ] Verify it: `/check verify SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`
- [ ] Test it: `/test SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`
- [ ] Review it: `/check review SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`
- [ ] Document it: `/document SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
