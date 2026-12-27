# Progres perencanaan Mandor

**27 Desember 2026 · Perencanaan final M0 sampai M4**

Pengguna mengonfirmasi seluruh desain dan menyetujui sembilan rekomendasi terakhir. Semua koreksi sudah diterapkan. Tidak ada keputusan desain yang menghalangi penutupan perencanaan. Implementasi belum dimulai.

[Indeks scope](../scope/index.md) · [Rencana pengembangan](development-plan.md) · [Jadwal](timeline.md) · [Peta kebutuhan dan uji](traceability.md) · [Daftar spec](#daftar-keputusan-desain)

Sumber utama adalah [PRD v1.1](../prd.md) dan instruksi [prompt](../prompt.md). Tinjauan mencakup 33 bagian, manifest dan T01 sampai T28. Pada pemeriksaan awal belum ada implementasi, scope, spec, manifest workspace atau aturan agen. Direktori ini tidak memiliki metadata Git. Semua hasil disimpan secara lokal sebagai Markdown.

## Catatan koordinator

Baris di bawah merekam urutan pekerjaan perencanaan. Kolom terakhir menunjukkan langkah yang dijadwalkan pada waktu pencatatan. Untuk melanjutkan sesi, lihat [titik lanjut](#titik-lanjut).

| Tahap | Bukti atau batas | Langkah saat itu |
| --- | --- | --- |
| Persiapan | Basis internal `docs/`, target monorepo bagian 31. Belum ada scope atau spec terakhir. | Susun cakupan global dan periksa dependensi sebelum desain. |
| Scope | 58 ID unik. M0 3, M1 14, M2 11, M3 13, M4 10, P2 7. Tracer Bullet, GA, lab Proxmox x86_64, aplikasi sintetis. | Cek urutan dan 87 ID PRD. Mulai desain dari SCP-0001. |
| Kontrol scope | Seluruh 87 ID eksplisit memiliki pemilik. Graf 58 simpul tanpa siklus. Tidak ada spec, AGENTS.md, CLAUDE.md atau source sebelumnya. | Rancang percobaan sebelum fondasi dan kontrak. Tidak ada hasil uji yang dapat diklaim. |
| Batas P0 dan P1 | Bagian 15 menempatkan tabel probe di dekat otomasi P1. Readiness, ACK dan drain manual tetap P0 menurut bagian 02 dan 31. SSE Console berlaku di P0. Koneksi panjang aplikasi masuk P1. | Pakai P0 untuk backup harian dan simulasi migrasi, P1 untuk arsip kontinu dan pengulangan migrasi balik. |
| Review cakupan | Situs publik tidak memblokir preview secara teknis. M1 tetap memerlukan kedua situs. Uji rollback normal dan kegagalan pemulihan dipisah. CLI lanjutan dan salinan Docs tertutup masuk M3. | Host build tambahan setelah pilot memerlukan SCP-0042. P2 tetap di luar estimasi. |
| Desain bersama | Model relasi dikonfirmasi. Draft dan preview terpisah, nomor revisi per service, anggota ACK tetap, satu keputusan final per permintaan dan satu pemicu per jadwal UTC. | Tiga pengulangan tiap jenis restart. Tema resmi dan tabel ringkas. Profil lab dapat diganti. Referensi spec dari pemeriksaan tunggal sumber resmi. |
| M0 · Runtime | SCP-0001 · 1 spec Proposed. Terakhir [docs/specs/mandor-runtime-kiri/0001-pemulihan-linux.md](../specs/mandor-runtime-kiri/0001-pemulihan-linux.md). | Rancangan untuk sembilan siklus restart. Periksa TLS dan SDK berikutnya. |
| M0 · Proxy dan web | SCP-0002 sampai SCP-0003 · 2 spec Proposed. Terakhir [docs/specs/_root/0001-kompatibilitas-web.md](../specs/_root/0001-kompatibilitas-web.md). | Semua percobaan masih berupa rancangan. Susun fondasi bersyarat dari SCP-0004. |
| M1 · Fondasi dan kontrak | SCP-0004 sampai SCP-0009 · 6 spec Proposed. Terakhir [docs/specs/brand/0001-bahasa-tampilan/index.md](../specs/brand/0001-bahasa-tampilan/index.md). | SQLx bertipe, tonic dengan mTLS dan OpenSSL sebagai kandidat pertama disepakati. Pencarian skill tambahan dan MCP ditunda. Lanjutkan ke instalasi dan identitas. |
| M1 · Demo privat | SCP-0010 sampai SCP-0017 · 8 spec Proposed. Terakhir [docs/specs/docs/0001-panduan-berversi.md](../specs/docs/0001-panduan-berversi.md). | Lanjutkan dengan preview, dua slot dan HTTPS. Situs publik menjadi syarat keluar M1. |
| Pemeriksaan silang pertama | Model lain meninjau SCP-0001 sampai SCP-0009. Lima koreksi disetujui dan diterapkan pada 0001, 0002, 0006, 0007 dan 0008. | Gunakan bukti cgroup, penanda aktivasi TLS, profil YAML, pemulihan SQLite dan cursor terikat epoch. |
| M2 · Dua replica HTTPS | SCP-0018 sampai SCP-0028 · 11 spec Proposed. Terakhir [docs/specs/mandor-console/0003-linimasa-https.md](../specs/mandor-console/0003-linimasa-https.md). | Verifikasi kontrak lintas M1 dan M2. Lanjutkan ke pemulihan M3. |
| Pemeriksaan silang kedua | SCP-0010 sampai SCP-0028 diperiksa model lain. Lima koreksi disetujui dan diterapkan untuk pemulihan join, sumber draft, kuota lintas Worker, aktivasi TLS dan replay identik. | Pertahankan definisi saat meninjau M3 dan M4. |
| M3 · Pilot | SCP-0029 sampai SCP-0041 · 13 spec Proposed. Terakhir [docs/specs/_root/0007-pilot-internal/index.md](../specs/_root/0007-pilot-internal/index.md). | 24 kasus wajib, empat KPI dan simulasi migrasi. Lanjut ke produksi P1. |
| M4 · Produksi | SCP-0042 sampai SCP-0051 · 10 spec Proposed. Terakhir [docs/specs/_root/0010-rilis-produksi/index.md](../specs/_root/0010-rilis-produksi/index.md). | 51 rancangan tersedia. Tuntaskan pemeriksaan silang dan konfirmasi. Belum ada rilis. |
| Pemeriksaan silang M3 | Lima koreksi disetujui dan diterapkan. SCP-0029 melindungi kedua slot saat ACK hilang. SCP-0032 menyelaraskan cordon dengan reservasi. SCP-0035 memakai penghitung epoch di luar backup. SCP-0040 membuktikan konsumen tunggal dan memisahkan seri 5xx. SCP-0041 mengulang seluruh penerimaan jika kandidat berubah. | Perbarui kontrak, aturan penempatan, Console, prosedur pemulihan dan register uji. |
| Pemeriksaan silang M4 | Empat koreksi disetujui dan diterapkan. SCP-0042, SCP-0043 dan SCP-0048 mengikat promosi ke HEAD serta memeriksa pemilik token. SCP-0045 merekonsiliasi order dan memisahkan CA. SCP-0046 menahan slot setelah jendela tutup. | Periksa juga bukti transaksi tiap menit dari backup mingguan dan WAL di SCP-0047 dan SCP-0051. |
| Konfirmasi desain | 51 spec dikonfirmasi setelah pemeriksaan silang. Seluruh 19 koreksi dalam tiga putaran tercatat. [Sembilan temuan terakhir](traceability.md#sembilan-perbaikan-yang-disetujui) terhubung ke AC dan tugas. | Tautkan desain ke setiap scope dengan tiga hasil antara per fitur. |
| Penautan scope | 51 scope aktif berstatus `in-progress`. Hanya langkah desain yang tercentang. Semua spec tetap `Proposed`. Tujuh scope P2 tetap `planned`. | Baca ulang seluruh Build plan dari disk. |
| Rencana pengembangan | 270 tugas dari 51 Build plan, 153 kriteria penerimaan. M0 sampai M2 memerlukan 201 hari orang. M3 menambah 118 dan M4 menambah 98. | Hitung kapasitas dari masing-masing tugas dan urutan teknis. |
| Jadwal | Tambahan 12 hari orang sudah termasuk dalam total 417. Minggu 1 sampai 104 masing-masing 4 hari orang dan minggu 105 satu hari orang. Pengulangan seluruh penerimaan bila kandidat berubah dihitung terpisah. | Cocokkan setiap alokasi dengan bobot tugas di spec terkait. |
| Keterlacakan | 87 ID PRD, 20 kontrol tambahan dan 28 skenario terpetakan. Seluruh scope aktif mempunyai spec dan rancangan pengujian. | Periksa konsistensi M3 untuk 24 kasus dan M4 untuk 28 kasus serta NFR. |
| Pemeriksaan akhir | ID unik, 82 relasi dependensi tanpa siklus dan 1.672 tautan relatif valid. Pemeriksaan dua arah mencocokkan 51 pasangan scope dan spec, 153 AC, register T01 sampai T28 serta seluruh alokasi 417 hari orang. 21 dokumen scope, 51 spec, 9 berkas alasan dan 4 dokumen rencana. | Perencanaan selesai. Tunggu instruksi baru untuk implementasi. |

## Titik lanjut

Scope terakhir yang selesai dirancang adalah [SCP-0051](../scope/_root/operasi.md#scp-0051) dengan [spec keputusan rilis produksi](../specs/_root/0010-rilis-produksi/index.md). Belum ada scope yang selesai diimplementasikan. Tidak ada pengujian host, eksperimen, instalasi, deployment, commit atau push dalam sesi perencanaan.

Urutan implementasi pertama adalah [SCP-0001](../specs/mandor-runtime-kiri/0001-pemulihan-linux.md). Tidak ada pendahulu teknis. Hasilnya menentukan kelayakan Kiri pada Worker Linux. Sesudah ada instruksi baru, cocokkan kembali berkas dan nomor dengan keadaan workspace, kemudian mulai dari B01 dengan profil lab Proxmox x86_64. Perintah sesi berikutnya adalah `/develop SCP-0001 Membuktikan pemulihan container pada Worker Linux`.

### Syarat eksekusi yang masih memerlukan bukti

| Kapan | Pemilik dan bukti | Jika belum tersedia |
| --- | --- | --- |
| M0 | Infrastruktur menyediakan VM Linux terisolasi. Runtime, Jaringan dan Frontend menguji Kiri, Pingora dengan kandidat awal OpenSSL dan kompatibilitas Angular beserta generator SDK. | Pertahankan pilihan versi sebagai kandidat sampai matriks lulus. Perbarui jadwal bila salah satu percobaan gagal. |
| Sebelum kredensial nyata | Keamanan serta Infrastruktur mengesahkan IdP, MFA, pengelolaan kunci, penghitung epoch, jaringan, DNS dan retensi sesuai bagian 32. | Gunakan profil lab yang dapat diganti dan data sintetis. |
| Sebelum pilot ERP | Pemilik ERP memvalidasi skema, idempotensi, probe, waktu drain, sampel trafik dan izin alih. Usulan awal 100 permintaan nyata per jendela lima menit untuk keputusan berbasis rasio. | Hanya latihan approval-api. Trafik sintetis tidak memenuhi kebutuhan sampel nyata. |
| M4 | Operasi menyiapkan dua Gateway, LB, host Build, profil CA terpisah, arsip dan lingkungan NFR. Pemilik perubahan menyediakan pemeriksa berbeda. | Tahan keputusan produksi tanpa bukti lengkap pada satu kandidat. |

Belum ada tanggal mulai. Jadwal memakai satu developer dibantu Codex dan empat hari efektif per minggu. Pencarian Agent Skills tambahan serta koneksi MCP tetap ditunda ke sesi implementasi. Tidak ada penambahan kemampuan atau koneksi selama penyusunan dokumen.

## Ringkasan per workspace

| Workspace | Spec aktif | Scope terkait |
| --- | --- | --- |
| [mandor-runtime-kiri](../scope/mandor-runtime-kiri/scope.md) | 1 | SCP-0001 |
| [mandor-gateway](../scope/mandor-gateway/scope.md) | 4 | SCP-0002, SCP-0023, SCP-0024, SCP-0044 |
| [_root](../scope/_root/index.md) | 10 | SCP-0003, SCP-0004, SCP-0005, SCP-0035, SCP-0039, SCP-0040, SCP-0041, SCP-0047, SCP-0050, SCP-0051 |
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

Total 51 spec di 17 area. Sembilan direktori memakai `index.md` dan `rationale.md`. Berkas alasan tidak dihitung sebagai desain tambahan. P2 menyimpan tujuh usulan di [backlog](../scope/_root/backlog.md).

## Daftar keputusan desain

Setiap tautan membuka spec utama. Untuk keputusan besar, bagian Rationale menuju dokumen alasan di direktori yang sama. Kolom dampak mencatat biaya dan batas desain. Konfirmasi desain telah diberikan untuk seluruh baris. Status `Proposed` dipertahankan sampai tahap implementasi yang sesuai.

| Fase dan scope | Spec | Keputusan | Dampak |
| --- | --- | --- | --- |
| M0 · SCP-0001 | [docs/specs/mandor-runtime-kiri/0001-pemulihan-linux.md](../specs/mandor-runtime-kiri/0001-pemulihan-linux.md) | Matriks per versi dan kemampuan | Sembilan siklus restart memakai VM khusus |
| M0 · SCP-0002 | [docs/specs/mandor-gateway/0001-rotasi-dua-domain.md](../specs/mandor-gateway/0001-rotasi-dua-domain.md) | Rotasi di memori per nama domain | Aktivasi dan penyimpanan harus tetap selaras saat proses mati |
| M0 · SCP-0003 | [docs/specs/_root/0001-kompatibilitas-web.md](../specs/_root/0001-kompatibilitas-web.md) | Matriks artefak terbit dan build beku | Pembaruan tertahan jika satu konsumen gagal |
| M1 · SCP-0004 | [docs/specs/_root/0002-fondasi-monorepo/index.md](../specs/_root/0002-fondasi-monorepo/index.md) | Satu workspace per bahasa dan proses terpisah | Perubahan fondasi memicu pemeriksaan lintas target |
| M1 · SCP-0005 | [docs/specs/_root/0003-standar-perubahan.md](../specs/_root/0003-standar-perubahan.md) | Satu pemeriksaan lokal dan CI yang setara | Pemeriksaan bersama menambah waktu setiap perubahan |
| M1 · SCP-0006 | [docs/specs/mandor-core/0001-identitas-manifest.md](../specs/mandor-core/0001-identitas-manifest.md) | Model domain bertipe dengan satu skema manifest | Perubahan skema memerlukan regenerasi konsumen |
| M1 · SCP-0007 | [docs/specs/mandor-store/0001-model-dan-integritas/index.md](../specs/mandor-store/0001-model-dan-integritas/index.md) | Migrasi aditif dengan batas integritas di dua penyimpanan | Dua mesin memerlukan dua rangkaian migrasi |
| M1 · SCP-0008 | [docs/specs/mandor-contracts/0001-kontrak-kendali/index.md](../specs/mandor-contracts/0001-kontrak-kendali/index.md) | Kontrak berversi dan binding hasil generator | Perubahan kecil memerlukan regenerasi dan pemeriksaan |
| M1 · SCP-0009 | [docs/specs/brand/0001-bahasa-tampilan/index.md](../specs/brand/0001-bahasa-tampilan/index.md) | Tema resmi dengan tabel status ringkas | Perubahan token perlu diuji pada tiga target |
| M1 · SCP-0010 | [docs/specs/mandor/0001-instalasi-lokal.md](../specs/mandor/0001-instalasi-lokal.md) | Bootstrap lokal idempoten dan unit per peran | Operator memelihara akun serta direktori per proses |
| M1 · SCP-0011 | [docs/specs/mandor-manager/0001-akses-dan-audit/index.md](../specs/mandor-manager/0001-akses-dan-audit/index.md) | OIDC terpusat dengan pemeriksaan izin setiap aksi | Setiap akses membutuhkan status sesi terkini |
| M1 · SCP-0012 | [docs/specs/mandor-cli/0001-konteks-dan-node.md](../specs/mandor-cli/0001-konteks-dan-node.md) | Pertukaran CLI sekali pakai melalui HTTPS | Manager memelihara permintaan login singkat |
| M1 · SCP-0013 | [docs/specs/mandor-manager/0002-registrasi-node.md](../specs/mandor-manager/0002-registrasi-node.md) | Token sekali pakai dan sertifikat per identitas | Rotasi memerlukan waktu host yang akurat |
| M1 · SCP-0014 | [docs/specs/mandor-agent/0001-replica-pertama.md](../specs/mandor-agent/0001-replica-pertama.md) | Satu assignment lab nyata berlabel | Operator perlu menentukan host dan slot secara eksplisit |
| M1 · SCP-0015 | [docs/specs/mandor-console/0001-status-pertama.md](../specs/mandor-console/0001-status-pertama.md) | Ringkasan status berbasis observasi terakhir | UI perlu memperlihatkan data yang sudah usang |
| M1 · SCP-0016 | [docs/specs/website/0001-beranda-statis.md](../specs/website/0001-beranda-statis.md) | Beranda prerender dengan tautan versi stabil | Pergantian rilis memerlukan render ulang |
| M1 · SCP-0017 | [docs/specs/docs/0001-panduan-berversi.md](../specs/docs/0001-panduan-berversi.md) | Panduan Markdown berversi yang dirender statis | Indeks perlu dibangun ulang per versi |
| M2 · SCP-0018 | [docs/specs/mandor-manager/0003-draft-dan-preview.md](../specs/mandor-manager/0003-draft-dan-preview.md) | Preview tetap per versi draft | Draft dan preview perlu dibersihkan terpisah |
| M2 · SCP-0019 | [docs/specs/mandor-manager/0004-versi-secret.md](../specs/mandor-manager/0004-versi-secret.md) | Versi terenkripsi terikat assignment | Kehilangan penyimpan kunci menahan start baru |
| M2 · SCP-0020 | [docs/specs/mandor-jobs/0001-antrean-dan-replay.md](../specs/mandor-jobs/0001-antrean-dan-replay.md) | Outbox transaksional dan sewa dengan token percobaan | Penyapu dan pengukuran antrean tetap dibutuhkan |
| M2 · SCP-0021 | [docs/specs/mandor-scheduler/0001-kapasitas-dan-port.md](../specs/mandor-scheduler/0001-kapasitas-dan-port.md) | Simulasi deterministik dan reservasi terkunci | Slot populer menambah konflik transaksi |
| M2 · SCP-0022 | [docs/specs/mandor-agent/0002-endpoint-privat.md](../specs/mandor-agent/0002-endpoint-privat.md) | Verifikasi dua jalur sebelum menerima trafik | Probe kedua memperpanjang pemanasan |
| M2 · SCP-0023 | [docs/specs/mandor-gateway/0002-snapshot-dan-rute.md](../specs/mandor-gateway/0002-snapshot-dan-rute.md) | Snapshot penuh dengan aktivasi atomik | Penerbit mengirim seluruh tabel saat perubahan |
| M2 · SCP-0024 | [docs/specs/mandor-gateway/0003-domain-dan-tls.md](../specs/mandor-gateway/0003-domain-dan-tls.md) | Kunci terpisah dari snapshot rute | Aktivasi harus menunggu dua jenis data |
| M2 · SCP-0025 | [docs/specs/mandor-manager/0005-rilis-dua-slot/index.md](../specs/mandor-manager/0005-rilis-dua-slot/index.md) | Satu slot per putaran dengan bukti ACK aktif | Satu Gateway lambat dapat menahan seluruh rilis |
| M2 · SCP-0026 | [docs/specs/mandor-cli/0002-deploy-terminal.md](../specs/mandor-cli/0002-deploy-terminal.md) | CLI memakai API dan melanjutkan inspeksi berdasarkan ID | Pemanggil menyimpan kunci dan ID operasi |
| M2 · SCP-0027 | [docs/specs/mandor-console/0002-proyek-dan-layanan.md](../specs/mandor-console/0002-proyek-dan-layanan.md) | Wizard bertahap dengan draft berversi | Formulir harus menjaga versi saat berpindah layar |
| M2 · SCP-0028 | [docs/specs/mandor-console/0003-linimasa-https.md](../specs/mandor-console/0003-linimasa-https.md) | Linimasa tunggal berbasis ID Manager | Klien perlu menyelaraskan snapshot dan stream |
| M3 · SCP-0029 | [docs/specs/mandor-manager/0006-pemulihan-rilis.md](../specs/mandor-manager/0006-pemulihan-rilis.md) | Kompensasi sebagai deployment baru | Kedua slot dipertahankan selama status ACK belum pasti |
| M3 · SCP-0030 | [docs/specs/mandor-manager/0007-siklus-layanan.md](../specs/mandor-manager/0007-siklus-layanan.md) | Promosi digest dengan konfigurasi tujuan | Target harus lengkap sebelum promosi |
| M3 · SCP-0031 | [docs/specs/mandor-agent/0003-pulih-setelah-partisi.md](../specs/mandor-agent/0003-pulih-setelah-partisi.md) | Pemulihan berbasis kepemilikan dan bukti isolasi | Tanpa bukti aman, pengganti bisa menunggu operator |
| M3 · SCP-0032 | [docs/specs/mandor-manager/0008-drain-worker.md](../specs/mandor-manager/0008-drain-worker.md) | Drain bertahap dengan simulasi kapasitas | Izin perawatan menunggu seluruh reservasi aman |
| M3 · SCP-0033 | [docs/specs/mandor-manager/0009-telemetri-pilot.md](../specs/mandor-manager/0009-telemetri-pilot.md) | Log lokal terbatas dengan agregat terpusat | Baris lama dapat hilang dan memerlukan tanda Gap |
| M3 · SCP-0034 | [docs/specs/mandor-console/0004-operasi-dan-trafik.md](../specs/mandor-console/0004-operasi-dan-trafik.md) | Panel diagnosis terhubung ke tindakan berizin | Banyak state perlu dihapus saat berpindah proyek |
| M3 · SCP-0035 | [docs/specs/_root/0004-backup-dan-upgrade/index.md](../specs/_root/0004-backup-dan-upgrade/index.md) | Restore terisolasi sebelum membuka penulis | Penghitung epoch eksternal dan isolasi penulis diperlukan |
| M3 · SCP-0036 | [docs/specs/mandor-console/0005-administrasi-instalasi.md](../specs/mandor-console/0005-administrasi-instalasi.md) | Pengaturan terpisah menurut lingkup | Filter dan kolom perlu diuji lintas peran |
| M3 · SCP-0037 | [docs/specs/docs/0002-panduan-operasi.md](../specs/docs/0002-panduan-operasi.md) | Indeks lokal per bahasa dan versi | Setiap versi memiliki artefak indeks sendiri |
| M3 · SCP-0038 | [docs/specs/website/0002-fitur-dan-unduhan.md](../specs/website/0002-fitur-dan-unduhan.md) | Manifest publik terverifikasi sebelum menampilkan unduhan | Penerbitan tergantung integritas manifest |
| M3 · SCP-0039 | [docs/specs/_root/0005-artefak-terpisah.md](../specs/_root/0005-artefak-terpisah.md) | Graf dampak dengan publikasi terpisah | Peta dependensi harus mengikuti perubahan struktur |
| M3 · SCP-0040 | [docs/specs/_root/0006-migrasi-percontohan.md](../specs/_root/0006-migrasi-percontohan.md) | Migrasi paralel satu API dengan jalur balik | Satu konsumen aktif dan seri 5xx terpisah di kedua arah |
| M3 · SCP-0041 | [docs/specs/_root/0007-pilot-internal/index.md](../specs/_root/0007-pilot-internal/index.md) | Penerimaan P0 terukur sebelum pilot terbatas | Perubahan kandidat mengulang 24 kasus dan empat KPI |
| M4 · SCP-0042 | [docs/specs/mandor-build/0001-build-terisolasi.md](../specs/mandor-build/0001-build-terisolasi.md) | Build terisolasi dengan satu digest hasil registry | HEAD yang tidak dapat diverifikasi menahan promosi |
| M4 · SCP-0043 | [docs/specs/mandor-manager/0010-persetujuan-produksi.md](../specs/mandor-manager/0010-persetujuan-produksi.md) | Permintaan persetujuan terpisah dengan satu keputusan final | Pemilik token adalah pengusul. Sumber dan preview diperiksa ulang |
| M4 · SCP-0044 | [docs/specs/mandor-gateway/0004-dua-gateway.md](../specs/mandor-gateway/0004-dua-gateway.md) | Keanggotaan wajib dibekukan per snapshot | Satu anggota terlambat dapat menahan drain |
| M4 · SCP-0045 | [docs/specs/mandor-manager/0011-pembaruan-sertifikat.md](../specs/mandor-manager/0011-pembaruan-sertifikat.md) | Order ACME tunggal per domain | Jika respons hilang, penggantian order menunggu rekonsiliasi |
| M4 · SCP-0046 | [docs/specs/mandor-manager/0012-operasi-terjadwal.md](../specs/mandor-manager/0012-operasi-terjadwal.md) | Pemicu UTC tersimpan dan pengiriman keluar terdeduplikasi | Akhir jendela menahan slot berikutnya sampai izin baru |
| M4 · SCP-0047 | [docs/specs/_root/0008-pemulihan-titik-waktu.md](../specs/_root/0008-pemulihan-titik-waktu.md) | Pencadangan dasar mingguan dan arsip WAL kontinu | Arsip harus dipantau dan diuji setiap bulan |
| M4 · SCP-0048 | [docs/specs/mandor-console/0006-integrasi-produksi.md](../specs/mandor-console/0006-integrasi-produksi.md) | Riwayat promosi menyatukan build dan keputusan | Beberapa sumber perlu diselaraskan setelah reconnect |
| M4 · SCP-0049 | [docs/specs/docs/0003-panduan-produksi.md](../specs/docs/0003-panduan-produksi.md) | Panduan produksi berpasangan dengan kegagalan nyata | Perubahan perilaku perlu memperbarui beberapa panduan |
| M4 · SCP-0050 | [docs/specs/_root/0009-kapasitas-dan-soak.md](../specs/_root/0009-kapasitas-dan-soak.md) | Tiga putaran identik dan observasi kontinu | Profil penuh perlu lab khusus dan waktu kalender |
| M4 · SCP-0051 | [docs/specs/_root/0010-rilis-produksi/index.md](../specs/_root/0010-rilis-produksi/index.md) | Gerbang rilis berbasis kandidat tetap | Perbaikan kandidat memerlukan pengulangan validasi |

