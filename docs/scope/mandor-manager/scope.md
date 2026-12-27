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

**Done when:** Mutasi tanpa izin atau tanpa audit tertolak dan pencabutan akses menutup sesi serta stream aktif.

`SCP-0011` · M1 · P0 · Dependensi [SCP-0010](../mandor/scope.md#scp-0010) · PRD 06, 18, NODE-01, IAM-01, IAM-02, IAM-04 · Area sasaran `crates/mandor-manager/`, `apps/mandor-console/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0011 Membatasi sesi dan perubahan sesuai peran` · [docs/specs/mandor-manager/0001-akses-dan-audit/index.md](../../specs/mandor-manager/0001-akses-dan-audit/index.md)
- [ ] Build it: `/develop SCP-0011 Membatasi sesi dan perubahan sesuai peran`
  - [ ] Identitas terhubung ke proyek serta matriks lima peran dan dua environment (AC-1)
  - [ ] Stream lama berakhir dan aksi ditolak serta jejak penolakan tanpa mutasi (AC-2)
  - [ ] Prosedur admin dan retensi (AC-3)
- [ ] Verify it: `/check verify SCP-0011 Membatasi sesi dan perubahan sesuai peran`
- [ ] Test it: `/test SCP-0011 Membatasi sesi dan perubahan sesuai peran`
- [ ] Review it: `/check review SCP-0011 Membatasi sesi dan perubahan sesuai peran`
- [ ] Document it: `/document SCP-0011 Membatasi sesi dan perubahan sesuai peran`

<a id="scp-0013"></a>

### 13. Mendaftarkan dua Worker dengan identitas terpisah · in-progress

Mengikat peran dan kemampuan tiap host pada satu sesi sah.

**Done when:** Dua pemakai token yang sama menghasilkan tepat satu identitas dan reboot mempertahankan identitas sah.

`SCP-0013` · M1 · P0 · Dependensi [SCP-0012](../mandor-cli/scope.md#scp-0012) · PRD 05, 06, 22, NODE-02, NODE-03, NET-01, RPC-01, RPC-02 · Area sasaran `crates/mandor-manager/`, `crates/mandor-agent/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah` · [docs/specs/mandor-manager/0002-registrasi-node.md](../../specs/mandor-manager/0002-registrasi-node.md)
- [ ] Build it: `/develop SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`
  - [ ] Kendala konsumsi atomik serta dua Worker dengan inventaris (AC-1)
  - [ ] Tepat satu pemenang dan denial tercatat serta tidak ada sesi lama aktif (AC-2)
  - [ ] Prosedur join dan revoke (AC-3)
- [ ] Verify it: `/check verify SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`
- [ ] Test it: `/test SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`
- [ ] Review it: `/check review SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`
- [ ] Document it: `/document SCP-0013 Mendaftarkan dua Worker dengan identitas terpisah`


## M2

<a id="scp-0018"></a>

### 18. Mengunci digest dari draft proyek · in-progress

Memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi.

**Done when:** Preview tanpa mutasi kedaluwarsa setelah lima menit dan perubahan tag tidak mengganti digest yang ditinjau.

`SCP-0018` · M2 · P0 · Dependensi [SCP-0015](../mandor-console/scope.md#scp-0015) · PRD 08, 16, 21, 24, APP-01, APP-02, BLD-01, SPEC-02, API-01 · Area sasaran `crates/mandor-manager/`, `crates/mandor-core/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0018 Mengunci digest dari draft proyek` · [docs/specs/mandor-manager/0003-draft-dan-preview.md](../../specs/mandor-manager/0003-draft-dan-preview.md)
- [ ] Build it: `/develop SCP-0018 Mengunci digest dari draft proyek`
  - [ ] Versi draft per service serta pratinjau tanpa reservasi (AC-1)
  - [ ] Konflik serta expiry teramati (AC-2)
  - [ ] Contoh input dan diff aman (AC-3)
- [ ] Verify it: `/check verify SCP-0018 Mengunci digest dari draft proyek`
- [ ] Test it: `/test SCP-0018 Mengunci digest dari draft proyek`
- [ ] Review it: `/check review SCP-0018 Mengunci digest dari draft proyek`
- [ ] Document it: `/document SCP-0018 Mengunci digest dari draft proyek`

<a id="scp-0019"></a>

### 19. Memasang versi secret khusus assignment · in-progress

Membatasi pemakaian nilai terlindungi pada beban yang berhak.

**Done when:** Versi lama tetap terikat hingga dicabut, nilai sintetis tidak bocor dan host tanpa sumber resmi menunggu.

`SCP-0019` · M2 · P0 · Dependensi [SCP-0018](scope.md#scp-0018) · PRD 17, SEC-01, SEC-02, SEC-03 · Area sasaran `crates/mandor-manager/`, `crates/mandor-agent/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0019 Memasang versi secret khusus assignment` · [docs/specs/mandor-manager/0004-versi-secret.md](../../specs/mandor-manager/0004-versi-secret.md)
- [ ] Build it: `/develop SCP-0019 Memasang versi secret khusus assignment`
  - [ ] Versi immutable terlindungi serta mount terbatas dan terverifikasi (AC-1)
  - [ ] Bukti pemblokiran dan cleanup serta laporan redaksi semua kanal (AC-2)
  - [ ] Panduan pemulihan kunci (AC-3)
- [ ] Verify it: `/check verify SCP-0019 Memasang versi secret khusus assignment`
- [ ] Test it: `/test SCP-0019 Memasang versi secret khusus assignment`
- [ ] Review it: `/check review SCP-0019 Memasang versi secret khusus assignment`
- [ ] Document it: `/document SCP-0019 Memasang versi secret khusus assignment`

<a id="scp-0025"></a>

### 25. Menyelesaikan rilis dua slot setelah bukti trafik · in-progress

Mengaitkan progres deploy dengan kesiapan dari jalur pengguna.

**Done when:** Status berhasil menunggu kedua slot sehat, konfirmasi rute, akhir drain dan observasi akhir 60 detik.

`SCP-0025` · M2 · P0 · Dependensi [SCP-0022](../mandor-agent/scope.md#scp-0022), [SCP-0024](../mandor-gateway/scope.md#scp-0024) · PRD 03, 11, 15, 21, US-01, REL-01, REL-02, API-01, API-02 · Area sasaran `crates/mandor-manager/`, `crates/mandor-jobs/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik` · [docs/specs/mandor-manager/0005-rilis-dua-slot/index.md](../../specs/mandor-manager/0005-rilis-dua-slot/index.md)
- [ ] Build it: `/develop SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`
  - [ ] Satu ID rilis dan riwayat langkah serta dua replica sehat tanpa rute lama (AC-1)
  - [ ] Bukti penahanan lease dan replay (AC-2)
  - [ ] Jejak rilis dua slot (AC-3)
- [ ] Verify it: `/check verify SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`
- [ ] Test it: `/test SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`
- [ ] Review it: `/check review SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`
- [ ] Document it: `/document SCP-0025 Menyelesaikan rilis dua slot setelah bukti trafik`


## M3

<a id="scp-0029"></a>

### 29. Mengembalikan revisi sehat setelah kegagalan sebagian · in-progress

Menjaga layanan ketika slot kedua gagal dan mendukung cancel serta rollback lewat terminal.

**Done when:** Rollback lokal selesai dalam lima menit. ACK yang hilang tidak melepas slot. Jika rollback gagal, versi sehat tetap tersedia dan status menjadi NeedsIntervention.

`SCP-0029` · M3 · P0 · Dependensi [SCP-0028](../mandor-console/scope.md#scp-0028) · PRD 01, 03, 11, US-02, REL-01, REL-02, REL-03, CLI-03 · Area sasaran `crates/mandor-manager/`, `crates/mandor-jobs/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian` · [docs/specs/mandor-manager/0006-pemulihan-rilis.md](../../specs/mandor-manager/0006-pemulihan-rilis.md)
- [ ] Build it: `/develop SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`
  - [ ] Pembatalan dan kompensasi menjaga kedua slot sampai rute terbukti aman (AC-1)
  - [ ] Uji ACK hilang, batas lima menit dan intervensi ketika pemulihan gagal (AC-2)
  - [ ] Panduan pemulihan manual tersedia (AC-3)
- [ ] Verify it: `/check verify SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`
- [ ] Test it: `/test SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`
- [ ] Review it: `/check review SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`
- [ ] Document it: `/document SCP-0029 Mengembalikan revisi sehat setelah kegagalan sebagian`

<a id="scp-0030"></a>

### 30. Mempromosikan digest, mengubah skala dan menghapus layanan · in-progress

Melindungi konfigurasi tujuan dan mempertahankan audit saat layanan dihentikan.

**Done when:** Promosi tanpa secret tujuan tertolak, skala nol menunggu drain dan hapus menunggu bukti pembersihan.

`SCP-0030` · M3 · P0 · Dependensi [SCP-0029](scope.md#scp-0029) · PRD 08, 11, APP-02, APP-03, REL-03, CLI-03 · Area sasaran `crates/mandor-manager/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan` · [docs/specs/mandor-manager/0007-siklus-layanan.md](../../specs/mandor-manager/0007-siklus-layanan.md)
- [ ] Build it: `/develop SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`
  - [ ] Diff tujuan tanpa secret sumber serta pembersihan dapat dilanjutkan (AC-1)
  - [ ] Penolakan dan audit tersimpan (AC-2)
  - [ ] Panduan promosi, stop dan hapus (AC-3)
- [ ] Verify it: `/check verify SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`
- [ ] Test it: `/test SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`
- [ ] Review it: `/check review SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`
- [ ] Document it: `/document SCP-0030 Mempromosikan digest, mengubah skala dan menghapus layanan`

<a id="scp-0032"></a>

### 32. Mengosongkan Worker setelah kapasitas terbukti · in-progress

Memberi operator pratinjau dampak perawatan host.

**Done when:** Cordon mencegah penempatan baru. Perawatan menunggu pengganti sehat, nol reservasi tertunda dan seluruh port lama aman.

`SCP-0032` · M3 · P0 · Dependensi [SCP-0030](scope.md#scp-0030), [SCP-0031](../mandor-agent/scope.md#scp-0031) · PRD 03, 04, 06, US-03, CLI-03, NODE-02, NET-04 · Area sasaran `crates/mandor-manager/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0032 Mengosongkan Worker setelah kapasitas terbukti` · [docs/specs/mandor-manager/0008-drain-worker.md](../../specs/mandor-manager/0008-drain-worker.md)
- [ ] Build it: `/develop SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`
  - [ ] Cordon dan reservasi menggunakan inventaris yang konsisten (AC-1)
  - [ ] Kedua urutan commit dan pelanjutan drain aman (AC-2)
  - [ ] Daftar periksa izin perawatan tersedia (AC-3)
- [ ] Verify it: `/check verify SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`
- [ ] Test it: `/test SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`
- [ ] Review it: `/check review SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`
- [ ] Document it: `/document SCP-0032 Mengosongkan Worker setelah kapasitas terbukti`

<a id="scp-0033"></a>

### 33. Menelusuri insiden lewat log dan metrik terbatas · in-progress

Menghubungkan permintaan dengan rilis dan host tanpa membocorkan nilai sensitif.

**Done when:** Banjir log menampilkan celah tanpa menghambat heartbeat dan satu gangguan menghasilkan satu insiden beserta pemulihan.

`SCP-0033` · M3 · P0 · Dependensi [SCP-0028](../mandor-console/scope.md#scp-0028) · PRD 25, OBS-01, OBS-02, OBS-03, RPC-03, CLI-03 · Area sasaran `crates/mandor-manager/`, `crates/mandor-agent/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0033 Menelusuri insiden lewat log dan metrik terbatas` · [docs/specs/mandor-manager/0009-telemetri-pilot.md](../../specs/mandor-manager/0009-telemetri-pilot.md)
- [ ] Build it: `/develop SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`
  - [ ] Metrik per menit terhubung ke service serta satu insiden dan status pulih (AC-1)
  - [ ] Jejak heartbeat tetap lancar (AC-2)
  - [ ] Panduan retensi awal (AC-3)
- [ ] Verify it: `/check verify SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`
- [ ] Test it: `/test SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`
- [ ] Review it: `/check review SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`
- [ ] Document it: `/document SCP-0033 Menelusuri insiden lewat log dan metrik terbatas`


## M4

<a id="scp-0043"></a>

### 43. Menahan perubahan produksi sampai disetujui pemeriksa kedua · in-progress

Mengikat persetujuan dan otomasi terbatas pada perubahan yang tepat.

**Done when:** Pemeriksa harus berbeda dari pengusul termasuk pemilik token. Perubahan target, isi, asal Git atau versi secret menggugurkan persetujuan.

`SCP-0043` · M4 · P1 · Dependensi [SCP-0041](../_root/operasi.md#scp-0041) · PRD 04, 18, IAM-03, CLI-05, IAM-04 · Area sasaran `crates/mandor-manager/`, `crates/mandor-cli/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua` · [docs/specs/mandor-manager/0010-persetujuan-produksi.md](../../specs/mandor-manager/0010-persetujuan-produksi.md)
- [ ] Build it: `/develop SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`
  - [ ] Identitas sumber dan dua aktor diperiksa hingga konsumsi izin (AC-1)
  - [ ] Perubahan SHA dan persetujuan pemilik token ditolak (AC-2)
  - [ ] Kebijakan pengusul dan pemeriksa terdokumentasi (AC-3)
- [ ] Verify it: `/check verify SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`
- [ ] Test it: `/test SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`
- [ ] Review it: `/check review SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`
- [ ] Document it: `/document SCP-0043 Menahan perubahan produksi sampai disetujui pemeriksa kedua`

<a id="scp-0045"></a>

### 45. Memperbarui sertifikat otomatis di semua Gateway · in-progress

Menghindari kehilangan layanan ketika penerbit sedang gagal.

**Done when:** Semua Gateway siap sebelum validasi. Respons hilang tidak menggandakan order dan hasil staging tidak mengganti sertifikat produksi yang sah.

`SCP-0045` · M4 · P1 · Dependensi [SCP-0044](../mandor-gateway/scope.md#scp-0044) · PRD 15, TLS-02 · Area sasaran `crates/mandor-manager/`, `crates/mandor-gateway/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0045 Memperbarui sertifikat otomatis di semua Gateway` · [docs/specs/mandor-manager/0011-pembaruan-sertifikat.md](../../specs/mandor-manager/0011-pembaruan-sertifikat.md)
- [ ] Build it: `/develop SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`
  - [ ] Satu order dan seluruh ACK sesuai profil sebelum validasi (AC-1)
  - [ ] Hasil ambigu dan sertifikat staging tidak mengganti pasangan produksi (AC-2)
  - [ ] Prosedur rekonsiliasi dan perpindahan profil tersedia (AC-3)
- [ ] Verify it: `/check verify SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`
- [ ] Test it: `/test SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`
- [ ] Review it: `/check review SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`
- [ ] Document it: `/document SCP-0045 Memperbarui sertifikat otomatis di semua Gateway`

<a id="scp-0046"></a>

### 46. Menjadwalkan drain dan mengirim peringatan terdeduplikasi · in-progress

Mengotomatiskan pemeliharaan, retensi dan ekspor telemetri.

**Done when:** Satu jadwal dan waktu memicu satu job. Drain berhenti aman saat jendela tutup. Notifikasi pemulihan dan retensi sesuai kebijakan.

`SCP-0046` · M4 · P1 · Dependensi [SCP-0044](../mandor-gateway/scope.md#scp-0044) · PRD 02, 25, OBS-01, OBS-02, OBS-03, US-03 · Area sasaran `crates/mandor-manager/`, `crates/mandor-jobs/` · Needs spec: yes

- [x] Design it (spec): `/architect SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi` · [docs/specs/mandor-manager/0012-operasi-terjadwal.md](../../specs/mandor-manager/0012-operasi-terjadwal.md)
- [ ] Build it: `/develop SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`
  - [ ] Satu klaim per jadwal, retensi terukur dan notifikasi hingga pulih (AC-1)
  - [ ] Balapan pembatalan dan akhir jendela menahan perpindahan berikut (AC-2)
  - [ ] Panduan jadwal dan notifikasi tersedia (AC-3)
- [ ] Verify it: `/check verify SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`
- [ ] Test it: `/test SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`
- [ ] Review it: `/check review SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`
- [ ] Document it: `/document SCP-0046 Menjadwalkan drain dan mengirim peringatan terdeduplikasi`

## Legend

`planned` berarti tercatat. `in-progress` dengan hanya kotak desain tercentang berarti desain sudah dikonfirmasi dan implementasi belum dimulai. `done` memerlukan bukti implementasi dan verifikasi. `existing` menandai pekerjaan sebelum alur ini dan `dropped` menandai pembatalan. Langkah yang disarankan adalah kotak kosong pertama setelah dependensi terpenuhi. Area sasaran menunjukkan lokasi rencana saja. Semua fitur aktif memerlukan spec sesuai mandat perencanaan. P2 menunggu keputusan produk setelah pilot.
