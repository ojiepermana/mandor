# Progres perencanaan Mandor

**PRD v1.2 · Rancangan diperbarui, implementasi belum dimulai.** Persetujuan mencakup arah produk dan penyesuaian rencana. Semua angka kinerja masih berupa target. Tidak ada hasil lab, instalasi, penerimaan atau bukti pencapaian 10×.

[PRD](../prd.md) · [Indeks scope](../scope/index.md) · [Urutan kerja](development-plan.md) · [Jadwal](timeline.md) · [Peta penerimaan](traceability.md) · [Daftar spec](#daftar-keputusan-desain)

## Catatan koordinator

| Tahap | Hasil saat ini |
| --- | --- |
| Produk | Diagnosis operator menjadi hasil utama. DX-01 mengukur enam KPI operator bersama empat KPI teknis. DX-02 memisahkan waktu instalasi dari rilis. Dukungan v1 dibatasi pada HTTP stateless. |
| Cakupan | 60 ID stabil. Dari 53 scope aktif, 43 masuk P0 dan 10 masuk P1. Tujuh usulan P2 tetap di luar jadwal. SCP-0059 dan SCP-0060 ditempatkan sebelum fondasi. |
| Desain | 53 spesifikasi Proposed dengan 159 AC dan 277 tugas, didukung 9 berkas alasan. 21 dokumen scope. Hanya langkah desain yang ditandai. |
| Integrasi | Bukti per revisi, uji baca, diagnosis otomatis dan status rollback menghubungkan Gateway, Manager, CLI dan Console. Penerbitan per grup dan aktivasi rute bersama TLS diuji saat proses mati dan layanan lain berubah. |
| Koreksi sebelumnya | Pertahankan [sembilan perbaikan](traceability.md#sembilan-perbaikan-yang-disetujui), termasuk ACK hilang, konflik reservasi, epoch eksternal, sampel nyata, satu kandidat, HEAD, pemilik token, CA dan akhir jendela drain. |
| Penerimaan | 93 ID kebutuhan eksplisit dan 20 kontrol tanpa ID. M3 memerlukan 26 kasus dan 10 KPI. M4 mengulangnya, menambah T17–T20, enam NFR, latihan pemulihan dan soak 24 jam. |
| Kapasitas | Realistis 465 HO, termasuk 7 HO baseline serta prototipe dan 41 HO tambahan untuk fitur dan verifikasi. Sasaran satu developer dengan empat hari efektif per minggu. Belum ada tanggal mulai. |
| Pemeriksaan struktur | Graf aktif memuat 76 relasi langsung, ditambah 8 relasi backlog. Lihat [peta kebutuhan](traceability.md) untuk keterlacakan per AC. |

## Titik lanjut

Spesifikasi baru terakhir adalah [SCP-0060](../specs/_root/0012-prototipe-diagnosis.md). Gerbang akhir tetap [SCP-0051](../specs/_root/0010-rilis-produksi/index.md). Belum ada langkah pembangunan atau verifikasi produk yang selesai.

Sesudah ada instruksi implementasi, mulai dari [SCP-0059 B01](../specs/_root/0011-baseline-diagnosis.md) untuk menilai sampel dan merekam pembanding sebelum operator melihat prototipe. Eksperimen teknis pertama tetap [SCP-0001](../specs/mandor-runtime-kiri/0001-pemulihan-linux.md). Matriks dapat dikerjakan bila sesi operator belum tersedia. Jangan memulai fondasi SCP-0004 sebelum ketiga matriks dan keputusan prototipe M0b lulus.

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
| M0 dan M0b | QA membekukan rubrik, pilihan aman, pembanding dan histogram calon pilot. Pemilik ERP menilai kecukupan sampel. Prototipe memerlukan operator independen dan dua backend sintetis. | Tanpa baseline, tahan prototipe. Jika sampel pengguna kurang, tahan kelulusan pilot. Batas satu putaran prototipe 4 HO. |
| M0 | Infrastruktur menyediakan VM Linux terisolasi. Runtime, Jaringan dan Frontend menguji Kiri, Pingora dengan kandidat awal OpenSSL dan kompatibilitas Angular beserta generator SDK. | Pertahankan pilihan versi sebagai kandidat sampai matriks lulus. Perbarui jadwal bila salah satu percobaan gagal. |
| Sebelum kredensial nyata | Keamanan serta Infrastruktur mengesahkan IdP, MFA, pengelolaan kunci, penghitung epoch, jaringan, DNS dan retensi sesuai bagian 32. | Gunakan profil lab yang dapat diganti dan data sintetis. |
| T29 dan T30 | Profil estimasi memakai lima operator independen, empat jenis insiden berpasangan dan VM bersih. | Jangan memakai hasil prototipe, label simulasi atau waktu rilis 15 menit sebagai bukti pengukuran ini. |
| Sebelum pilot ERP | Pemilik ERP memvalidasi skema, idempotensi, probe, waktu drain, sampel trafik dan izin alih. Usulan awal 100 permintaan nyata per jendela lima menit untuk keputusan berbasis rasio. | Hanya latihan approval-api. Trafik sintetis tidak memenuhi kebutuhan sampel nyata. |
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
| M0 · SCP-0059 | [docs/specs/_root/0011-baseline-diagnosis.md](../specs/_root/0011-baseline-diagnosis.md) | Pengukuran operator sebelum prototipe | Pembanding memerlukan kasus setara dan sampel calon API |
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
| M3 · SCP-0041 | [docs/specs/_root/0007-pilot-internal/index.md](../specs/_root/0007-pilot-internal/index.md) | Penerimaan P0 dan manfaat operator | Perubahan kandidat mengulang 26 kasus dan 10 KPI |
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
