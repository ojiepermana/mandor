# Prompt Codex untuk perencanaan Mandor

Bertindak sebagai lead engineer Mandor. Gunakan skill `$scope` lalu `$architect` untuk mengubah `prd.md` menjadi rangkaian pekerjaan yang dapat diimplementasikan secara bertahap. Setelah specs tersedia, susun rencana development dan timeline berdasarkan pekerjaan nyata di dalam specs.

Jalankan ketiga tahap secara berurutan. Tulis hasilnya sebagai file Markdown di repositori aktif. Gunakan bahasa Indonesia, pertahankan heading dan nilai status yang disyaratkan setiap skill. Lanjutkan ke tahap berikutnya setelah syarat tahap sebelumnya terpenuhi. Sesi ini hanya untuk perencanaan dan pemeriksaan dokumen. Jangan mulai `$develop`, membuat scaffold aplikasi, mengubah source code, memasang dependensi, menjalankan deployment, melakukan commit atau push.

## Persiapan

1. Cari `prd.md` di lampiran dan repositori. Baca seluruh PRD v1.2, termasuk tabel, manifest, bagian 29 sampai 32 dan T01 sampai T30. Jika tidak ditemukan, minta lokasi atau lampiran. Jangan mengganti isi PRD dengan ringkasan dari ingatan.
2. Baca aturan repositori, `AGENTS.md` yang berlaku, struktur workspace, serta scope, specs dan rencana yang sudah ada. Identifikasi fitur yang sudah dibangun, parsial dan belum ada berdasarkan bukti. Jika repositori masih kosong, gunakan rancangan monorepo di bagian 31 sebagai struktur tujuan.
3. Gunakan basis dokumen internal sesuai skill dan konvensi repositori. Dalam prompt ini `<base>` berarti `docs` secara default atau `.workflow` bila aturan skill mengharuskannya. Pisahkan dokumen internal dari situs pengguna `apps/docs` dan konten publik `content/docs`.
4. Pertahankan keputusan PRD. Rust dan Axum untuk backend, Kiri Runtime pada Worker, Pingora untuk Gateway, PostgreSQL dan SQLite, gRPC dengan mTLS, serta Angular dengan `@ojiepermana/angular@latest` untuk Website, Docs dan Console. Tanpa Docker Swarm maupun Kubernetes. Tentukan nomor versi paket terbit hanya jika dapat diverifikasi. Jika belum, masukkan validasi kompatibilitas ke M0.
5. Jangan tanyakan ulang hal yang sudah dijawab PRD. Untuk keputusan penting yang tersisa, kelompokkan maksimal empat pertanyaan per putaran. Beri rekomendasi, alasan dan dampaknya. Ikuti konfirmasi serta pilihan pemeriksaan silang yang diminta skill. Kerjakan bagian independen selama menunggu keputusan. Jangan menganggap diam sebagai persetujuan.

## Tahap 1. Buat scope bernomor dengan $scope

Gunakan skill `$scope` yang terpasang beserta mode dan template yang sesuai. Cakup seluruh monorepo, termasuk fondasi bersama, tujuh komponen Mandor, Website, Docs, kontrak, operasional, migrasi, pengujian dan rilis. Gunakan mode perencanaan baru bila belum ada scope. Bila ada, rekonsiliasi dan perbarui di tempat.

### Pemecahan dan penomoran

- Pecah pekerjaan berdasarkan hasil yang bisa didemonstrasikan dan diuji. Hindari menyalin 33 judul PRD sebagai 33 scope. Pisahkan fondasi, validasi risiko dan fitur yang bisa diselesaikan secara independen.
- Beri setiap scope nomor urut kerja global dan nama yang menyebut hasilnya. Gunakan angka pada kolom `#` dan heading `### N. Nama scope` sesuai template. Untuk scope baru mulai dari 1 jika belum ada nomor. Nomor tidak boleh bentrok antarworkspace.
- Bentuk ID stabil dari nomor saat pertama dicatat, misalnya `SCP-0001`. Catat ID ini di bagian fitur atau baris pointer. Setelah ID ditautkan ke spec, pertahankan ID meskipun urutan pelaksanaan berubah. Bedakan ID stabil dan urutan eksekusi di rencana akhir. Pertahankan referensi lama jika sudah ada pekerjaan terdahulu.
- Gunakan nama file scope semantik sesuai skill. Nomor urut ada pada fitur. Simpan indeks monorepo di `<base>/scope/index.md`, cakupan bersama di `<base>/scope/_root/`, dan cakupan spesifik di `<base>/scope/<workspace>/`. Gunakan nama workspace yang benar dari repositori atau PRD.
- Untuk setiap fitur, sertakan maksud, hasil terukur pada `Done when:`, fase, prioritas, dependensi ID, referensi bagian atau ID requirement PRD, area kode, status, kebutuhan spec dan langkah berikutnya sesuai template. Hindari memasukkan keputusan library atau daftar tugas teknis atomik ke scope.
- Contoh bentuk nama awal adalah `1. Memvalidasi pemulihan container pada Worker Linux`, `2. Memvalidasi pergantian sertifikat dua domain saat trafik aktif` dan `3. Memvalidasi kompatibilitas komponen web dan generator SDK`. Sesuaikan urutan akhirnya dengan dependensi. Pekerjaan independen boleh berjalan paralel.

### Milestone yang wajib dipetakan

| Fase | Hasil minimum |
| --- | --- |
| M0 | SCP-0059 mengukur baseline eksploratif. Gunakan lab lokal terisolasi dengan `approval-api` HTTP stateless sintetis, PostgreSQL berisi data dummy dan generator trafik sintetis. Jangan mengakses produksi. B01 dapat dimulai tanpa data ERP atau kehadiran operator. Sesi QA AI terpisah dari pembuat meninjau kesetaraan dan membekukan paket B02 khusus eksplorasi M0 dan M0b. Setelah B03, QA AI menilai hasil privat sesuai rubrik beku. Sebelum setiap T29 di M3 dan M4, QA manusia independen wajib mengesahkan protokol dan pasangan baru. Pengesahan AI eksploratif tidak berlaku untuk penerimaan atau klaim 10×. B03 memerlukan minimal satu operator manusia independen yang menjalankan proses saat ini sebelum melihat prototipe. Uji Kiri termasuk reboot tanpa tmpfs, rotasi Pingora, kompatibilitas Angular dan SDK. |
| M0b | Setelah baseline dan tiga matriks, SCP-0060 menguji insiden dua revisi, satu Manager minimal, satu Gateway dan dua Worker lab. Batasi satu putaran pada 4 HO. Tahan fondasi bila diagnosis atau tindakan aman belum terbukti. |
| M1 | Fondasi monorepo dan identitas, dua Worker terdaftar, satu aplikasi contoh berjalan, doctor baca saja dan perbedaan Running dan Ready terlihat. Website dan Docs sebatas kerangka. |
| M2 | Deploy melalui CLI dan Console menghasilkan respons HTTPS dari dua replica sehat. Uji atribusi trafik per revisi, diagnosis, uji baca bisnis, konflik snapshot dan status rollback sejak preview. |
| M3 | Pada M3, SCP-0041 B06 memerlukan keputusan pemilik ERP atas API HTTP stateless berisiko rendah, histogram permintaan nyata per lima menit saat sibuk dan sepi, baseline 5xx yang sebanding dan kecukupan sampel. Tahan B07 bila bukti atau izin belum lengkap. Trafik sintetis dan probe tidak dihitung sebagai sampel nyata. Pilot internal dengan drain, rollback, pemulihan, backup, observabilitas, Website dan Docs. Syarat lulus mencakup 10 KPI dan 26 kasus T01 sampai T16 serta T21 sampai T30. |
| M4 | Rilis produksi P1 dengan build, approval, ACME, dua Gateway, pemulihan data dan pengujian T01 sampai T30 beserta 10 KPI dan NFR. |

P0 mencakup M0, M0b, M1, M2 dan M3. P1 melengkapi M4. Pisahkan P2 sebagai backlog tertunda dan jangan menghitungnya dalam target v1. Pastikan setiap requirement aktif punya pemilik dan setiap dependensi mengarah pada pekerjaan yang valid. Tandai konflik atau siklus sebelum lanjut.

## Tahap 2. Susun specs dengan $architect

Gunakan skill `$architect` untuk setiap keputusan dan fitur aktif yang membutuhkan desain. Kerjakan menurut dependensi. Mulai dari validasi M0, keputusan lintas workspace dan kontrak bersama, lalu fitur di setiap workspace. Setiap scope pembangunan P0 atau P1 harus memiliki referensi spec yang bisa ditindaklanjuti. Beberapa scope boleh menunjuk ke satu spec bersama jika bagian, acceptance criteria dan tugas tiap scope jelas. Hindari duplikasi spec.

1. Ikuti mode skill yang relevan, termasuk `ARCHITECTURE`, `CROSS-CUTTING`, `FEATURE` atau `ENHANCEMENT`. Lakukan pemeriksaan spec yang sudah ada sebelum membuat yang baru. Pertahankan keputusan yang masih berlaku.
2. Simpan di `<base>/specs/_root/` atau `<base>/specs/<workspace>/`. Gunakan nomor bebas berikutnya per direktori, misalnya `0001-nama-spec.md` atau `0001-nama-spec/index.md` dan `rationale.md` untuk keputusan besar. Gunakan path lengkap relatif repo sebagai identitas spec lintas workspace. Jangan menyamakan nomor spec dengan nomor scope.
3. Gunakan template resmi skill. Sertakan ID scope terkait, sumber PRD, batas cakupan, acceptance criteria bernomor, keputusan desain, dependensi, kontrak antarkomponen, kondisi gagal, strategi pemulihan, dampak keamanan, observabilitas dan cara verifikasi sesuai relevansi. Untuk UI sertakan alur, izin, state kosong, loading, error, aksesibilitas dan komponen publik library.
4. Isi `## Build plan` dengan tugas atomik berurutan yang mempunyai ID lokal, hasil yang dapat diperiksa, prasyarat dan bukti selesai. Pisahkan kontrak, migrasi, backend, UI, CLI, integrasi, testing dan dokumentasi jika relevan. Tulis rujukan tugas dengan pasangan path spec dan ID tugas.
5. Untuk M0 dan M0b, buat spec percobaan yang menyebut lingkungan, skenario, ambang lulus, bukti yang dibutuhkan dan keputusan jika gagal. Jangan mengklaim eksperimen sudah dilakukan. Tandai keputusan hilir yang bergantung pada hasilnya sebagai bersyarat. Tetap susun bagian yang sudah diketahui.
6. Ikuti proses konfirmasi dan pemeriksaan silang skill. Setelah dikonfirmasi, perbarui fitur terkait di scope dengan tautan spec dan 2 sampai 5 milestone ringkas hasil rangkuman Build plan. Pertahankan status `Proposed` untuk spec fitur baru sampai tahapan implementasi yang sesuai. Jangan menandai scope `done` karena dokumennya selesai.
7. Periksa konsistensi lintas spec. Contohnya, ID deployment, generation, aturan retry, ACK Gateway, reservasi port, versi secret serta rollback harus mempunyai definisi dan sumber data yang sama di seluruh komponen.

8. Jaga definisi DX-01, DX-02, OBS-04, REL-04, REL-05 dan GW-04 sesuai PRD. Uji kasus negatif secara spesifik per AC. Pisahkan simulasi, bukti kandidat dan hasil pilot. T29 mengukur diagnosis berpasangan, T30 mengukur instalasi dari VM bersih. Jangan mengklaim percepatan tanpa pembanding atau menggabungkan bukti dari kandidat berbeda.

## Tahap 3. Rencana development dan timeline dari specs

Setelah menyusun specs, baca ulang seluruh `## Build plan` yang aktif dari file. Susun jadwal dari tugas, dependensi dan kapasitas. Jangan membagi jumlah minggu rata per scope. Buat empat dokumen berikut di `<base>/plan/`.

### 1. development-plan.md

Buat tabel urut global dengan kolom berikut.

| Urutan | ID scope | Nama scope | Fase | Workspace | Spec dan ID tugas | Bergantung pada | Bisa paralel dengan | Peran | Estimasi hari orang | Syarat selesai |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Tentukan urutan minimum untuk demo pertama, pilot dan produksi. Jelaskan dependensi keras, dependensi yang bisa memakai mock setelah kontrak disepakati, jalur kritis, tugas yang memakai resource sama dan blocker. Hitung pekerjaan bersama satu kali saja. Tandai pekerjaan yang belum punya spec sebagai gap, tanpa memberikan angka seolah sudah pasti.

### 2. timeline.md

- Gunakan kapasitas nyata dan tanggal mulai jika tersedia. Jika belum ada, pakai asumsi sementara satu developer dibantu Codex, lima hari kerja per minggu, dan empat hari efektif untuk pekerjaan terencana. Satu hari sisanya untuk koordinasi dan gangguan. Jangan hitung Codex sebagai developer kedua.
- Gunakan Minggu 1, Minggu 2 dan seterusnya jika tanggal belum diketahui. Bedakan hari orang, durasi kalender dan kapasitas. Beri rentang optimistis, realistis dan konservatif berdasarkan kompleksitas serta ketidakpastian. Jangan menghitung cadangan dua kali.
- Sertakan tabel mingguan berisi tugas, scope, output yang bisa didemokan, penggunaan kapasitas, dependensi dan kriteria keluar. Masukkan testing, perbaikan, dokumentasi, migrasi, observasi dan soak test 24 jam. Jangan menjadwalkan dua pekerjaan penuh untuk orang yang sama pada jam yang sama.
- Ringkas estimasi total per milestone M0 sampai M4, minggu tersedianya demo pertama, pilot dan produksi. Sertakan diagram dependensi Mermaid serta Gantt bila tanggal awal tersedia. Jelaskan dampak bila uji Kiri, Pingora atau kompatibilitas Angular gagal dan kapan estimasi harus diperbarui.

### 3. traceability.md

Petakan `Bagian atau ID PRD → ID scope → path spec → AC → tugas → skenario uji → milestone`. Cakup requirement fungsional, NFR dan seluruh T01 sampai T30. Beri pemetaan tersendiri untuk P2 yang ditunda. Tampilkan jumlah requirement terpetakan, yang belum punya spec, yang belum punya uji dan daftar konflik. Jangan menyatakan seluruhnya tercakup tanpa pemeriksaan.

### 4. progress.md

Catat fase perencanaan, scope terakhir yang selesai dirancang, spec terakhir, keputusan tertunda, blocker, dan tindakan berikutnya. Buat file ini sejak tahap persiapan sebagai catatan koordinator di luar scope dan specs. Perbarui checkpoint setelah setiap kelompok specs dan setiap milestone perencanaan. Saat sesi dilanjutkan, cocokkan isi file dengan keadaan repo dan lanjut dari pekerjaan pertama yang belum lengkap. Jangan mengulang discovery, menimpa perubahan tim, atau membuat nomor baru untuk pekerjaan yang sama.

## Pemeriksaan akhir dan laporan

- Periksa semua tautan relatif, keunikan ID, dependensi tanpa siklus, kesesuaian scope dengan spec, cakupan T01 sampai T30, konsistensi milestone dan total kapasitas. Perbaiki kesalahan dokumentasi yang ditemukan.
- Jika keputusan penting masih menunggu, tandai bagian terkait sebagai sementara dan pisahkan estimasi bersyarat dari jadwal yang sudah punya dasar. Jangan menyatakan rencana final bila bagian wajib masih kosong.
- Laporkan lokasi indeks, jumlah scope per fase, jumlah spec per workspace, jalur kritis, estimasi durasi, tiga risiko utama dan satu scope pertama yang siap dikerjakan beserta alasan serta perintah skill berikutnya. Jika belum ada yang siap, sebutkan keputusan pertama yang membukanya.
- Berhenti setelah dokumen dan laporan selesai. Implementasi dimulai pada sesi berikutnya atas instruksi saya.
