# Progres Mandor

**PRD v1.2 · Baseline M0 tertahan pada verifikasi hasil B03 R2. Kode produk belum dibuat.** Persetujuan mencakup arah produk dan penyesuaian rencana. Semua angka kinerja masih berupa target. Matriks Kiri SCP-0001, Gateway SCP-0002 dan web SCP-0003 lulus di lab lokal. Penerimaan produk dan klaim 10× masih menunggu bukti.

[PRD](../prd.md) · [Indeks scope](../scope/index.md) · [Urutan kerja](development-plan.md) · [Jadwal](timeline.md) · [Peta penerimaan](traceability.md) · [Daftar spec](#daftar-keputusan-desain)

## Catatan koordinator

| Tahap | Hasil saat ini |
| --- | --- |
| Produk | Diagnosis operator menjadi hasil utama. DX-01 mengukur enam KPI operator bersama empat KPI teknis. DX-02 memisahkan waktu instalasi dari rilis. Dukungan v1 dibatasi pada HTTP stateless. |
| Cakupan | 60 ID stabil. Dari 53 scope aktif, 43 masuk P0 dan 10 masuk P1. Tujuh usulan P2 tetap di luar jadwal. SCP-0059 dan SCP-0060 ditempatkan sebelum fondasi. |
| Desain | 53 spesifikasi dengan 159 AC dan 277 tugas, didukung 9 berkas alasan. 21 dokumen scope. Spec SCP-0001, SCP-0002 dan SCP-0003 berstatus Accepted. |
| Integrasi | Bukti per revisi, uji baca, diagnosis otomatis dan status rollback menghubungkan Gateway, Manager, CLI dan Console. Penerbitan per grup dan aktivasi rute bersama TLS diuji saat proses mati dan layanan lain berubah. |
| Koreksi sebelumnya | Pertahankan [sembilan perbaikan](traceability.md#sembilan-perbaikan-yang-disetujui), termasuk ACK hilang, konflik reservasi, epoch eksternal, sampel nyata, satu kandidat, HEAD, pemilik token, CA dan akhir jendela drain. |
| Penerimaan | 93 ID kebutuhan eksplisit dan 20 kontrol tanpa ID. M3 memerlukan 26 kasus dan 10 KPI. M4 mengulangnya, menambah T17–T20, enam NFR, latihan pemulihan dan soak 24 jam. |
| Kapasitas | Realistis 465 HO, termasuk 7 HO baseline serta prototipe dan 41 HO tambahan untuk fitur dan verifikasi. Sasaran satu developer dengan empat hari efektif per minggu. Belum ada tanggal mulai. |
| Pemeriksaan struktur | Graf aktif memuat 76 relasi langsung, ditambah 8 relasi backlog. Lihat [peta kebutuhan](traceability.md) untuk keterlacakan per AC. |

## Titik lanjut

Spesifikasi baru terakhir adalah [SCP-0060](../specs/_root/0012-prototipe-diagnosis.md). Gerbang akhir tetap [SCP-0051](../specs/_root/0010-rilis-produksi/index.md). Matriks web [SCP-0003 selesai](../scope/index/SCP-0003/final-report.md). Penerimaan produk masih terbuka.

[SCP-0059 B01](../engineering/scp-0059-b01.md) lulus di lab sintetis. QA AI terpisah telah membekukan [protokol B02](../engineering/scp-0059-b02.md) dan paket eksplorasi. OP-01 melaporkan R2 selesai. [Pemeriksaan kedua salinan](../scope/index/SCP-0059/development-report.md) belum menemukan register. Pertahankan tab dan proses asli. Koordinator mencocokkan lingkungan peramban dan waktu selesai sebelum QA memeriksa bukti privat. Jangan mengulang sesi. [SCP-0001 selesai](../scope/index/SCP-0001/final-report.md) untuk lab lokal dengan filter PREROUTING aktif sebelum Kiri. Proxmox belum diuji. [SCP-0002 selesai di lab lokal](../scope/index/SCP-0002/final-report.md). Tahan M0b sampai semua prasyarat terpenuhi dan tahan SCP-0004 sampai prototipe lulus.

| Gerbang | Scope | Tugas | HO tambahan | Minggu selesai realistis |
| --- | ---: | ---: | ---: | ---: |
| M0 | 4 | 18 | 24 | 6 |
| M0b | 1 | 4 | 4 | 7 |
| M1 | 12 | 57 | 87 | 29 |
| M2 | 11 | 60 | 108 | 56 |
| M3 | 15 | 80 | 139 | 91 |
| M4 | 10 | 58 | 103 | 117 |

### Syarat eksekusi yang masih memerlukan bukti

| Kapan | Pemilik dan bukti | Jika belum tersedia |
| --- | --- | --- |
| M0 dan M0b | Sesi QA AI terpisah dari pembuat meninjau kesetaraan dan membekukan paket B02 khusus eksplorasi M0 dan M0b. Setelah B03, QA AI menilai hasil privat sesuai rubrik beku. Sebelum setiap T29 di M3 dan M4, QA manusia independen wajib mengesahkan protokol dan pasangan baru. Pengesahan AI eksploratif tidak berlaku untuk penerimaan atau klaim 10×. B03 memerlukan minimal satu operator manusia independen yang menjalankan proses saat ini sebelum melihat prototipe. Prototipe memerlukan operator independen dan dua backend sintetis. | Tanpa baseline, tahan prototipe. Batas satu putaran prototipe 4 HO. |
| M0 | Infrastruktur menyediakan VM Linux terisolasi. Runtime, Jaringan dan Frontend menguji Kiri, Pingora dengan kandidat awal OpenSSL dan kompatibilitas Angular beserta generator SDK. | Pertahankan pilihan versi sebagai kandidat sampai matriks lulus. Perbarui jadwal bila salah satu percobaan gagal. |
| Sebelum kredensial nyata | Keamanan serta Infrastruktur mengesahkan IdP, MFA, pengelolaan kunci, penghitung epoch, jaringan, DNS dan retensi sesuai bagian 32. | Gunakan profil lab yang dapat diganti dan data sintetis. |
| T29 dan T30 | Profil estimasi memakai lima operator independen, empat jenis insiden berpasangan dan VM bersih. | Jangan memakai hasil prototipe, label simulasi atau waktu rilis 15 menit sebagai bukti pengukuran ini. |
| Sebelum pilot ERP | [SCP-0041 B06](../engineering/scp-0041-b06.md) memeriksa histogram nyata sibuk dan sepi serta baseline 5xx. Pemilik ERP memvalidasi skema, idempotensi, probe, waktu drain, sampel trafik dan izin alih. Usulan awal 100 permintaan nyata per jendela lima menit untuk keputusan berbasis rasio. | Hanya latihan approval-api. Trafik sintetis tidak memenuhi kebutuhan sampel nyata. |
| M4 | Operasi menyiapkan dua Gateway, LB, host Build, profil CA terpisah, arsip dan lingkungan NFR. Pemilik perubahan menyediakan pemeriksa berbeda. | Tahan keputusan produksi tanpa bukti lengkap pada satu kandidat. |

Belum ada tanggal mulai. Jadwal memakai satu developer dibantu Codex dan empat hari efektif per minggu.

## Ringkasan per workspace

| Workspace | Spec aktif | Scope terkait |
| --- | --- | --- |
| [mandor-runtime-kiri](../scope/mandor-runtime-kiri/scope.md) | 1 | SCP-0001 |
| [mandor-gateway](../scope/mandor-gateway/scope.md) | 4 | SCP-0002, SCP-0023, SCP-0024, SCP-0044 |
| [_root](../scope/_root/index.md) | 12 | SCP-0003, SCP-0004, SCP-0005, SCP-0035, SCP-0039, SCP-0040, SCP-0041, SCP-0047, SCP-0050, SCP-0051, SCP-0059, SCP-0060 |
| [mandor-core](../scope/mandor-core/scope.md) | 1 | SCP-0006 |
| [mandor-store](../scope/mandor-store/scope.md) | 1 | SCP-0007 |
| [mandor-contracts](../scope/mandor-contracts/scope.md) | 1 | SCP-0008 |
| [brand](../scope/brand/scope.md) | 1 | SCP-0009 |
| [mandor](../scope/mandor/scope.md) | 1 | SCP-0010 |
| [mandor-manager](../scope/mandor-manager/scope.md) | 12 | SCP-0011, SCP-0013, SCP-0018, SCP-0019, SCP-0025, SCP-0029, SCP-0030, SCP-0032, SCP-0033, SCP-0043, SCP-0045, SCP-0046 |
| [mandor-cli](../scope/mandor-cli/scope.md) | 2 | SCP-0012, SCP-0026 |
| [mandor-agent](../scope/mandor-agent/scope.md) | 3 | SCP-0014, SCP-0022, SCP-0031 |
| [mandor-console](../scope/mandor-console/scope.md) | 6 | SCP-0015, SCP-0027, SCP-0028, SCP-0034, SCP-0036, SCP-0048 |
| [website](../scope/website/scope.md) | 2 | SCP-0016, SCP-0038 |
| [docs](../scope/docs/scope.md) | 3 | SCP-0017, SCP-0037, SCP-0049 |
| [mandor-jobs](../scope/mandor-jobs/scope.md) | 1 | SCP-0020 |
| [mandor-scheduler](../scope/mandor-scheduler/scope.md) | 1 | SCP-0021 |
| [mandor-build](../scope/mandor-build/scope.md) | 1 | SCP-0042 |

Total 53 spec di 17 area. Sembilan direktori memakai `index.md` dan `rationale.md`. Berkas alasan tidak dihitung sebagai desain tambahan. P2 menyimpan tujuh usulan di [backlog](../scope/_root/backlog.md).

## Daftar keputusan desain

Setiap tautan membuka spec utama. Untuk keputusan besar, bagian Rationale menuju dokumen alasan di direktori yang sama. Kolom dampak mencatat biaya dan batas desain. Keputusan berikut menjadi dasar estimasi dan masih memerlukan verifikasi. Status `Proposed` dipertahankan sampai tahap implementasi yang sesuai.

| Fase dan scope | Spec | Keputusan | Dampak |
| --- | --- | --- | --- |
| M0 · SCP-0059 | [docs/specs/_root/0011-baseline-diagnosis.md](../specs/_root/0011-baseline-diagnosis.md) | Pengukuran operator sebelum prototipe | Lab sintetis, protokol QA beku dan baseline manusia independen |
| M0 · SCP-0001 | [docs/specs/mandor-runtime-kiri/0001-pemulihan-linux.md](../specs/mandor-runtime-kiri/0001-pemulihan-linux.md) | Matriks Kiri termasuk reboot tanpa tmpfs | Awal proses menunggu berkas wajib dan tiga probe baru mendahului trafik |
| M0 · SCP-0002 | [docs/specs/mandor-gateway/0001-rotasi-dua-domain.md](../specs/mandor-gateway/0001-rotasi-dua-domain.md) | Penanda persisten sebelum pergantian memori | Uji urutan terbalik dan proses mati pada tiap batas aktivasi |
| M0 · SCP-0003 | [docs/specs/_root/0001-kompatibilitas-web.md](../specs/_root/0001-kompatibilitas-web.md) | Matriks artefak terbit dan build beku | Pembaruan tertahan jika satu konsumen gagal |
| M0b · SCP-0060 | [docs/specs/_root/0012-prototipe-diagnosis.md](../specs/_root/0012-prototipe-diagnosis.md) | Prototipe dua Worker dan satu ringkasan diagnosis | Satu putaran dibatasi 4 HO, kelayakan harus terbukti sebelum fondasi |
| M1 · SCP-0004 | [docs/specs/_root/0002-fondasi-monorepo/index.md](../specs/_root/0002-fondasi-monorepo/index.md) | Satu workspace per bahasa dan proses terpisah | Perubahan fondasi memicu pemeriksaan lintas target |
| M1 · SCP-0005 | [docs/specs/_root/0003-standar-perubahan.md](../specs/_root/0003-standar-perubahan.md) | Satu pemeriksaan lokal dan CI yang setara | Pemeriksaan bersama menambah waktu setiap perubahan |
| M1 · SCP-0006 | [docs/specs/mandor-core/0001-identitas-manifest.md](../specs/mandor-core/0001-identitas-manifest.md) | Model domain bertipe dengan satu skema manifest | Perubahan skema memerlukan regenerasi konsumen |
| M1 · SCP-0008 | [docs/specs/mandor-contracts/0001-kontrak-kendali/index.md](../specs/mandor-contracts/0001-kontrak-kendali/index.md) | Kontrak berversi dan binding hasil generator | Perubahan kecil memerlukan regenerasi dan pemeriksaan |
| M1 · SCP-0007 | [docs/specs/mandor-store/0001-model-dan-integritas/index.md](../specs/mandor-store/0001-model-dan-integritas/index.md) | Migrasi aditif dengan batas integritas di dua penyimpanan | Dua mesin memerlukan dua rangkaian migrasi |
| M1 · SCP-0009 | [docs/specs/brand/0001-bahasa-tampilan/index.md](../specs/brand/0001-bahasa-tampilan/index.md) | Tema resmi dengan tabel status ringkas | Perubahan token perlu diuji pada tiga target |
| M1 · SCP-0010 | [docs/specs/mandor/0001-instalasi-lokal.md](../specs/mandor/0001-instalasi-lokal.md) | Bootstrap lokal idempoten dan unit per peran | Operator memelihara akun serta direktori per proses |
| M1 · SCP-0011 | [docs/specs/mandor-manager/0001-akses-dan-audit/index.md](../specs/mandor-manager/0001-akses-dan-audit/index.md) | OIDC terpusat dengan pemeriksaan izin setiap aksi | Setiap akses membutuhkan status sesi terkini |
| M1 · SCP-0012 | [docs/specs/mandor-cli/0001-konteks-dan-node.md](../specs/mandor-cli/0001-konteks-dan-node.md) | Doctor lokal baca saja dan pemeriksaan online berizin | Prasyarat lokal masih dapat diperiksa tanpa Manager |
| M1 · SCP-0013 | [docs/specs/mandor-manager/0002-registrasi-node.md](../specs/mandor-manager/0002-registrasi-node.md) | Token sekali pakai dan sertifikat per identitas | Rotasi memerlukan waktu host yang akurat |
| M1 · SCP-0014 | [docs/specs/mandor-agent/0001-replica-pertama.md](../specs/mandor-agent/0001-replica-pertama.md) | Satu assignment lab nyata berlabel | Operator perlu menentukan host dan slot secara eksplisit |
| M1 · SCP-0015 | [docs/specs/mandor-console/0001-status-pertama.md](../specs/mandor-console/0001-status-pertama.md) | Ringkasan status berbasis observasi terakhir | UI perlu memperlihatkan data yang sudah usang |
| M2 · SCP-0018 | [docs/specs/mandor-manager/0003-draft-dan-preview.md](../specs/mandor-manager/0003-draft-dan-preview.md) | Preview tetap dengan status kelayakan pemulihan | Bukti skema dari pemilik harus tetap berlaku saat eksekusi |
| M2 · SCP-0020 | [docs/specs/mandor-jobs/0001-antrean-dan-replay.md](../specs/mandor-jobs/0001-antrean-dan-replay.md) | Outbox transaksional dan sewa dengan token percobaan | Penyapu dan pengukuran antrean tetap dibutuhkan |
| M2 · SCP-0021 | [docs/specs/mandor-scheduler/0001-kapasitas-dan-port.md](../specs/mandor-scheduler/0001-kapasitas-dan-port.md) | Simulasi deterministik dan reservasi terkunci | Slot populer menambah konflik transaksi |
| M2 · SCP-0019 | [docs/specs/mandor-manager/0004-versi-secret.md](../specs/mandor-manager/0004-versi-secret.md) | Versi terenkripsi terikat assignment | Kehilangan penyimpan kunci menahan start baru |
| M2 · SCP-0022 | [docs/specs/mandor-agent/0002-endpoint-privat.md](../specs/mandor-agent/0002-endpoint-privat.md) | Verifikasi dua jalur sebelum menerima trafik | Probe kedua memperpanjang pemanasan |
| M2 · SCP-0023 | [docs/specs/mandor-gateway/0002-snapshot-dan-rute.md](../specs/mandor-gateway/0002-snapshot-dan-rute.md) | Snapshot penuh per grup dengan atribusi per revisi | Pemulihan satu layanan menjaga perubahan layanan lain |
| M2 · SCP-0024 | [docs/specs/mandor-gateway/0003-domain-dan-tls.md](../specs/mandor-gateway/0003-domain-dan-tls.md) | Kunci terpisah dari snapshot rute | Aktivasi harus menunggu dua jenis data |
| M2 · SCP-0025 | [docs/specs/mandor-manager/0005-rilis-dua-slot/index.md](../specs/mandor-manager/0005-rilis-dua-slot/index.md) | Pengalihan per slot disertai uji baca dan diagnosis | Kegagalan saat observasi menahan langkah berikutnya |
| M2 · SCP-0026 | [docs/specs/mandor-cli/0002-deploy-terminal.md](../specs/mandor-cli/0002-deploy-terminal.md) | CLI memakai API dan melanjutkan inspeksi berdasarkan ID | Pemanggil menyimpan kunci dan ID operasi |
| M2 · SCP-0027 | [docs/specs/mandor-console/0002-proyek-dan-layanan.md](../specs/mandor-console/0002-proyek-dan-layanan.md) | Wizard bertahap dengan draft berversi | Formulir harus menjaga versi saat berpindah layar |
| M2 · SCP-0028 | [docs/specs/mandor-console/0003-linimasa-https.md](../specs/mandor-console/0003-linimasa-https.md) | Satu linimasa trafik, diagnosis dan kelayakan rollback | Kedua klien membedakan data usang dan nol |
| M3 · SCP-0029 | [docs/specs/mandor-manager/0006-pemulihan-rilis.md](../specs/mandor-manager/0006-pemulihan-rilis.md) | Kompensasi sebagai deployment baru | Kedua slot dipertahankan selama status ACK belum pasti |
| M3 · SCP-0031 | [docs/specs/mandor-agent/0003-pulih-setelah-partisi.md](../specs/mandor-agent/0003-pulih-setelah-partisi.md) | Pemulihan berbasis kepemilikan dan bukti isolasi | Tanpa bukti aman, pengganti bisa menunggu operator |
| M3 · SCP-0030 | [docs/specs/mandor-manager/0007-siklus-layanan.md](../specs/mandor-manager/0007-siklus-layanan.md) | Promosi digest dengan konfigurasi tujuan | Target harus lengkap sebelum promosi |
| M3 · SCP-0032 | [docs/specs/mandor-manager/0008-drain-worker.md](../specs/mandor-manager/0008-drain-worker.md) | Drain bertahap dengan simulasi kapasitas | Izin perawatan menunggu seluruh reservasi aman |
| M3 · SCP-0033 | [docs/specs/mandor-manager/0009-telemetri-pilot.md](../specs/mandor-manager/0009-telemetri-pilot.md) | Log lokal terbatas dengan agregat terpusat | Baris lama dapat hilang dan memerlukan tanda Gap |
| M3 · SCP-0035 | [docs/specs/_root/0004-backup-dan-upgrade/index.md](../specs/_root/0004-backup-dan-upgrade/index.md) | Restore terisolasi sebelum membuka penulis | Penghitung epoch eksternal dan isolasi penulis diperlukan |
| M3 · SCP-0034 | [docs/specs/mandor-console/0004-operasi-dan-trafik.md](../specs/mandor-console/0004-operasi-dan-trafik.md) | Panel diagnosis terhubung ke tindakan berizin | Banyak state perlu dihapus saat berpindah proyek |
| M3 · SCP-0036 | [docs/specs/mandor-console/0005-administrasi-instalasi.md](../specs/mandor-console/0005-administrasi-instalasi.md) | Pengaturan terpisah menurut lingkup | Filter dan kolom perlu diuji lintas peran |
| M3 · SCP-0017 | [docs/specs/docs/0001-panduan-berversi.md](../specs/docs/0001-panduan-berversi.md) | Panduan Markdown berversi yang dirender statis | Indeks perlu dibangun ulang per versi |
| M3 · SCP-0016 | [docs/specs/website/0001-beranda-statis.md](../specs/website/0001-beranda-statis.md) | Beranda prerender dengan tautan versi stabil | Pergantian rilis memerlukan render ulang |
| M3 · SCP-0037 | [docs/specs/docs/0002-panduan-operasi.md](../specs/docs/0002-panduan-operasi.md) | Indeks lokal per bahasa dan versi | Setiap versi memiliki artefak indeks sendiri |
| M3 · SCP-0038 | [docs/specs/website/0002-fitur-dan-unduhan.md](../specs/website/0002-fitur-dan-unduhan.md) | Manifest publik terverifikasi sebelum menampilkan unduhan | Penerbitan tergantung integritas manifest |
| M3 · SCP-0039 | [docs/specs/_root/0005-artefak-terpisah.md](../specs/_root/0005-artefak-terpisah.md) | Graf dampak dengan publikasi terpisah | Peta dependensi harus mengikuti perubahan struktur |
| M3 · SCP-0040 | [docs/specs/_root/0006-migrasi-percontohan.md](../specs/_root/0006-migrasi-percontohan.md) | Migrasi paralel satu API dengan jalur balik | Satu konsumen aktif dan seri 5xx terpisah di kedua arah |
| M3 · SCP-0041 | [docs/specs/_root/0007-pilot-internal/index.md](../specs/_root/0007-pilot-internal/index.md) | Penerimaan P0, manfaat operator dan validasi sampel ERP B06 | Perubahan kandidat mengulang 26 kasus dan 10 KPI |
| M4 · SCP-0042 | [docs/specs/mandor-build/0001-build-terisolasi.md](../specs/mandor-build/0001-build-terisolasi.md) | Build terisolasi dengan satu digest hasil registry | HEAD yang tidak dapat diverifikasi menahan promosi |
| M4 · SCP-0043 | [docs/specs/mandor-manager/0010-persetujuan-produksi.md](../specs/mandor-manager/0010-persetujuan-produksi.md) | Permintaan persetujuan terpisah dengan satu keputusan final | Pemilik token adalah pengusul. Sumber dan preview diperiksa ulang |
| M4 · SCP-0044 | [docs/specs/mandor-gateway/0004-dua-gateway.md](../specs/mandor-gateway/0004-dua-gateway.md) | Keanggotaan wajib dibekukan per snapshot | Satu anggota terlambat dapat menahan drain |
| M4 · SCP-0045 | [docs/specs/mandor-manager/0011-pembaruan-sertifikat.md](../specs/mandor-manager/0011-pembaruan-sertifikat.md) | Order ACME tunggal per domain | Jika respons hilang, penggantian order menunggu rekonsiliasi |
| M4 · SCP-0046 | [docs/specs/mandor-manager/0012-operasi-terjadwal.md](../specs/mandor-manager/0012-operasi-terjadwal.md) | Pemicu UTC tersimpan dan pengiriman keluar terdeduplikasi | Akhir jendela menahan slot berikutnya sampai izin baru |
| M4 · SCP-0047 | [docs/specs/_root/0008-pemulihan-titik-waktu.md](../specs/_root/0008-pemulihan-titik-waktu.md) | Pencadangan dasar mingguan dan arsip WAL kontinu | Arsip harus dipantau dan diuji setiap bulan |
| M4 · SCP-0048 | [docs/specs/mandor-console/0006-integrasi-produksi.md](../specs/mandor-console/0006-integrasi-produksi.md) | Riwayat promosi menyatukan build dan keputusan | Beberapa sumber perlu diselaraskan setelah reconnect |
| M4 · SCP-0050 | [docs/specs/_root/0009-kapasitas-dan-soak.md](../specs/_root/0009-kapasitas-dan-soak.md) | Tiga putaran identik dan observasi kontinu | Profil penuh perlu lab khusus dan waktu kalender |
| M4 · SCP-0049 | [docs/specs/docs/0003-panduan-produksi.md](../specs/docs/0003-panduan-produksi.md) | Panduan produksi berpasangan dengan kegagalan nyata | Perubahan perilaku perlu memperbarui beberapa panduan |
| M4 · SCP-0051 | [docs/specs/_root/0010-rilis-produksi/index.md](../specs/_root/0010-rilis-produksi/index.md) | Gerbang produksi untuk satu kandidat | Ulangi 30 kasus dan 10 KPI, NFR, pemulihan dan migrasi balik |

## Log pelaksanaan

### 2026-12-28T18:10:55+07:00 · M0 · SCP-0059 · B01 · berjalan

- Leader memeriksa main pada 8856c94, 53 desain dicentang dan 7 usulan P2 ditunda. Catatan pemulihan lokal di `docs/scope/index/SCP-0059/resume-report.md`.
- Sesi Developer menerima tugas memeriksa masukan AC-1. Estimasi 1 HO. Realisasi dan waktu tunggu belum terukur.
- Berikutnya periksa profil lab, pilihan API, operator dan keputusan sampel. Belum ada pengukuran operator.

### 2026-12-28T18:12:14+07:00 · M0 · SCP-0059 B01 terhambat · SCP-0003 B01 siap

- Pemilik proyek mengonfirmasi data belum tersedia. Formulir B01 lokal di `docs/engineering/scp-0059-b01.md` masih kosong. Semua AC terbuka. Lanjutkan B01 saat Infrastruktur, QA dan pemilik ERP memberikan bukti.
- Izin lab lokal terbatas pada SCP-0003. Pemeriksaan awal di container Linux arm64 dengan Node 26.10.0 berhasil membaca metadata npm untuk @ojiepermana/angular 22.3.41. Kompatibilitas belum terbukti.
- Berikutnya uji matriks peer dan tiga target. Belum ada realisasi HO terverifikasi.

### 2026-12-28T18:13:33+0700 · M0 · SCP-0003 · B01 berjalan

- Sesi dev03web sudah mengonfirmasi penugasan dan menerima batas lab. Desain dipertahankan sesuai fondasi.md baris 53. Periksa matriks peer dan bukti ekspor sebelum B02. Belum ada AC lulus.

### 2026-12-28T18:14:19+0700 · M0 · SCP-0003 · B01 · perubahan ekspor publik

- Metadata npm dan deklarasi TypeScript dalam tarball 22.3.41 diperiksa terpisah oleh Developer dan Leader. /theme/shell/app, /theme/shell/web dan /theme/page tidak diekspor. Gunakan /layout/shell/app, /layout/shell/web dan /layout/page dengan PageComponent untuk percobaan. /theme/styles tetap berlaku.
- Periksa build dan render sebelum menetapkan perubahan acuan. SDK memakai skematik resmi ng generate @ojiepermana/angular:sdk. AC-1 masih terbuka.

### 2026-12-28T18:18:12+0700 · M0 · SCP-0003 · B01 dan B02 · hasil sementara

- Di runner Linux arm64, Node 26.10.0 dan Bun 1.5.0 tersedia. npm ls --all keluar 0. Tiga target ada di lab, lockfile menunggu pengujian ulang.
- Pemeriksaan HTML hasil prerender menemukan ShellWeb dan teks Mandor Website serta Mandor Docs. Satu perintah build keluar 1. Periksa penyebab dan hasil Console sebelum menutup AC-1.

### 2026-12-28T18:19:57+0700 · M0 · SCP-0003 · B02 · serah terima ke sesi tersendiri

- Developer melaporkan B01 dan tiga build produksi berhasil. Leader menemukan HTML Console dan kegagalan uji render tambahan NG0201 ChartContext2. Periksa penyedia konteks grafik di controls.ts lalu ulangi render. B03 sampai B05 belum berjalan.
- Pekerja awal berhenti. Lanjutkan di thread khusus SCP-0003. SCP-0059, SCP-0001 dan SCP-0002 memiliki sesi pemeriksaan terpisah, tanpa izin perubahan saat terhambat.

### 2026-12-28T18:21:02+0700 · M0 · SCP-0003 · B02 berjalan
- Hasil dan bukti — Checkpoint diambil alih. [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — Log Console gagal NG0201 pada ChartContext2.
- Keputusan dan hambatan — AC-1 terbuka.
- Waktu — Rencana 2 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — Uji provider di lab.

### 2026-12-28T18:24:33+0700 · M0 · SCP-0003 · B02 selesai
- Hasil dan bukti — BUG-001 selesai. ChartContainer menyediakan konteks. [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — Developer mengulang render Console dari fixture, keluar 0. Leader memeriksa HTML tiga target dan metadata npm sebelum serta sesudah bun add.
- Keputusan dan hambatan — Gunakan ekspor layout pada 22.3.41. Verifikasi terpadu masih diperlukan.
- Waktu — Rencana 2 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — B03, bandingkan hasil generator SDK.

### 2026-12-28T18:25:33+0700 · M0 · SCP-0003 · B03 pemeriksaan awal
- Hasil dan bukti — Dua keluaran SDK berisi 26 berkas identik. [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — diff -r dan tsc strict keluar 0 pada salinan Leader.
- Keputusan dan hambatan — AC-2 menunggu uji penolakan drift dan isolasi artefak.
- Waktu — Rencana 1 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — Periksa integrasi Console lalu B04.

### 2026-12-28T18:27:17+0700 · M0 · SCP-0003 · B03 selesai, B04 berjalan
- Hasil dan bukti — Model, HttpClient dan dua hash SDK cocok. HTML memuat STALE 0 true 202 sample 503 true. [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — Generator, tsc dan SSR lulus. Nama stats.json keliru, pemeriksaan ulang memakai graf browser dan server Angular.
- Keputusan dan hambatan — Tidak ada input SDK privat pada kedua situs. Manifest berbeda ditolak oleh Bun.
- Waktu — Rencana 1 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — Jalankan perintah CI terpadu pada direktori baru.

### 2026-12-28T18:30:01+0700 · M0 · SCP-0003 · B04 selesai
- Hasil dan bukti — Bun memasang 259 paket dari lockfile beku. [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — Registry, peer, integritas dan uji negatif berjalan. Dua hash SDK cocok.
- Keputusan dan hambatan — Data berasal dari fixture saja.
- Waktu — Rencana 1 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — B05, cocokkan graf artefak dan panduan CI.

### 2026-12-28T18:31:33+0700 · M0 · SCP-0003 · B05 dan verifikasi selesai
- Hasil dan bukti — Matriks CI selesai pada 11:30:27 UTC. AC-1 sampai AC-3 lulus di lab. [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — Node matrix.mjs dan uji ulang build.mjs dengan pemeriksaan elemen formulir, dialog serta tabel keluar 0.
- Keputusan dan hambatan — Pertahankan 22.3.41 dan jalur layout. T27 lengkap masih menunggu binary dan integrasi.
- Waktu — Rencana 1 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — Review independen atas seluruh diff sejak 8856c94.

### 2026-12-28T18:33:25+0700 · M0 · SCP-0003 · Review selesai
- Hasil dan bukti — Astra 6.3 menyetujui dengan dua catatan kecil. [Tinjauan](../scope/index/SCP-0003/review-report.md) [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — 14 berkas ekspor ada, runtime sesuai dan kegagalan rename direktori parsial dapat menutupi pesan awal.
- Keputusan dan hambatan — Tidak ada temuan penghambat. CI tetap gagal apabila simulasi gagal.
- Waktu — Rencana 6 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — Tester menguji revisi 06c0f3c secara terpisah.

### 2026-12-28T18:34:51+0700 · M0 · SCP-0003 · Test selesai
- Hasil dan bukti — [Tester](../scope/index/SCP-0003/test-report.md) mengekstrak arsip Git 06c0f3c ke direktori kosong. [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — node matrix.mjs dan perbandingan lock sebelum serta sesudah keluar 0 pada 11:34:25 UTC.
- Keputusan dan hambatan — Semua AC web lulus. Dua postinstall diblokir oleh kebijakan instalasi lab.
- Waktu — Rencana 6 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — Tutup dokumentasi dan periksa commit sebelum push.

### 2026-12-28T18:35:24+0700 · M0 · SCP-0003 · Dokumentasi selesai
- Hasil dan bukti — [Laporan akhir](../scope/index/SCP-0003/final-report.md) dan indeks menandai eksperimen selesai. [Bukti web](../scope/index/SCP-0003/development-report.md)
- Pemeriksaan — git diff --check sejak 8856c94 lulus, 1.079 tautan lokal mengarah ke berkas terlacak dan fixture identik dengan 06c0f3c.
- Keputusan dan hambatan — Catatan SCP-0059 tetap lokal. Izin push hanya mencakup SCP-0003 dan progres bersama.
- Waktu — Rencana 6 HO, realisasi dan waktu tunggu belum diukur.
- Berikutnya — Koordinator menunggu bukti profil dan keputusan ERP untuk SCP-0059 B01. M0b tetap tertahan.

### 2026-12-28T18:22:22+0700 · M0 · SCP-0002 · B01 · berjalan

- Izin lab lokal dikonfirmasi. Pemeriksaan Linux aarch64 dengan jaringan terisolasi berhasil. AC masih terbuka. Rencana 7 HO, realisasi belum diukur.
- Berikutnya rekam versi serta identitas kedua backend dari sisi klien.

### 2026-12-28T18:27:06+0700 · M0 · SCP-0002 · B01 · persiapan build

- Cargo.lock merekam Pingora 0.9.1. Clippy di host keluar 101 karena CMake tidak tersedia. Build dan lint dipindahkan ke lingkungan Linux yang menyertakan CMake. Belum ada hasil trafik.

### 2026-12-28T18:31:01+0700 · M0 · SCP-0002 · B01 · selesai

- [Enam respons 200](../scope/index/SCP-0002/development-report.md#b01) dari dua backend, diperiksa ulang secara terpisah. Pemeriksaan antarmuka lab hanya menghitung perangkat jaringan. Berikutnya B02 untuk kontinuitas AC-1.

### 2026-12-28T18:31:36+0700 · M0 · SCP-0002 · B02 · kalibrasi

- Klien berurutan memerlukan sekitar 13 detik untuk 500 permintaan. Percobaan itu gagal mencapai target. Klien menjadwalkan permintaan setiap 10 ms dengan 12 thread, tetap memeriksa setiap respons. Tunggu hasil lima menit sebelum menilai AC-1.

### 2026-12-28T18:38:38+0700 · M0 · SCP-0002 · B02 sampai B05 dan verifikasi · selesai

- [Verifikasi AC-1 sampai AC-3](../scope/index/SCP-0002/development-report.md) mencakup 30.000 permintaan, penolakan TLS, 12 penghentian proses dan dua kegagalan startup yang diharapkan. Laju rata-rata 99,986 per detik dengan jeda penjadwalan hingga 2.968,68 ms. Berikutnya review independen dan pengulangan oleh Tester.

### 2026-12-28T18:40:59+0700 · M0 · SCP-0002 · review · perbaikan

- [BUG-001](../scope/index/SCP-0002/bugs/BUG-001.md) menahan kelulusan. Ulangi pengujian setelah klien menjamin satu pembaca per socket dan memeriksa cakupan handshake di luar jendela aktivasi.

### 2026-12-28T18:47:19+0700 · M0 · SCP-0002 · verifikasi ulang

- [Perbaikan klien dan pengulangan](../scope/index/SCP-0002/development-report.md) memenuhi delapan kelompok handshake dan semua batas penghentian. Jeda penjadwalan terbesar 136,16 ms. Lanjutkan review ulang sebelum tes independen.

### 2026-12-28T18:48:49+0700 · M0 · SCP-0002 · review · selesai

- [Tinjauan independen](../scope/index/SCP-0002/review-report.md) menyetujui ee4c54d tanpa temuan tersisa. Berikutnya uji dari arsip bersih.

### 2026-12-28T18:55:46+0700 · M0 · SCP-0002 · tes · selesai

- [Pengujian arsip e3be3d3](../scope/index/SCP-0002/test-report.md) lulus, termasuk 30.000 respons, 12 pemulihan dan sembilan simulasi regresi. Berikutnya sinkronkan catatan keputusan dan batas lab.

### 2026-12-28T18:56:20+0700 · M0 · SCP-0002 · selesai

- [Hasil akhir](../scope/index/SCP-0002/final-report.md) dan prosedur pemulihan tersedia. B01 sampai B05 dan seluruh langkah GA selesai. Estimasi awal 7 HO dipertahankan karena realisasi HO manusia tidak diukur.
- Hentikan pekerjaan di batas SCP-0002. T10 dengan Manager tetap untuk M2. M0b menunggu prasyarat lainnya.

### 2026-12-28T19:38:22+07:00 · M0 · SCP-0001 · B01 · berjalan

- Izin lab lokal khusus mencakup VM sementara. [B01](../specs/mandor-runtime-kiri/0001-pemulihan-linux.md#build-plan) menunggu inventaris sebelum dan sesudah siklus image sintetis. SHA512 Debian dan SHA256 paket Kiri cocok dengan daftar penerbit.
- Rencana B01 1 HO dari 8 HO. Realisasi manusia belum diukur. AC-1 sampai AC-3 masih terbuka.

### 2026-12-28T19:40:25+07:00 · M0 · SCP-0001 · B01 · selesai

- [Siklus image](../scope/index/SCP-0001/development-report.md#b01) pada Kiri 0.3.4 berhasil. Inventaris 0 → 1 → 0 dan Gateway menerima 200. Berikutnya B02 untuk batas efektif dan port.

### 2026-12-28T19:41:30+07:00 · M0 · SCP-0001 · B02 · selesai

- [Batas efektif](../scope/index/SCP-0001/development-report.md#b02) sesuai inspect. Beban terpisah membuktikan throttling, batas memori dan penolakan PID ke 257. Bind privat cocok. Berikutnya B03 untuk tiga putaran per jenis restart.

### 2026-12-28T19:44:18+07:00 · M0 · SCP-0001 · B03 · berjalan

- [Enam putaran](../scope/index/SCP-0001/development-report.md#b03) memulihkan satu assignment dan tiga probe baru. Saat penghentian teratur daemon, PID lama hilang dan koneksi baru ditolak. Berikutnya periksa reboot guest nyata tanpa berkas wajib.

### 2026-12-28T19:47:55+07:00 · M0 · SCP-0001 · B03 · putaran awal

- [Tiga reboot](../scope/index/SCP-0001/development-report.md#reboot-guest) menyelesaikan sembilan restart. Nol exec aplikasi sebelum mount sah dan tiga probe baru masing masing setelah pemulihan. Berikutnya B04 memeriksa penolakan dan stop.

### 2026-12-28T19:49:12+07:00 · M0 · SCP-0001 · B04 · pengujian ulang

- [Bind tanpa filter dan filter INPUT gagal](../scope/index/SCP-0001/development-report.md#b04). Rute ke IP yang sama memberi 200 kepada jaringan lain. Filter PREROUTING membuang enam paket dan Gateway tetap mendapat 200. Berikutnya ulangi sembilan restart dengan ketergantungan systemd pada filter sebelum menguji stop.

### 2026-12-28T19:53:56+07:00 · M0 · SCP-0001 · B04 · isolasi terverifikasi

- [Profil PREROUTING](../scope/index/SCP-0001/development-report.md#profil-final-dengan-filter-sebelum-kiri) menjaga isolasi setelah sembilan restart. Filter aktif mendahului Kiri pada tiga boot. Berikutnya pastikan stop bertahan sesudah lima crash.

### 2026-12-28T19:55:27+07:00 · M0 · SCP-0001 · B04 · selesai

- [Lima crash dan stop](../scope/index/SCP-0001/development-report.md#penolakan-dan-penghentian) terverifikasi. Penghitung tetap lima dan PID nol setelah restart daemon. Digest salah menahan create. Berikutnya tetapkan batas dukungan.

### 2026-12-28T19:55:56+07:00 · M0 · SCP-0001 · B05 dan verifikasi · selesai

- [Matriks keputusan](../scope/index/SCP-0001/development-report.md#b05) memenuhi tiga AC pada profil lokal dengan PREROUTING. Bind saja dan INPUT gagal. Proxmox belum diuji. Berikutnya tinjauan independen dan pengujian ulang.

### 2026-12-28T20:00:13+07:00 · M0 · SCP-0001 · tinjauan

- [Tinjauan independen](../scope/index/SCP-0001/review-report.md) menyetujui eafb3e4 dengan dua catatan minor. Pelengkap prosedur menjelaskan LF pada berkas wajib, urutan probe dan pemeriksaan setelah stop. Berikutnya uji ulang profil final.

### 2026-12-28T20:05:13+07:00 · M0 · SCP-0001 · pengujian independen · pemulihan lab

- Enam restart pulih. Pada boot 45eda980 pengendali kehilangan koneksi setelah simulasi mount gagal. Wrapper membukukan satu penghentian akibat batas memori dan QEMU telah mati. Putaran ini dikeluarkan dari hasil.
- QEMU dinyalakan kembali pada disk yang sama dengan cache translasi TCG 96 MiB. RAM guest, kebijakan Kiri dan batas aplikasi tetap. Pulihkan kondisi awal lalu jalankan tiga reboot lengkap.

### 2026-12-28T20:11:43+07:00 · M0 · SCP-0001 · pengujian independen · selesai

- [Uji ulang 6ea4cb4](../scope/index/SCP-0001/test-report.md) lulus. Tiga reboot lengkap setelah pemulihan, enam restart lainnya dan lima crash memenuhi matriks. Stop bertahan setelah restart daemon. Inventaris akhir kosong. Berikutnya dokumentasi dan sinkronisasi status.

### 2026-12-28T20:13:27+07:00 · M0 · SCP-0001 · selesai

- [Keputusan dan batas dukungan](../scope/index/SCP-0001/final-report.md) tersedia. Lab sementara sudah dibuang. B01 sampai B05 dan semua langkah GA selesai. Estimasi awal 8 HO dipertahankan, realisasi manusia tidak diukur.
- Ketiga matriks teknis lokal lulus. M0b masih menunggu baseline SCP-0059. T02 produk tetap memerlukan pengujian integrasi. Pekerjaan sesi ini berhenti pada SCP-0001.

### 2026-12-28T20:42:28+07:00 · SCP-0059 · Pilihan B

- Keputusan pengguna menggantikan prasyarat ERP pada B01. Gunakan lab lokal terisolasi dengan `approval-api` HTTP stateless sintetis, PostgreSQL berisi data dummy dan generator trafik sintetis. Jangan mengakses produksi. [Formulir B01](../engineering/scp-0059-b01.md) siap diisi. Belum ada hasil pengukuran atau pengesahan QA.
- B02 memerlukan pembekuan rubrik, kasus tersamar dan tenggat oleh QA dengan kunci jawaban terpisah. B03 memerlukan minimal satu operator manusia independen yang menjalankan proses saat ini sebelum melihat prototipe. M0b tetap menunggu B03. Ketiga matriks lokal tetap lulus. T29 memakai pasangan baru untuk menguji target 10×.
- Pada M3, SCP-0041 B06 memerlukan keputusan pemilik ERP atas API HTTP stateless berisiko rendah, histogram permintaan nyata per lima menit saat sibuk dan sepi, baseline 5xx yang sebanding dan kecukupan sampel. Tahan B07 bila bukti atau izin belum lengkap. Trafik sintetis dan probe tidak dihitung sebagai sampel nyata. [Formulir ERP](../engineering/scp-0041-b06.md) memuat kebutuhan awal yang dipindahkan. Estimasi tetap 465 HO dengan asumsi [jadwal](timeline.md).
- OP-01 menyatakan bersedia sebagai operator independen dan belum melihat prototipe. Simulasikan proses pembanding dengan Dokploy, log aplikasi dan pemeriksaan HTTP di lab terisolasi. Kesediaan ini belum membuktikan hasil B03. QA menyimpan kunci, rincian insiden dan jawaban peserta di luar Git dan percakapan. Bagikan hanya rekap tersanitasi dan referensi bukti tanpa isi jawaban.
- Langkah berikutnya adalah merekonsiliasi checkpoint lama dengan keputusan ini dan menjalankan B01. Semua AC SCP-0059 masih terbuka.

### 2026-12-28T20:47:13+07:00 · M0 · SCP-0059 · B01 berjalan

Lanjut dari 784e532. Docker kiri Linux arm64 tersedia. Profil lokal menggantikan prasyarat ERP. Rencana 1 HO untuk dua jendela sintetis dan audit isolasi. Waktu tunggu QA dan operator terpisah.

### 2026-12-28T20:51:46+07:00 · M0 · SCP-0059 · B01 pengukuran dimulai

Uji singkat 6 detik lulus dengan 20 permintaan sintetis dan dua probe. Jendela penuh pertama dimulai sekitar 13.51 UTC. Audit langsung Docker kiri memeriksa tiga peran pada satu jaringan internal. Hasil AC-1 masih menunggu kedua jendela.

### 2026-12-28T20:53:21+07:00 · M0 · SCP-0059 · B01 tinjauan awal

Konteks kiri terverifikasi memakai socket Unix lokal. Audit langsung dikoreksi untuk menerima mount tmpfs saja. Tiga peran lulus pemeriksaan satu jaringan internal tanpa port terbit. Reviewer meminta pemeriksaan endpoint otomatis, pembersihan saat interupsi dan salinan tetap skrip bagi kedua putaran. Pengukuran tetap berjalan dengan sumber API dan generator yang sama.

### 2026-12-28T20:57:03+07:00 · M0 · SCP-0059 · B01 putaran pertama

Pengukuran pertama selama 300.001 ms mencatat 1.000 respons sintetis termasuk 50 HTTP 503 terkontrol dan 30 probe. Putaran kedua memakai jaringan baru. Audit independen memeriksa isolasi kedua putaran. Empat uji luring perubahan pemeriksaan socket dan pembersihan lulus. Verifikasi agregat dan uji singkat akhir masih menunggu.

### 2026-12-28T21:03:15+07:00 · M0 · SCP-0059 · B01 selesai

[AC-1 dan bukti](../scope/index/SCP-0059/development-report.md) lulus. Dua jendela lima menit menghasilkan hitungan yang sama. Satu peringatan penjadwalan Node tanpa respons terlambat. Tinjauan ulang disetujui, empat uji luring dan uji singkat terpisah lulus. Estimasi 1 HO, durasi beban sekitar 10 menit di luar persiapan. Realisasi HO belum dikalibrasi. Berikutnya B02 untuk QA manusia. B03 dan M0b tertahan.

### 2026-12-28T21:05:07+07:00 · M0 · SCP-0059 · B02 persiapan berjalan

B01 terintegrasi pada dd49d53. Rencana B02 1 HO untuk protokol dan persiapan kasus. Siapkan pembanding lokal untuk OP-01, pisahkan materi privat dan tahan pengukuran sampai pengesahan QA manusia. Belum ada hasil manusia.

### 2026-12-28T21:08:08+07:00 · M0 · SCP-0059 · B02 draf tersedia

[Protokol v1](../engineering/scp-0059-b02.md) dan empat pasangan simulasi disiapkan sebagai draf. Berkas privat berada di luar repo. Validasi bentuk oleh pendamping teknis tidak menggantikan penilaian kesetaraan oleh QA manusia. Tanpa pengesahan atau sesi OP-01. Selanjutnya uji layanan dengan contoh terpisah.

### 2026-12-28T21:12:23+07:00 · M0 · SCP-0059 · B02 verifikasi peramban

Contoh temporer terpisah terkunci saat versi alat berubah di tengah latihan. Pada pengulangan dengan versi tetap, halaman petunjuk tanpa timer, mulai eksplisit, Dokploy, log, HTTP, pemuatan ulang, identifikasi dan pengiriman berfungsi. Alat berhenti sebelum kasus berikutnya. Peninjau meminta uji kemunduran jam lintas restart. Belum ada sesi OP-01.

### 2026-12-28T21:14:06+07:00 · M0 · SCP-0059 · B02 tertahan untuk QA manusia

[Laporan persiapan](../scope/index/SCP-0059/development-report.md) memuat tinjauan teknis, 12 uji contoh lulus serta [halaman petunjuk lokal](http://127.0.0.1:59059/) yang terkunci tanpa timer. Batas 300 detik merupakan usulan sebelum pembekuan. QA manusia independen perlu memeriksa paket, menyetujui rubrik dan mengesahkan versi di mesin lab yang diawasi. Belum ada pengesahan atau pengukuran manusia. B03 dan M0b tertahan. Estimasi B02 1 HO, realisasi belum dikalibrasi. Catat waktu tunggu QA terpisah. Commit persiapan teknis tidak menutup scope.

### 2026-12-30T14:16:25+07:00 · M0 · SCP-0059 · B02 LANJUT

Pilihan pengguna menggantikan syarat QA manusia untuk eksplorasi saja. B01 tetap lulus. Layanan lama dihentikan tanpa percobaan. Periksa paket secara privat sebelum pembekuan.

### 2026-12-30T14:21:18+07:00 · M0 · SCP-0059 · B02 lulus, B03 menunggu OP-01

[Hasil pemeriksaan](../scope/index/SCP-0059/development-report.md) mencatat pembekuan oleh AI-01 untuk eksplorasi. Halaman petunjuk siap dengan nol percobaan saat diperiksa. Hanya OP-01 memulai pengukuran sebelum paparan prototipe. Setelah empat percobaan, QA AI menilai secara privat. Tahan M0b sampai keputusan dan seluruh gerbang terpenuhi. T29 tetap memerlukan pengesahan QA manusia independen dan pasangan baru.

### 2026-12-30T14:49:47+07:00 · M0 · SCP-0059 · B03 · terhambat

- Hasil dan bukti — [Rekonsiliasi B03](../scope/index/SCP-0059/development-report.md) mempertahankan AC-1 dan AC-2. AC-3 masih terbuka.
- Pemeriksaan — Pada `a9346a2`, paket lulus pemeriksaan integritas. QA AI terpisah mengonfirmasi register tidak ditemukan pada instans lab dan seluruh penghitung lokal nol.
- Keputusan dan hambatan — Tahan penilaian, M0b dan pengulangan. Koordinator menelusuri bukti di lingkungan asal bersama OP-01 tanpa mengumpulkan jawaban di percakapan.
- Waktu — Rencana 1 HO. Durasi kerja peserta dan waktu tunggu belum terverifikasi.
- Berikutnya — SCP-0059 B03 memerlukan register asli yang cocok dengan paket beku. Bila bukti tidak dapat dipulihkan, QA menentukan tindak lanjut sesuai [protokol](../engineering/scp-0059-b02.md).

### 2026-12-30T15:29:22+07:00 · M0 · SCP-0059 · B03 · pengulangan disiapkan

- Hasil dan bukti — OP-01 mengonfirmasi pesan akhir pada alamat dan komputer lab. [Pemeriksaan awal](../scope/index/SCP-0059/development-report.md) tetap dicatat.
- Pemeriksaan — Pada `c2cd42e`, operasi `open` pada proses asli menunjukkan status siap, urutan nol dan belum ada kasus selesai. Pemeriksaan privat atas paket, lokasi alternatif dan berkas sementara terkait tidak menemukan register yang bisa dinilai.
- Keputusan dan hambatan — QA AI terpisah memutuskan ulang karena paparan mungkin terjadi. Penyebab selisih belum diketahui. Layanan lama dihentikan setelah verifikasi terakhir. Paket lama tetap disimpan.
- Waktu — Rencana awal 1 HO. Upaya tambahan untuk pengulangan dan durasi sesi awal belum dihitung.
- Berikutnya — Siapkan B03 R2 dengan empat pasangan baru, rubrik dan tenggat yang sama. Verifikasi penyimpanan ganda dan kode akhir pada demo sebelum pengesahan privat.

### 2026-12-30T15:33:19+07:00 · M0 · SCP-0059 · B03 · menunggu OP-01

- Hasil dan bukti — [R2](../scope/index/SCP-0059/development-report.md) siap dengan empat pasangan baru yang dibekukan oleh QA AI terpisah. AC-1 dan AC-2 tetap lulus. AC-3 terbuka.
- Pemeriksaan — 21 tes lulus. Demo empat kasus memverifikasi kode akhir, mulai ulang dan pemulihan. Saat layanan R2 diperiksa belum ada percobaan peserta.
- Keputusan dan hambatan — OP-01 perlu menjalani pengulangan mandiri. Simpan laporan sesi awal sebagai kejadian yang belum dapat dinilai. Tahan M0b dan klaim manfaat.
- Waktu — Rencana awal 1 HO. Waktu tunggu peserta dan durasi aktual belum diketahui.
- Berikutnya — Setelah B03 R2, QA AI memeriksa kedua salinan serta kode akhir sesuai [panduan](../../tests/contract/baseline/session/README.md) dan menilai register secara privat dengan rubrik beku.

### 2026-12-30T17:02:44+07:00 · M0 · SCP-0059 · B03 R2 · terhambat

- Hasil dan bukti — [Rekonsiliasi R2](../scope/index/SCP-0059/development-report.md) mempertahankan AC-1 dan AC-2. AC-3 masih terbuka.
- Pemeriksaan — Pada `c92cc31`, integritas paket lulus. QA AI independen mengonfirmasi bahwa kedua register tidak ditemukan. Proses asli menunjukkan nol kasus selesai.
- Keputusan dan hambatan — Tahan penilaian dan M0b. Kode akhir belum dapat dicocokkan. Tidak ada sumber untuk pemulihan otomatis.
- Waktu — Rencana awal 1 HO. Durasi peserta dan waktu tunggu belum terverifikasi.
- Berikutnya — Koordinator menelusuri lingkungan asal bersama OP-01. QA memerlukan bukti asli yang sesuai dengan [protokol](../engineering/scp-0059-b02.md) sebelum menilai.
