# Mandor

**Product Requirements Document v1.2**

Platform deployment mandiri untuk menemukan revisi yang melayani pengguna, menjelaskan kegagalan dan memulihkan aplikasi HTTP di server Linux privat.

| Atribut | Keputusan |
| --- | --- |
| Status | Arah produk disetujui. Spesifikasi masih Proposed, implementasi dan pengukuran belum dimulai. |
| Lingkungan | Satu organisasi, satu atau beberapa server Linux privat |
| Orkestrasi | Mandor Manager dan Mandor Agent tanpa Docker Swarm atau Kubernetes |
| Runtime | Kiri Runtime melalui socket lokal pada setiap Worker |
| Trafik | Mandor Gateway berbasis Pingora |
| Antarmuka | Mandor Website, Mandor Docs dan Mandor Console memakai Angular dengan `@ojiepermana/angular@latest`. Mandor CLI menggunakan Rust. |
| Penyimpanan | PostgreSQL pada Manager dan SQLite pada Worker |
| Pembaca | Tim produk, backend, frontend, infrastruktur, keamanan dan QA |

Mandor membantu tim merilis layanan dari image OCI, memeriksa versi yang benar-benar menerima trafik, lalu memulihkan versi sehat ketika rilis bermasalah. Pengguna dapat melakukan operasi yang sama dari Mandor Console atau Mandor CLI. Keduanya mengikuti pemeriksaan izin dan aturan deployment Mandor Manager.

**Perubahan v1.2** — Ukur manfaat bagi operator sejak M0 dan uji prototipe terbatas pada M0b. Perubahan mencakup atribusi trafik ke revisi, diagnosis berbasis bukti, uji fungsi bisnis, kelayakan rollback sejak preview, aktivasi rute bersama sertifikat dan pemeriksaan instalasi. Pertahankan ID lama. T29 dan T30 melengkapi skenario lama yang diperluas. Seluruh perintah adalah rancangan perilaku.

## Daftar isi

| Produk dan deployment | Operasi dan antarmuka | Data, validasi dan rilis |
| --- | --- | --- |
| [01. Hasil yang ingin dicapai](#01-hasil-yang-ingin-dicapai) | [12. Saat koneksi atau host terputus](#12-saat-koneksi-atau-host-terputus) | [23. Data persisten dan aturan integritas](#23-data-persisten-dan-aturan-integritas) |
| [02. Batas rilis dan prioritas](#02-batas-rilis-dan-prioritas) | [13. Endpoint privat dan penemuan layanan](#13-endpoint-privat-dan-penemuan-layanan) | [24. Manifest layanan dan validasi](#24-manifest-layanan-dan-validasi) |
| [03. Pengguna dan perjalanan rilis](#03-pengguna-dan-perjalanan-rilis) | [14. Mandor Gateway dengan Pingora](#14-mandor-gateway-dengan-pingora) | [25. Log, metrik dan peringatan](#25-log-metrik-dan-peringatan) |
| [04. Arsitektur dan Mandor CLI](#04-arsitektur-dan-mandor-cli) | [15. TLS, kesehatan dan pergantian rute](#15-tls-kesehatan-dan-pergantian-rute) | [26. Backup dan pemulihan Mandor Manager](#26-backup-dan-pemulihan-mandor-manager) |
| [05. Topologi dan akses jaringan](#05-topologi-dan-akses-jaringan) | [16. Git, Mandor Build dan registry](#16-git-mandor-build-dan-registry) | [27. Upgrade Mandor dan migrasi dari Dokploy](#27-upgrade-mandor-dan-migrasi-dari-dokploy) |
| [06. Instalasi dan siklus hidup node](#06-instalasi-dan-siklus-hidup-node) | [17. Secret dan batas kepercayaan](#17-secret-dan-batas-kepercayaan) | [28. Kapasitas dan target layanan](#28-kapasitas-dan-target-layanan) |
| [07. Kontrak Mandor Agent dengan Kiri](#07-kontrak-mandor-agent-dengan-kiri) | [18. Otorisasi dan persetujuan](#18-otorisasi-dan-persetujuan) | [29. Skenario penerimaan pilot](#29-skenario-penerimaan-pilot) |
| [08. Proyek, aplikasi dan revisi](#08-proyek-aplikasi-dan-revisi) | [19. Mandor Website, Mandor Docs dan Mandor Console](#19-mandor-website-mandor-docs-dan-mandor-console) | [30. Penerimaan Mandor Console dan produksi](#30-penerimaan-mandor-console-dan-produksi) |
| [09. Penjadwalan dan kapasitas](#09-penjadwalan-dan-kapasitas) | [20. Layar dan tindakan di Mandor Console](#20-layar-dan-tindakan-di-mandor-console) | [31. Monorepo dan urutan implementasi](#31-monorepo-dan-urutan-implementasi) |
| [10. Rekonsiliasi dan antrean tahan gangguan](#10-rekonsiliasi-dan-antrean-tahan-gangguan) | [21. API Mandor Manager dan SDK Angular](#21-api-mandor-manager-dan-sdk-angular) | [32. Risiko dan keputusan produk](#32-risiko-dan-keputusan-produk) |
| [11. Rolling update dan rollback](#11-rolling-update-dan-rollback) | [22. Protokol gRPC dan pemulihan koneksi](#22-protokol-grpc-dan-pemulihan-koneksi) | [33. Sumber teknis](#33-sumber-teknis) |

**Akses cepat**  ·  [Komponen](#nama-resmi-komponen)  ·  [Mandor CLI](#cli-01-satu-executable-dan-beberapa-mode)  ·  [Website](#web-01-website-publik-mandor)  ·  [Docs](#doc-01-website-dokumentasi-pengguna)  ·  [Monorepo](#repo-01-struktur-monorepo-mandor)

## 01. Hasil yang ingin dicapai

Operator jaga dapat menunjukkan revisi ERP yang benar-benar menjawab permintaan, menjelaskan gangguan dan memilih tindakan pemulihan yang aman dalam satu tampilan Console atau satu perintah CLI, tanpa SSH.

### Masalah yang diselesaikan

Tim mengelola layanan pada VM Proxmox atau cloud. Saat dua revisi berbagi rute, status hijau di satu lapisan belum menjelaskan dampak ke pengguna. Operator perlu melihat bukti di setiap lapisan pada saat yang sama.

| Pertanyaan | Sumber bukti |
| --- | --- |
| Proses mana yang hidup? | Agent memeriksa identitas proses untuk setiap slot (Running). |
| Apakah aplikasi siap? | Agent melaporkan probe lokal (Ready). Gateway melakukan probe jaringan tersendiri. |
| Apakah rute aktif? | Gateway mengonfirmasi versi snapshot yang terpasang dan upstream yang layak. |
| Revisi mana yang menjawab pengguna? | Gateway menghitung respons per revisi dan slot, terpisah dari probe dan transaksi uji. Bedakan data usang, nol permintaan dan permintaan yang tidak mendapat respons. |
| Apakah fungsi penting bekerja? | Transaksi baca sintetis menguji hasil bisnis. Tampilkan terpisah dari hasil pemeriksaan kesiapan. |

### Ukuran keberhasilan pilot

| Indikator | Target rancangan | Pemeriksaan |
| --- | --- | --- |
| Rilis pertama | ≤ 15 menit | Mulai dari Worker siap dan image tersedia sampai respons HTTPS pertama, tanpa menunggu propagasi DNS. |
| Konsistensi | Tanpa replica tambahan permanen | Kirim perintah yang sama 100 kali dan hitung identitas aktif setelah sinkronisasi. |
| Pemulihan versi | ≤ 5 menit | Dari persetujuan rollback sampai semua rute kembali sehat dengan image lokal. |
| Kontinuitas | 30 menit tanpa Manager | Jalankan trafik tetap. Rute dan sertifikat harus masih berlaku sepanjang uji. |
| Waktu diagnosis benar | Median Mandor ≤ 1/10 median awal | Kasus berpasangan dengan tingkat keberhasilan setidaknya sama. |
| Identifikasi revisi | ≤ 10 detik per kasus dengan trafik dan data segar | Sejak halaman dibuka atau perintah dimulai sampai operator menyebut semua revisi yang menjawab pada jendela uji. |
| Diagnosis mandiri | ≥ 95% | Jumlah percobaan dengan jawaban benar tanpa SSH atau bantuan dibagi seluruh percobaan Mandor, termasuk timeout. |
| Alasan kegagalan | 100% rilis gagal | Ada kode, tahap, bukti bertanda waktu dan langkah aman. Bila penyebab belum pasti, jelaskan bukti yang kurang. |
| Kesiapan rollback | 100% preview yang berhasil dan deployment yang diterima | Ada status, sasaran bila tersedia dan alasan, termasuk rilis pertama. |
| Tindakan berbahaya | 0 | Hitung pilihan yang melanggar prosedur aman, termasuk yang ditolak sistem. |

### DX-01 — Diagnosis yang dapat diuji

Pada M0, ikuti SCP-0059. Gunakan lab lokal terisolasi dengan `approval-api` HTTP stateless sintetis, PostgreSQL berisi data dummy dan generator trafik sintetis. Jangan mengakses produksi. B01 dapat dimulai tanpa data ERP atau kehadiran operator. Sesi QA AI terpisah dari pembuat meninjau kesetaraan dan membekukan paket B02 khusus eksplorasi M0 dan M0b. Setelah B03, QA AI menilai hasil privat sesuai rubrik beku. Sebelum setiap T29 di M3 dan M4, QA manusia independen wajib mengesahkan protokol dan pasangan baru. Pengesahan AI eksploratif tidak berlaku untuk penerimaan atau klaim 10×. B03 memerlukan minimal satu operator manusia independen yang menjalankan proses saat ini sebelum melihat prototipe. Agen tidak boleh menggantikan operator manusia. M0b menunggu baseline eksploratif dan ketiga matriks teknis.

Pasangkan kasus setara, variasikan nama dan revisi, tukar urutan alat di sesi pembandingan. Operator penguji tidak membangun fitur. Profil awal T29 mengikuti [protokol pembandingan](specs/_root/0011-baseline-diagnosis.md), dengan asumsi lima operator dan empat pasangan kasus per orang. Gunakan pasangan baru pada setiap putaran T29. Waktu dihitung sejak gejala disajikan sampai operator benar menyebut revisi terdampak, penyebab atau ketidakpastian yang didukung bukti, dan langkah aman. Catat juga saat gejala hilang, waktu menunggu persetujuan dan waktu eksekusi pemulihan.

Bandingkan median diagnosis benar pada pasangan yang lengkap dengan prosedur setara. Laporkan jumlah, cakupan, median per jenis, salah diagnosis, bantuan, timeout dan tindakan berbahaya. Tanpa pembanding positif atau tanpa pasangan benar untuk suatu jenis, hasil belum dapat dinilai. Simulasi M0b tidak membuktikan 10×. T29 dan T30 dijalankan pada kandidat M3 dan diulang pada M4. Sepuluh KPI harus lulus, termasuk empat KPI teknis semula.

### DX-02 — Instalasi mandiri

Ukur dari VM bersih dengan prasyarat eksternal tercatat sampai HTTPS pertama. Laporkan waktu total termasuk tunggu DNS, waktu aktif, jumlah intervensi, tahapan terhenti dan hasil setiap percobaan. Gunakan panduan berversi dan `mandor doctor`. Ukuran ini dilaporkan terpisah tanpa ambang durasi. Target 15 menit hanya berlaku setelah Worker dan image siap.

### Keputusan produk

Satu instalasi melayani satu organisasi dengan beberapa proyek dan environment. Fokus pertama adalah aplikasi HTTP stateless milik tim tepercaya. Database ERP, antrean data dan object storage tetap dikelola lewat prosedur masing-masing.

> **Status dokumen**  Angka merupakan target. Belum ada hasil benchmark atau pernyataan kesiapan produksi.

## 02. Batas rilis dan prioritas

Versi pertama harus menyelesaikan satu alur secara utuh, dari image OCI hingga HTTPS, termasuk kegagalan di tengah pergantian versi.

### Arti prioritas

P0 wajib untuk pilot internal. P1 melengkapi rilis produksi v1. P2 adalah kandidat lanjutan yang perlu keputusan produk baru. Kriteria P0 tetap berlaku di semua fase berikutnya.

| Area | P0 · Pilot | P1 · Produksi v1 |
| --- | --- | --- |
| Sumber | Image OCI publik atau privat, pin digest, deploy manual. | GitHub, webhook tervalidasi, build Dockerfile oleh Mandor Build pada host terpisah dan promosi digest. |
| Operasi | Satu Manager, satu atau banyak Worker, satu Gateway. Scale manual dan rolling update. | Beberapa Gateway di belakang LB eksternal, drain terjadwal, pemulihan teruji. |
| Trafik | Pingora, HTTPS impor, probe, uji baca bisnis, bukti per revisi dan diagnosis. | ACME HTTP-01, auto-renew, SSE dan WebSocket aplikasi teruji. |
| Akses | Login OIDC, RBAC, secret terenkripsi, log dan audit. | Persetujuan produksi dua orang, token otomasi terbatas, notifikasi webhook. |
| Data | SQLite pada Worker, PostgreSQL pada Manager dan backup manual teruji. | Arsip WAL, restore berkala, ekspor observabilitas dan retensi otomatis. |

### Batas yang disengaja

Mandor berjalan pada host Linux dengan systemd. Instalasi tidak membutuhkan Docker Engine, Docker Swarm, Kubernetes, ingress controller, Redis atau message broker eksternal. Klien API yang kompatibel dengan Docker dan berkas Dockerfile tetap dapat digunakan.

P2 mencakup impor sebagian Compose, canary berbobot, autoscaling, Manager HA dan penyimpanan terdistribusi. VM milik pihak tak tepercaya, terminal root melalui web, migrasi volume otomatis dan emulasi seluruh fitur Dokploy berada di luar v1.

> **Aturan cakupan**  Semua persyaratan berlaku mulai P0 kecuali diberi tanda P1 atau P2. Deployment awal dapat memakai CI eksternal hingga Mandor Build P1 tersedia.

## 03. Pengguna dan perjalanan rilis

Setiap tindakan penting harus menjawab siapa yang mengubah apa, dampaknya ke pengguna, dan bagaimana memulihkan kondisi sebelumnya.

| Peran | Kebutuhan utama | Bukti selesai |
| --- | --- | --- |
| Pemilik platform | Mendaftarkan VM dan menentukan jaringan yang boleh dipakai | Identitas host terverifikasi, kapasitas dikenal dan uji koneksi berhasil. |
| Pengelola proyek | Memisahkan staging dan produksi serta mengatur akses | Kredensial dan domain tidak tertukar saat promosi. |
| Developer | Merilis image, melihat penyebab kegagalan dan mencoba ulang | Digest, log terfilter dan tahapan terlihat tanpa SSH. |
| Operator siaga | Mengisolasi Worker bermasalah dan memulihkan rilis | Riwayat menunjukkan replica sehat, ACK gateway dan target pemulihan. |
| Auditor | Melacak perubahan produksi tanpa bisa melakukan deploy | Filter aktor, waktu, proyek dan hasil dapat diekspor. |

### US-01 — Rilis normal

Developer memilih ERP / staging / approval-api, memasukkan tag, lalu melihat digest, perubahan konfigurasi dan placement. Setelah deploy, halaman rilis memperlihatkan readiness, alamat upstream yang disamarkan sesuai izin, dan status gateway. Promosi ke produksi memakai digest yang sama dengan konfigurasi khusus produksi.

### US-02 — Perubahan gagal

Jika readiness gagal, pertahankan endpoint sehat. Bila readiness berhasil tetapi uji baca bisnis gagal, hentikan kemajuan rilis, lindungi versi sehat dan tampilkan revisi terdampak, bukti serta tindakan yang diizinkan. Diagnosis otomatis mengikuti aturan yang terukur. Saran operator tidak menjalankan mutasi.

Contoh sintetis selama lima menit pada satu rute dengan dua revisi siap

| Revisi | Respons pengguna | 5xx aplikasi | Uji baca | Tindakan |
| --- | ---: | ---: | --- | --- |
| 17 | 80 | 0 | Lulus | Pertahankan slot sehat |
| 18 | 20 | 8 | Gagal | Tahan pergantian slot berikut dan verifikasi kelayakan rollback |

### US-03 — Perawatan server

Operator memilih drain. Sistem menampilkan layanan terdampak, kebutuhan kapasitas dan blocker. Worker baru boleh dimatikan setelah endpoint lama ditarik, koneksi selesai, dan aplikasi pengganti terverifikasi.

> **Batas akses**  Visibilitas proyek tidak otomatis memberi hak merilis ke produksi. Setiap operasi diperiksa kembali oleh Manager.

## 04. Arsitektur dan Mandor CLI

Manager mengatur perubahan. Pingora melayani permintaan langsung ke Worker melalui jaringan privat tanpa memanggil Manager atau PostgreSQL pada setiap request.

### Tiga jalur komunikasi

| Jalur | Alur data |
| --- | --- |
| Kendali | Operator memakai Mandor Console atau Mandor CLI. Manager memvalidasi aksi, menyimpan job di PostgreSQL lalu mengirimkannya melalui sesi gRPC yang dimulai proses pada node. |
| Distribusi image | Mandor Agent meminta Kiri menarik image dari registry OCI. Pada P1, Mandor Build memasok registry dengan image yang dapat dirujuk melalui digest. |
| Trafik pengguna | Klien HTTPS terhubung ke Mandor Gateway. Gateway memeriksa host dan path, memilih endpoint sehat lalu meneruskan permintaan ke port privat Worker. |

### Nama resmi komponen

| Komponen | Peran dan batas tanggung jawab | Artefak |
| --- | --- | --- |
| **Mandor Core** | Pustaka Rust untuk identitas, validasi manifest, aturan status, model domain dan tipe bersama. Tidak berjalan sebagai daemon. | `crates/mandor-core` |
| **Mandor Manager** | API Axum, OIDC, pemeriksaan izin, scheduler, job, rekonsiliasi, PostgreSQL serta penerbitan snapshot rute. | `mandor manager` |
| **Mandor Agent** | Proses pada Worker yang mengendalikan Kiri, memeriksa readiness, mencatat operasi di SQLite dan melaporkan inventaris. | `mandor worker start` |
| **Mandor Gateway** | Proses Pingora untuk terminasi TLS, pemilihan upstream sehat, pengalihan trafik dan drain koneksi. | `mandor gateway` |
| **Mandor Build** | Layanan P1 pada host build terisolasi untuk checkout, build, push dan pencatatan digest. | `mandor build start` |
| **Mandor Console** | Dashboard Angular yang disajikan Manager pada origin administrasi. | `apps/mandor-console` |
| **Mandor CLI** | Antarmuka terminal dan otomasi. Operasi cluster menggunakan API Manager. Perintah proses lokal menggunakan konfigurasi host. | `mandor` |

**Mandor Website** adalah situs publik untuk mengenal produk. **Mandor Docs** adalah situs panduan pengguna berversi. Keduanya dirilis terpisah dari tujuh komponen di atas. [Bagian 19](#19-mandor-website-mandor-docs-dan-mandor-console) memuat persyaratan ketiga aplikasi web.

Dalam dokumen ini, **Manager**, **Agent**, **Gateway** dan **Console** merujuk pada komponen Mandor di atas. **Worker** adalah mesin Linux tempat Mandor Agent dan Kiri berjalan. **Node** adalah identitas yang didaftarkan ke Manager untuk suatu peran. Istilah *build* tanpa awalan Mandor menyatakan pekerjaan pembuatan image.

```mermaid
flowchart TD
    UI["Mandor Console"] -->|HTTPS| M["Mandor Manager"]
    CLI["Mandor CLI"] -->|HTTPS| M
    M --> DB[("PostgreSQL")]
    A["Mandor Agent"] <-->|gRPC mTLS| M
    G["Mandor Gateway"] <-->|Snapshot dan ACK| M
    B["Mandor Build P1"] <-->|Job dan hasil| M
    B -->|Push| R[("Registry OCI")]
    subgraph W["Worker privat"]
        A -->|Socket lokal| K["Kiri Runtime"]
        A --> J[("SQLite")]
        K -->|Menjalankan| S["Replica aplikasi"]
    end
    K -->|Pull| R
    U["Pengguna aplikasi"] -->|HTTPS| G
    G -->|IP privat dan port| S
```

Operator mengakses Mandor Console atau CLI melalui jaringan administrasi. Pengguna aplikasi mengakses Mandor Gateway. Permintaan aplikasi tidak bergantung pada ketersediaan API Manager selama snapshot dan kredensial lokal masih sah.

### Kemasan aplikasi

Satu Cargo workspace menghasilkan binary `mandor`. Dalam mode standalone, Mandor Manager, Mandor Agent dan Mandor Gateway berjalan sebagai proses terpisah dengan akun serta direktori data berbeda. Kiri dan PostgreSQL tetap layanan terpisah. Axum menyajikan aset Mandor Console pada origin administrasi.

> **Keputusan penting**  Jalankan Gateway dan Manager sebagai unit systemd terpisah, termasuk pada satu host. Restart antarmuka administrasi tidak boleh memutus listener aplikasi.

### CLI-01. Satu executable dan beberapa mode

Nama executable adalah `mandor`. Subperintah proses berjalan di foreground agar supervisor seperti systemd dapat memantau proses, melakukan restart dan mengirim sinyal penghentian. Pendaftaran dilakukan sekali per identitas. Reboot tidak membutuhkan token pendaftaran baru.

| Perintah | Tempat menjalankan | Efek |
| --- | --- | --- |
| `mandor init` | Host Manager | Validasi konfigurasi awal, koneksi PostgreSQL, OIDC, CA dan penyimpanan kunci. Siapkan skema dan identitas instalasi secara idempoten. |
| `mandor manager` | Host Manager | Jalankan API, scheduler dan rekonsiliasi serta sajikan Mandor Console. |
| `mandor node token create --role worker --name worker-01` | Terminal admin | Terbitkan token sekali pakai untuk host dan peran terkait. Role yang tersedia adalah `worker`, `gateway` dan `build` (P1). |
| `mandor worker join` | Host Worker | Daftarkan identitas Mandor Agent, simpan sertifikat dan konfigurasi lokal. |
| `mandor worker start` | Host Worker | Jalankan Mandor Agent menggunakan identitas yang sudah terdaftar. |
| `mandor gateway join` | Host Gateway | Daftarkan identitas khusus Gateway. |
| `mandor gateway` | Host Gateway | Jalankan Mandor Gateway dan aktifkan listener sesuai snapshot sah. |
| `mandor build join` dan `mandor build start` | Host build P1 | Daftarkan identitas khusus build, kemudian jalankan Mandor Build. |
| `mandor standalone` | Host evaluasi | Siapkan atau mulai unit Manager, Agent dan Gateway sebagai proses terpisah setelah bootstrap. Mandor Build tetap opsional. |
| `mandor version` dan `mandor --help` | Semua host | Tampilkan versi lokal atau bantuan tanpa menghubungi Manager. |

**Konvensi instalasi Linux.** Gunakan `/etc/mandor/` untuk konfigurasi per peran, `/var/lib/mandor/` untuk state yang harus bertahan dan `/run/mandor/` untuk berkas sementara. Nama unit adalah `mandor-manager.service`, `mandor-agent.service`, `mandor-gateway.service` dan `mandor-build.service`. Pisahkan akun sistem serta izin subdirektori. Hanya akun Mandor Agent pada Worker yang boleh mengakses socket runtime Worker.

**Penghentian lokal.** Menghentikan Mandor Agent tidak mencabut identitas Worker atau menghapus container. Untuk pemeliharaan, lakukan drain melalui Manager sebelum menghentikan unit. Saat menerima SIGTERM, setiap proses berhenti menerima pekerjaan baru, menyimpan progres dan menghormati batas shutdown.

### CLI-02. Menghubungkan Worker ke Manager

Contoh berikut menggunakan nama host dan proyek ilustratif. Host Manager telah memiliki konfigurasi, sertifikat, database dan penyedia identitas yang valid. Setiap blok dijalankan pada host yang ditunjukkan.

**Host Manager**

```bash
mandor init --config /etc/mandor/manager.yaml
mandor manager --config /etc/mandor/manager.yaml
```

**Terminal administrator**

```bash
mandor login --server https://control.example.com
mandor node token create --role worker --name worker-01
```

**Host Worker**

```bash
mandor worker join --manager control.example.com:7443 --name worker-01 \
  --ca-file /etc/mandor/ca.pem --token-stdin < /run/mandor/join-token
mandor worker start --config /etc/mandor/agent.yaml
```

Operator memasang CA tepercaya dan menyediakan token ke berkas sementara berizin terbatas melalui kanal yang disetujui. Hapus berkas token setelah pendaftaran. Perintah `join` memeriksa CA, nama dan role, menghasilkan kunci lokal serta menulis konfigurasi peran hanya setelah registrasi berhasil. Tolak pendaftaran ulang dengan identitas berbeda hingga admin melakukan revoke atau prosedur pemulihan. Gateway dan Mandor Build memakai pola yang sama dengan token khusus peran.

### CLI-03. Operasi aplikasi dan infrastruktur

Perintah yang mengubah layanan jarak jauh wajib melewati API Manager, termasuk ketika CLI dijalankan langsung pada host Worker. CLI tidak boleh mengubah container milik Mandor melalui socket runtime secara langsung.

| Perintah | Hasil atau tindakan |
| --- | --- |
| `mandor login --server URL`, `mandor logout` | Buka alur OIDC melalui browser, simpan sesi pada penyimpanan kredensial OS, lalu cabut sesi ketika logout. |
| `mandor context list`, `mandor context use NAMA` | Tampilkan atau pilih instalasi Manager. Tampilkan server dan environment efektif sebelum aksi tulis. |
| `mandor doctor` | Pemeriksaan lokal baca saja sesuai peran, tanpa Manager. Laporkan prasyarat, hasil, penyebab dan langkah perbaikan. `--online` menambah cek Manager sesuai izin. Ikuti CLI-05, jangan mengubah instalasi. |
| `mandor status` | Kesehatan instalasi sesuai izin. Dengan nama aplikasi, tampilkan target dan revisi aktual, replica Ready, rute, trafik per revisi dan umur data, diagnosis, kelayakan rollback serta deployment terakhir. |
| `mandor worker list`, `mandor worker inspect NAMA` | Periksa heartbeat, versi Mandor Agent dan Kiri, label, kapasitas dan reservasi. |
| `mandor worker cordon NAMA`, `mandor worker uncordon NAMA` | Cegah penempatan baru atau izinkan kembali setelah preflight sehat. |
| `mandor worker drain NAMA --dry-run` | Tampilkan dampak tanpa mutasi. Hilangkan `--dry-run` untuk menjalankan setelah konfirmasi. |
| `mandor deploy -f mandor.yaml --dry-run` | Kirim draft ke preview dan tampilkan digest, diff, dampak trafik, resource serta `preview_id`. Tidak membuat deployment. |
| `mandor deploy --preview-id ID` | Terapkan preview yang masih sah dan sesuai scope. `mandor deploy -f mandor.yaml` menggabungkan preview dan konfirmasi interaktif. |
| `mandor scale APP --replicas N` | Tetapkan jumlah replica absolut. Nilai nol membutuhkan konfirmasi downtime. |
| `mandor logs APP --follow` | Alirkan log teredaksi sesuai izin. Tampilkan penanda bila ada baris terlewat. |
| `mandor rollback APP --revision ID` | Periksa ketersediaan digest, konfigurasi dan versi secret, lalu buat deployment baru menuju revisi yang dipilih. |
| `mandor deployment inspect ID`, `mandor deployment cancel ID` | Tampilkan progres atau batalkan dengan aturan REL-03. Pembatalan pemantauan lokal tidak membatalkan rilis. |

### CLI-04. Contoh rilis dari terminal

Contoh menggunakan file `mandor.yaml` pada [bagian 24](#24-manifest-layanan-dan-validasi). Context dan service `approval-api` sudah tersedia. Pada instalasi baru, buat proyek, environment dan service melalui Console sebelum menjalankan contoh ini. Proyek, environment dan nama layanan pada deploy diambil dari manifest. Angka 17 pada contoh rollback mengacu pada revisi sehat yang sudah ada di environment tujuan.

```bash
mandor worker list
mandor deploy -f mandor.yaml --dry-run
mandor deploy --preview-id ID_PREVIEW --wait
mandor status approval-api --project erp --env staging
mandor scale approval-api --project erp --env staging --replicas 3 --wait
mandor logs approval-api --project erp --env staging --tail 100
mandor rollback approval-api --project erp --env staging --revision 17 --wait
```

Ganti `ID_PREVIEW` dengan hasil tinjauan sebelumnya. Menjalankan `deploy -f` lagi membuat preview baru dan dapat menghasilkan digest berbeda bila tag berpindah. Jika preview habis, tinjau dan konfirmasi lagi. Jika respons hilang, ikuti aturan replay API-02.

### CLI-05. Kontrak otomasi dan penanganan error

- Target layanan harus jelas melalui manifest atau kombinasi `--project` dan `--env`. Tolak konflik dengan manifest. Jangan memilih produksi secara implisit. Perubahan produksi wajib menyebut environment tujuan secara eksplisit dan tetap mengikuti persetujuan P1.
- `--output json` menghasilkan satu objek terstruktur di stdout untuk perintah nonstreaming. Gunakan JSON per baris untuk stream. Pesan interaktif dan diagnostik menggunakan stderr. Jangan cetak token, credential atau nilai secret dalam output diagnostik.
- Sertakan `--idempotency-key` saat mengulang mutasi dari CI. Gunakan kunci yang sama hanya untuk operasi dengan payload identik. `--yes` menghilangkan pertanyaan interaktif, tanpa melewati izin, preflight atau persetujuan. Mode noninteraktif tanpa konfirmasi yang diwajibkan harus gagal aman.
- Tanpa `--wait`, hasil 202 menyatakan pekerjaan diterima. Dengan `--wait`, pantau hingga status terminal atau `--timeout`. Jika koneksi putus atau timeout, tampilkan ID untuk diperiksa ulang. Jangan mengulang deploy secara otomatis dengan kunci baru.
- Pada P1, gunakan token otomasi berumur terbatas dari penyimpanan aman atau stdin. Jangan meneruskan nilai token melalui argumen shell.

| Exit code | Arti |
| --- | --- |
| `0` | Operasi baca selesai, job diterima, atau deployment sukses jika memakai `--wait`. |
| `1` | Error internal yang belum diklasifikasikan. |
| `2` | Argumen, manifest atau konfigurasi tidak valid. |
| `3` | Autentikasi, izin atau persetujuan wajib belum terpenuhi. |
| `4` | Identitas target, versi, preview atau kapasitas bermasalah sebelum eksekusi. |
| `5` | Manager tidak terjangkau, timeout atau hasil akhir belum diketahui. |
| `6` | Deployment gagal, dibatalkan atau dipulihkan melalui rollback otomatis. |

### CLI-06. Kesetaraan dengan Mandor Console

Console dan CLI memakai kontrak REST yang sama untuk operasi bersama. Endpoint tambahan di bawah `/api/v1` mencakup `GET /nodes`, `GET /nodes/{id}`, `POST /node-tokens`, `POST /nodes/{id}/cordon`, `POST /nodes/{id}/uncordon`, `GET /services/{id}`, `GET /services/{id}/logs` dan `POST /deployments/{id}/cancel`. Filter dan otorisasi selalu divalidasi oleh Manager. Audit membedakan sumber `console`, `cli` dan `automation` tanpa mengubah identitas aktor.

## 05. Topologi dan akses jaringan

Satu VM cukup untuk evaluasi. Untuk pilot ERP, gunakan dua Worker privat agar operator bisa menguji pemindahan beban dan rolling update.

### Contoh instalasi di Proxmox

| Mesin | Alamat ilustratif | Layanan dan akses |
| --- | --- | --- |
| edge-01 | `10.10.0.10` | Pingora, satu IP publik melalui NAT atau LB. Port 80 dan 443 publik. |
| control-01 | `10.10.0.20` | Manager dan Angular pada 443 melalui VPN admin. gRPC pada 7443 privat. |
| worker-01 / 02 | `10.10.0.31 dan 10.10.0.32` | Kiri dan Mandor Agent. Port aplikasi 20000–29999 hanya untuk Gateway dan probe lokal Worker. |
| data-01 | `10.10.0.40` | PostgreSQL untuk Manager pada 5432. Akses hanya dari Manager dan proses backup. |
| build-01 P1 | `10.10.0.50` | Mandor Build pada host khusus dengan akses keluar terbatas ke Git, dependensi dan registry. |

### NET-01 — Arah koneksi

Mandor Agent, Mandor Gateway dan Mandor Build memulai stream keluar ke Manager melalui mTLS. Manager mengirim tugas pada stream tersebut. Gateway membuka koneksi data ke endpoint Worker. Jalur gRPC tidak membawa trafik aplikasi.

NET-02 — Bila hanya satu VM boleh memiliki IP publik, tempatkan Gateway bersama Manager dengan port admin pada alamat VPN terpisah. Pasang firewall default-deny. Akses lintas lokasi memakai jaringan terowongan privat yang disediakan operator.

NET-03 — Produksi dengan beberapa Gateway memerlukan LB hulu yang memeriksa kesiapan setiap Gateway. Tanpa LB atau mekanisme pengalihan setara, satu Gateway tetap menjadi titik kegagalan.

> **Uji penerimaan**  Dari internet, hanya listener publik yang ditentukan dapat dijangkau. Dari Gateway, kedua endpoint privat lolos probe. Dari Worker lain, port aplikasi ditolak kecuali ada kebijakan eksplisit.

## 06. Instalasi dan siklus hidup node

Operator dapat menyiapkan host baru tanpa menyimpan kunci SSH di Manager. Pendaftaran dan pemutusan akses selalu meninggalkan jejak audit.

### NODE-01 — Bootstrap instalasi

Pasang binary terverifikasi, jalankan migrasi PostgreSQL satu kali, lalu konfigurasi alamat Manager, issuer OIDC, grup admin awal, CA node dan referensi kunci master eksternal. Batasi akses bootstrap ke konsol lokal. Nonaktifkan bootstrap setelah admin pertama terikat.

### NODE-02 — Pendaftaran

1. Admin menentukan peran node, label lokasi dan batas alamat privat. Manager menerbitkan token sekali pakai dengan TTL 10 menit. Token hanya tampil sekali dan disimpan sebagai hash.
2. Proses yang didaftarkan memeriksa identitas Manager memakai CA tepercaya, membuat pasangan kunci lokal dan mengirim CSR serta inventaris. Token masuk melalui input terlindung. Hindari argumen proses dan riwayat shell.
3. Manager mengonsumsi token secara atomik, mencocokkan peran dan menerbitkan identitas mTLS. Host baru berstatus Pending sampai pemeriksaan runtime, disk, waktu, DNS dan jaringan selesai.

| Status | Perilaku |
| --- | --- |
| Ready | Menerima tugas sesuai peran, kemampuan dan kapasitas. |
| Cordoned | Tetap melayani tugas lama. Tidak mendapat placement baru. |
| Draining | Pindahkan tugas secara bertahap. Hentikan bila kapasitas pengganti tidak cukup. |
| Quarantined | Hentikan tugas baru dan isolasi trafik sesuai otorisasi. Tampilkan penyebab. |
| Revoked | Putus stream, tolak reconnect, tarik rute dan tandai data lokal untuk pembersihan operator. |

### NODE-03 — Pemeliharaan identitas

Sertifikat node berlaku 24 jam sebagai nilai awal. Rotasi sebelum tersisa sepertiga masa berlaku. Setelah kedaluwarsa, node wajib melalui pemulihan identitas. Jangan mencabut akses admin terakhir tanpa pengganti.

> **Uji penerimaan**  Dua Agent memakai token identik secara bersamaan. Tepat satu mendapat identitas. Reboot host yang sah mempertahankan node_id yang sama.

## 07. Kontrak Mandor Agent dengan Kiri

Mandor Agent memakai Kiri Runtime pada Linux. Kiri Linux OS tidak diwajibkan. Setiap versi runtime harus lolos uji kontrak sebelum masuk daftar versi yang didukung.

### KIR-01 — Akses dan kompatibilitas

Gunakan socket lokal `/run/kiri/docker.sock` secara eksplisit. Jangan mencoba socket engine lain. Batasi ke akun Mandor Agent yang diawasi karena akses grup Kiri setara hak root. Manager, Gateway dan container aplikasi tidak boleh menerima socket tersebut. [1–3]

| Kemampuan | Kontrak adapter dan respons kegagalan |
| --- | --- |
| Discovery | Periksa versi, arsitektur dan kemampuan yang diperlukan. Jika tidak cocok, tandai Incompatible dan jangan jadwalkan workload. |
| Image | Pull dari registry yang diizinkan. Pastikan platform dan digest cocok. Gagal verifikasi menghentikan proses sebelum create. |
| Lifecycle | Create, start, inspect, list dengan label, stop dan remove. Hanya objek milik instalasi dan assignment terkait yang boleh diubah. |
| Resource | Terapkan batas CPU, memori, PID dan port. Periksa nilai yang efektif. Tolak bila batas wajib tidak bisa diterapkan. |
| Observasi | Ambil logs, stats dan events jika tersedia. Gunakan inventaris berkala untuk mengejar event yang hilang. |

### KIR-02 — Satu pemilik restart

Kiri menangani crash proses dengan `unless-stopped` setelah perilakunya diuji. Mandor Agent mengelola readiness, pencatatan dan rekonsiliasi. Setelah lima crash dalam 10 menit, hentikan loop restart lewat operasi stop yang terverifikasi, tarik endpoint dan tampilkan CrashLoop. Pemulihan butuh revisi baru atau tindakan operator.

Setelah restart daemon atau host, baca kembali inventaris, cek batas serta port dan lakukan readiness ulang. Uji sejak M0 bahwa restart otomatis tidak mendahului pemasangan berkas wajib di tmpfs. Bila sumber resmi belum tersedia sesudah reboot, tahan start dan trafik. Gunakan berkas sintetis, ulangi dengan integrasi secret M2. Jangan membaca database internal Kiri. Buktikan kelangsungan proses saat daemon mati.

> **Baseline evaluasi**  Mulai uji dengan Kiri 0.3.4. Gunakan klien Rust kompatibel Docker API seperti Bollard hanya setelah endpoint wajib lulus. Jangan menandai operasi yang tidak didukung sebagai sukses. [1–4]

## 08. Proyek, aplikasi dan revisi

Satu aplikasi memiliki identitas tetap di dalam proyek. Setiap environment mempunyai konfigurasi, akses, domain, secret dan riwayat rilis sendiri.

### APP-01 — Model kerja

| Objek | Aturan produk |
| --- | --- |
| Project | Nama dan slug unik per instalasi, anggota dan kuota. Arsipkan hanya setelah workload serta rute aktif ditangani. |
| Environment | Misalnya staging atau production. Kebijakan promosi, akses, jaringan dan persetujuan terpisah. |
| Application | Identitas logis seperti approval-api. V1 hanya melayani HTTP stateless. Tolak proses latar mandiri dan job sekali jalan dengan alasan yang jelas sampai ada kontrak kesiapan, penghentian dan pemulihan tersendiri. |
| Service | Satu pasangan application dan environment. Menyimpan jumlah replica yang dituju, strategi dan revisi sasaran. |
| Revision | Snapshot tetap berisi digest, command, port, probe, resource, versi konfigurasi dan referensi versi secret. |
| Deployment | Upaya menerapkan revisi ke satu service. Mencatat aktor, alasan, status, event dan referensi rollback. |

### APP-02 — Edit, validasi dan promosi

Perubahan masuk ke draft. Aksi Preview memeriksa kelengkapan, perbedaan dengan revisi aktif, batas kuota, CPU, RAM, port dan ketersediaan image. Perubahan draft tidak memengaruhi trafik. Deploy mengunci isi revisi dan mengulang validasi dengan kondisi terbaru.

Promosi menyalin digest dari staging. Domain, variable, credential registry, secret, kuota dan aturan placement tetap berasal dari environment tujuan. Jika satu nilai wajib kosong, blokir promosi dan arahkan pengguna ke kolom yang tepat.

### APP-03 — Penghentian dan penghapusan

Scale ke nol menghentikan layanan setelah drain serta mempertahankan konfigurasi. Hapus memerlukan pengetikan slug, alasan dan pemeriksaan dependensi. Gunakan status Deleting sampai penarikan rute dan pembersihan terkonfirmasi. Audit tidak ikut terhapus.

> **Uji penerimaan**  Mengubah tag upstream setelah preview tidak mengubah digest yang disetujui. Promosi staging ke produksi tidak boleh membawa nilai secret staging.

## 09. Penjadwalan dan kapasitas

Scheduler memilih lokasi yang memenuhi semua syarat, memesan kapasitas dan menunjukkan alasan bila sebuah replica perlu menunggu.

### SCH-01 — Urutan pemilihan

1. Saring Worker berdasarkan kondisi Ready, heartbeat, kecocokan arsitektur, versi runtime, label wajib, jaringan dan kebijakan environment.
2. Hitung kapasitas yang tersisa dari alokasi host dikurangi cadangan sistem serta reservasi aktif dan tertunda. Sertakan kebutuhan tambahan selama rolling update.
3. Terapkan penempatan manual atau spread. Untuk spread, dahulukan node dengan replica service paling sedikit, lalu sisa memori terbesar dan node_id sebagai penentu akhir.
4. Kunci baris kapasitas dalam transaksi pendek. Periksa ulang resource dan kuota, simpan assignment, reservasi dan outbox secara atomik. Ulangi pemilihan jika terjadi konflik.

### SCH-02 — Contoh penempatan

Dua replica aktif masing-masing memerlukan 500 millicore dan 512 MiB. Rolling update dengan maxSurge 1 dan maxUnavailable 0 perlu tempat untuk satu replica tambahan.

| Worker | Kapasitas tersisa | Keputusan |
| --- | --- | --- |
| worker-01 | 800 mCPU, 384 MiB | Tolak replica baru karena memori kurang. |
| worker-02 | 900 mCPU, 1024 MiB | Bisa menerima surge bila aturan pemisahan bersifat preferensi. |
| worker-03 | 2 CPU, 4 GiB | Abaikan karena berstatus Cordoned. |

Jika anti-affinity wajib melarang dua replica service yang sama pada satu host, simulasi ini harus berakhir PendingCapacity. Operator dapat menyediakan Worker tambahan atau mengubah strategi secara eksplisit. Sistem tidak mengurangi jumlah replica sehat demi meloloskan update.

> **SCH-03 — Uji konkurensi**  Saat dua deployment memperebutkan satu slot terakhir, hanya satu mendapat reservasi. Permintaan lain menampilkan kekurangan resource dan masuk antrean evaluasi ulang.

## 10. Rekonsiliasi dan antrean tahan gangguan

Manager mencatat tujuan. Mandor Agent melaporkan fakta. Setiap siklus hanya membuat tindakan untuk selisih yang masih berlaku.

### REC-01 — Identitas operasi

Setiap service memiliki generation yang naik saat rilis, scale, rollback atau stop. Setiap replica mempunyai slot logis dan setiap penempatan memiliki assignment_id unik. Kunci operasi memuat assignment_id, generation, action dan nomor langkah.

Simpan generation tertinggi dan status langkah di SQLite sebelum ACK. Untuk operasi yang sempat terputus, periksa container berdasarkan label terlebih dahulu. Jika proses sudah berhasil dibuat, lanjutkan verifikasi. Jangan membuat salinan hanya karena ACK terlambat.

| Selisih | Tindakan |
| --- | --- |
| Replica kurang | Jadwalkan hanya slot yang hilang dan belum memiliki perintah aktif. |
| Revisi berubah | Buat pengganti sesuai strategi. Pertahankan versi aktif sampai gateway mengakui perubahan. |
| Replica berlebih | Pilih assignment pensiun. Drain, stop, verifikasi, lalu bebaskan reservasi. |
| Objek tak dikenal | Laporkan sebagai Unmanaged. Jangan menyentuh container di luar label kepemilikan. |
| Generasi usang | Tolak mutasi, kirim status terbaru dan minta sinkronisasi penuh jika riwayat tidak sesuai. |

### REC-02 — Durable job dengan PostgreSQL

Ambil pekerjaan jatuh tempo melalui `FOR UPDATE SKIP LOCKED`. Tetapkan pemilik, batas waktu sewa dan token percobaan dalam transaksi, lalu lepaskan lock sebelum I/O jaringan. Hanya pemegang token terbaru boleh menyelesaikan job. [9]

Sewa awal 60 detik diperbarui tiap 20 detik. Untuk kegagalan sementara gunakan jeda 2, 4, 8, 16 dan 32 detik ditambah jitter. Setelah lima retry, pindahkan ke antrean gagal. Error validasi gagal langsung. Retry manual selalu tercatat.

> **REC-03 — Jaminan**  Pengiriman dapat berulang. Efek yang terlihat harus idempoten. Sinkronisasi lengkap berjalan setiap 60 detik serta setelah reconnect, bersama notifikasi perubahan langsung.

## 11. Rolling update dan rollback

Operator harus mengetahui kapan perubahan mulai melayani pengguna dan sampai kapan versi sebelumnya masih bisa dipulihkan dengan cepat.

### REL-01 — Mesin status deployment

| Tahap | Syarat untuk maju |
| --- | --- |
| Queued / Planning | Hak akses, revisi, image dan kapasitas valid. Satu operasi perubahan per service. |
| Preparing | Pull digest benar, siapkan konfigurasi serta port baru. Jangan mengganggu endpoint lama. |
| Starting / Verifying | Aplikasi berjalan dan lulus tiga probe readiness berturut-turut dalam batas startup. |
| Routing | Gateway menerima snapshot baru, mengecek endpoint dan melaporkan versi aktif serta kesiapan upstream. |
| Draining | Lepas endpoint lama dari rotasi baru setelah pengganti sehat. Tunggu seluruh ACK dan koneksi selesai. |
| Succeeded | Jumlah replica sesuai target, tidak ada endpoint lama aktif, bukti wajib lengkap, fungsi bisnis yang diwajibkan lulus dan observasi akhir 60 detik selesai. Layanan sepi dapat lulus tanpa permintaan pengguna. |

### REL-02 — Pergantian bertahap

Proses satu slot per putaran. Simpan replica lama dalam keadaan hangat selama observasi per slot 30 detik, lalu hentikan dan lepas kapasitas sebelum slot berikutnya. Recreate melepaskan versi lama lebih dahulu. UI wajib menampilkan potensi downtime dan meminta konfirmasi.

### REL-03 — Batal dan pemulihan

Sebelum trafik bergeser, Cancel melepas kandidat setelah penarikan rutenya diakui. Setelah trafik bergeser, Cancel memulai rollback ke revisi sehat terakhir memakai generation yang lebih tinggi. Slot lama yang sudah dilepas dibuat ulang dari digest tetap. Bila rollback gagal, tahan versi sehat tersisa dan tampilkan NeedsIntervention.

Rollback tidak membatalkan migrasi database. Tandai rilis dengan perubahan skema yang tidak kompatibel sebagai manual-only. Gunakan migrasi bertahap yang tetap melayani versi lama selama periode rollback.

> **Uji penerimaan**  Bila slot kedua gagal readiness setelah slot pertama berubah, riwayat harus menunjukkan versi campuran, langkah pemulihan dan versi akhir untuk setiap slot.

### REL-04 — Uji fungsi bisnis saat pergantian

Pemilik ERP mendaftarkan pemeriksaan baca tanpa efek samping per layanan dan environment, dengan jalur, batas waktu dan hasil yang diharapkan. Batasi tujuan pada layanan terkait. Uji wajib pada pilot dan saat kebijakan layanan mengharuskannya. Jalankan melalui jalur Gateway dengan identitas uji tepercaya untuk revisi yang dinilai selama observasi slot 30 detik dan observasi akhir 60 detik. Simpan hasil, waktu dan identitas versi uji tanpa isi transaksi. Jika hasil wajib gagal atau belum tersedia, tahan kemajuan dan pelepasan slot yang masih dilindungi, lalu evaluasi REL-03 dan REL-05. Satu respons pengguna gagal saja tidak memicu rollback.

### REL-05 — Kelayakan pemulihan sebelum deploy

Pada preview dan sebelum deploy, promosi atau rollback, Manager menilai target revisi sehat, izin, ketersediaan digest lokal atau kebutuhan pull, versi secret, kapasitas dan bukti skema. Pemilik ERP memasok bukti kompatibilitas yang terikat environment, pasangan revisi atau digest, versi skema, waktu dan batas berlaku. Manager memeriksa kecocokan serta pencabutannya. Manifest pengguna tidak mengesahkan kompatibilitas. Perubahan bukti membatalkan keputusan yang bergantung padanya dan memerlukan tinjauan baru.

| Mode | Arti |
| --- | --- |
| `automatic` | Semua bukti untuk pemulihan otomatis tersedia dan kebijakan mengizinkan. Periksa ulang sebelum eksekusi. |
| `manual` | Pemilik harus mengikuti prosedur manual, misalnya kompatibilitas skema belum terbukti atau berubah. Dilarang memulihkan otomatis. |
| `blocked` | Sasaran tidak ada atau tidak dapat digunakan, misalnya rilis pertama, digest hilang atau secret dicabut. Tampilkan alasan dan prasyarat pemulihan. |

Status mengatur pemulihan. Rilis pertama boleh dilanjutkan bila kebijakan deploy mengizinkan. Jika kebijakan mensyaratkan pemulihan otomatis, tahan deploy saat syaratnya tidak terpenuhi. Approval P1 mengikat identitas bukti dan target pemulihan.

## 12. Saat koneksi atau host terputus

Hilangnya heartbeat tidak membuktikan mesin mati. Keputusan pemindahan harus mempertimbangkan risiko dua proses aktif pada saat yang sama.

### FAIL-01 — Ambang awal yang dapat diubah

| Sejak heartbeat terakhir | Respons Manager |
| --- | --- |
| 0–29 detik | Heartbeat normal tiap 10 detik. Perbarui inventaris dan last_seen dari jam penerimaan Manager. |
| 30–59 detik | Tandai Suspect. Bekukan placement baru, minta sinkronisasi saat tersambung kembali. |
| 60–119 detik | Tandai Offline dan beri tahu operator. Gateway mengandalkan probe sendiri untuk endpoint yang masih tersedia. |
| Mulai 120 detik | Evaluasi pengganti bagi workload duplicateSafe yang sudah dikeluarkan dari trafik. Jika syarat gagal, tampilkan Blocked. |

### FAIL-02 — Kebijakan per jenis gangguan

Manager atau PostgreSQL gagal. Hentikan mutasi dan keluarkan 503 pada API tulis. Mandor Agent mempertahankan tugas yang disahkan terakhir dan tetap melakukan pemeriksaan lokal. Gateway memakai snapshot sah terakhir selama kredensial berlaku. Jangan menebak tujuan baru.

Worker terisolasi. Bila probe melalui Gateway masih sehat, peringatkan operator dan pertahankan trafik. Bila gagal, terbitkan penarikan endpoint. Tunggu ACK seluruh Gateway aktif sebelum pengalihan otomatis. Jika tidak tercapai, perlukan isolasi jaringan yang dibuktikan.

Proses tunggal atau konsumen dengan efek samping. Default duplicateSafe adalah false. Tanpa bukti penghentian lama atau fencing eksternal, jangan buat salinan di host lain. Untuk aplikasi HTTP, pemilik harus memastikan pekerjaan latar dapat berjalan ganda dengan aman.

### FAIL-03 — Reconnect

Agent mengirim inventaris lengkap dan generasi terakhir. Manager membandingkan assignment, menandai instance usang, lalu memerintahkan drain dan pembersihan sesuai kepemilikan. Log mencatat periode data yang hilang.

> **Uji penerimaan**  Putuskan hanya jalur gRPC sedangkan HTTP tetap sehat. Tidak ada replica pengganti yang dibuat. Sambungkan kembali dan periksa tidak ada perintah usang yang mengubah versi aktif.

## 13. Endpoint privat dan penemuan layanan

Setiap endpoint mengikat satu assignment pada alamat IP privat dan port Worker. Nomor port tidak boleh dipakai ulang selama rute lama masih dapat menerimanya.

### NET-04 — Siklus hidup port

1. Manager memesan satu pasangan Worker dan port dalam transaksi. Mandor Agent memeriksa IP miliknya dan ketersediaan aktual. Jika bentrok, laporkan konflik tanpa menghentikan pemilik lama.
2. Mandor Agent membuat container dengan pemetaan ke IP privat eksplisit. Periksa hasil inspect dan koneksi dari Gateway. Jika versi Kiri tidak dapat membatasi eksposur yang disyaratkan, gagalkan preflight. [4]
3. Daftarkan endpoint setelah probe lokal berhasil. Gateway menandainya siap hanya setelah probe dari jaringan Gateway juga berhasil.
4. Saat pensiun, keluarkan endpoint dari semua snapshot aktif, kumpulkan ACK dan tunggu drain. Bebaskan port hanya setelah container lama berhenti dan rute usang tidak mungkin kembali aktif.

### NET-05 — Contoh registry

| Service dan slot | Endpoint privat | Status |
| --- | --- | --- |
| approval-api / 01 | `10.10.0.31:20001` | Ready, revisi 17. |
| approval-api / 02 | `10.10.0.32:20001` | Ready, revisi 17. |
| approval-api / 01 baru | `10.10.0.32:20002` | Probing, revisi 18. |

Jika Gateway terputus saat perubahan, tahan port dalam status Quarantined sampai Gateway mengejar snapshot atau telah dikeluarkan secara terverifikasi dari jalur trafik. Gateway yang dikeluarkan wajib menyinkronkan konfigurasi baru sebelum diizinkan bergabung kembali.

### NET-06 — Layanan internal

Sediakan listener khusus jaringan privat dengan zona DNS internal yang dikelola operator. Pisahkan tabel rute publik dan privat. Host internal pada listener publik menghasilkan 404. Nama DNS bridge Kiri tidak dianggap tersedia lintas Worker.

> **Uji penerimaan**  Setelah reboot, uji dari jaringan luar dan dari Gateway. Port privat harus tetap terisolasi. Upaya memakai port yang sedang dikarantina ditolak.

## 14. Mandor Gateway dengan Pingora

Pingora menjadi fondasi reverse proxy sejak rilis pertama. Tim membangun pengendali konfigurasi, verifikasi sertifikat dan aturan penerbitan rute di atasnya. [5–7]

### GW-01 — Pemrosesan permintaan

Gunakan `ProxyHttp` untuk memeriksa listener, host dan path melalui `request_filter`, lalu pilih tujuan sehat melalui `upstream_peer`. Jalankan health check sebagai layanan latar. Setiap request memegang satu versi konfigurasi sampai selesai.

| Kondisi | Hasil wajib |
| --- | --- |
| Host atau path tidak dikenal | 404. Jangan teruskan ke aplikasi default. Tolak Host ambigu atau tidak valid dengan 400. |
| Beberapa prefix cocok | Cocokkan host persis lalu prefix terpanjang pada batas segmen. /api tidak mencakup /apix. Tolak duplikasi. |
| Endpoint memenuhi syarat | Round-robin hanya untuk upstream Ready yang lulus probe. Gunakan timeout koneksi 3 detik dan baca idle 30 detik sebagai default HTTP. |
| Tidak ada upstream siap | 503 dengan request ID. Jika upstream gagal saat dipakai, kembalikan 502 atau 504 sesuai penyebab. |
| Request berpotensi menulis | Tidak ada retry otomatis. Default seluruh request tanpa retry. P1 dapat mengaktifkan satu retry GET atau HEAD sebelum respons. |

### GW-02 — Snapshot yang konsisten

Manager mengirim snapshot penuh berisi gateway_group, epoch, version, checksum, route_id, endpoint, kebijakan timeout dan referensi sertifikat. Validasi seluruh isi sebelum aktivasi. Tolak tujuan selain endpoint inventaris untuk environment tersebut.

Validasi dan simpan kandidat rute beserta referensi sertifikat yang cocok. Tahan singkat permintaan dan handshake baru yang terdampak, tulis penanda pasangan aktif secara atomik dan tahan gagal, lalu tukar referensi memori, buka layanan dan kirim Applied. Saat restart pulihkan hanya pasangan sah yang ditunjuk penanda. NACK prakomit mempertahankan pasangan lama. Bila tidak ada pasangan valid, jangan layani trafik terkait.

> **GW-03 — Audit jaringan**  Bangun ulang header Forwarded dari sumber tepercaya. Buat request ID, buang header hop-by-hop sesuai protokol dan catat route_id, status serta latency tanpa cookie atau isi request.

### GW-04 — Publikasi lintas layanan

Urutkan publikasi per pasangan grup Gateway dan epoch. Periksa versi dasar saat commit. Jika berubah, susun ulang snapshot penuh dari keadaan terbaru dengan hanya perubahan yang masih sah. Simpan versi, checksum, daftar anggota wajib dan outbox sekaligus. Kompensasi A tidak boleh menghapus perubahan B. Jangan memakai ACK terlambat atau versi yang lebih tinggi saja sebagai bukti keamanan. Konfirmasi keadaan aktual dan bukti seluruh anggota sebelum drain. Uji restart Manager dan interleaving setidaknya dua layanan, lalu lima pada profil NFR.

## 15. TLS, kesehatan dan pergantian rute

Readiness dari Mandor Agent menjawab apakah aplikasi siap. Probe dari Gateway memastikan aplikasi itu juga dapat dicapai dari jalur pengguna.

### TLS-01 — Sertifikat dan nama domain

Verifikasi kendali domain melalui token TXT untuk domain publik atau zona internal yang disetujui admin. Pada P0, impor chain dan private key melalui kanal terlindung. Validasi pasangan kunci, SAN, masa berlaku dan chain sesuai trust store. Pilih sertifikat berdasarkan SNI. Tolak SNI tak dikenal dan Host yang tidak sesuai kebijakan.

Uji dukungan multi-SNI pada versi Pingora dan backend TLS yang dikunci sebelum pilot. Kandidat awal adalah OpenSSL untuk Gateway. Gunakan TLS 1.2 atau lebih baru, prioritaskan 1.3. Simpan key terpisah dari payload rute dan distribusikan hanya ke Gateway berizin. [5, 11]

### TLS-02 — Otomasi P1

Manager mengelola satu order ACME HTTP-01 per domain dengan lock dan retry terbatas. Kirim challenge ke semua Gateway aktif sebelum validasi. Uji di staging CA. Mulai renewal saat tersisa sepertiga masa berlaku. Pertahankan sertifikat lama yang masih valid bila pembaruan gagal. [12]

| Peristiwa | Respons operasional |
| --- | --- |
| Endpoint baru | Probe HTTP setiap 5 detik, timeout 2 detik. Butuh tiga sukses 200 beruntun sebelum Ready. Deadline startup 90 detik. |
| Endpoint gagal | Setelah tiga kegagalan berturut-turut, hentikan pemilihan. Kembalikan setelah tiga sukses. Pisahkan liveness dari readiness. |
| Gateway NACK atau diam | Tunggu ACK konfigurasi maksimum 15 detik. Bekukan drain, kirim snapshot pemulihan bernomor lebih tinggi dan laporkan perbedaan. |
| Drain | Tolak request baru ke endpoint lama dan biarkan permintaan berjalan hingga 60 detik. Laporkan koneksi yang diputus paksa. |

> **Uji penerimaan**  Ganti sertifikat salah satu dari dua domain sambil mengirim trafik. Sertifikat domain lain dan koneksi yang telah terbentuk tidak berubah. Sertifikat kedaluwarsa tidak boleh dilayani.

## 16. Git, Mandor Build dan registry

Pada P0, gunakan image dari CI yang sudah ada. Pada P1, Mandor Build membuat image dari repositori tanpa menerima kredensial produksi.

### BLD-01 — Image yang dapat dilacak

Simpan alamat registry, namespace, tag masukan, digest, arsitektur dan waktu resolusi. Referensi deployment selalu memakai digest. Credential pull per proyek hanya boleh membaca repository yang disetujui. Tolak image yang arsitekturnya tidak cocok dengan Worker.

### BLD-02 — Pipeline Git pada P1

| Tahap | Aturan keberhasilan |
| --- | --- |
| Event GitHub | Verifikasi tanda tangan webhook pada byte asli, cocokkan repo dan branch, deduplikasi delivery_id. Jangan membangun pull request eksternal otomatis. |
| Checkout | Ambil commit SHA yang dipilih. Izinkan filter path monorepo serta perubahan dependensi bersama. Tolak context di luar checkout. |
| Build | Jalankan Dockerfile di VM build terisolasi. Uji Kiri Forge terlebih dulu. Batasi waktu 20 menit, CPU, RAM, ukuran log dan cache per proyek. |
| Publish | Push dengan kredensial tulis terbatas. Baca kembali digest registry. Rekam SHA sumber, hash konfigurasi build dan identitas Mandor Build. |
| Promote | Hubungkan digest ke draft. Validasi ulang izin environment dan kebijakan persetujuan. Satu hasil build dipakai untuk staging dan produksi. |

### BLD-03 — Jalur kegagalan

Jika build, verifikasi atau push gagal, hentikan proses sebelum deployment. Tampilkan tahap, exit code dan log teredaksi. Jika commit yang lebih baru masuk, tandai kandidat lama Superseded sesuai kebijakan branch. Jangan membatalkan deployment produksi yang sedang memindahkan trafik secara diam-diam.

> **Kriteria lulus**  Dua pengiriman webhook identik menghasilkan satu build. Kegagalan Mandor Build tidak mengganggu aplikasi berjalan. Jika Dockerfile belum didukung, gunakan image dari CI eksternal tanpa mewajibkan Docker Engine di Worker.

## 17. Secret dan batas kepercayaan

Tim yang dapat memilih image atau mengubah command bisa menjalankan kode dengan identitas aplikasi. Perlakukan hak deploy setara akses efektif ke secret yang dipasang pada service itu.

### SEC-01 — Siklus hidup secret

| Tahap | Persyaratan |
| --- | --- |
| Buat | Pilih environment, nama dan tujuan. Terima melalui HTTPS. Tampilkan metadata dan versi setelah simpan. Tidak tersedia endpoint untuk membaca nilai mentah. |
| Simpan | Gunakan envelope encryption dengan KMS atau penyimpanan kunci eksternal dan pustaka teruji. Ikat ke scope dan versi. Database menyimpan ciphertext dan referensi kunci. |
| Distribusi | Hanya untuk Agent aktif pemilik assignment melalui mTLS. Job, snapshot rute, audit, event browser dan log hanya membawa referensi. |
| Pasang | Prioritaskan berkas read-only pada tmpfs khusus assignment dengan izin minimum. Bila pemetaan gagal, jangan ganti otomatis ke environment variable. |
| Rotasi | Buat versi baru, preview dampak lalu rollout. Revisi lama tetap menunjuk versi lama selama belum dicabut. Blokir rollback yang memerlukan secret dicabut. |
| Cabut | Tandai versi tidak bisa dipakai, rotasi kredensial di sumber dan ganti workload terdampak. Catat node yang belum mengonfirmasi penghapusan. |

### SEC-02 — Pemisahan hak host

Jalankan container dengan pengguna non-root bila didukung image. Tolak privileged, host network, host PID, socket runtime, device passthrough, mount arbitrer dan capability tambahan. Validasi kebijakan di Manager dan Agent. Versi runtime yang gagal menegakkan batas wajib tidak lulus pilot.

### SEC-03 — Ketika akses kunci gagal

Aplikasi yang berjalan boleh terus memakai material sah yang telah dimuat. Setelah reboot, Worker yang kehilangan tmpfs menunggu sumber secret resmi. Jangan simpan plaintext di SQLite demi restart otomatis. Perlakukan seluruh host Worker sebagai komponen tepercaya. [10]

> **Uji penerimaan**  Gunakan secret sintetis pada uji rilis, gagal build dan restore. Pastikan nilainya tidak muncul di database plaintext, pesan error, log terpusat, audit, cache browser maupun ekspor.

## 18. Otorisasi dan persetujuan

Manager memeriksa aksi, proyek dan environment pada setiap request serta pembukaan stream. Menyembunyikan tombol pada Angular hanya membantu navigasi.

### IAM-01 — Matriks izin awal

| Peran | Hak default | Pembatasan |
| --- | --- | --- |
| Admin platform | Identitas, kebijakan, node, CA dan pemulihan instalasi | Akses proyek diberikan eksplisit. Aksi darurat memakai alasan dan audit khusus. |
| Pemilik proyek | Anggota, registry, konfigurasi, versi secret dan promosi | Terbatas pada proyek. Tidak dapat mengubah peran global. |
| Developer | Draft, deploy nonproduksi, log teredaksi, permintaan promosi | Tidak bisa mengubah rute atau secret produksi. |
| Operator | Deploy, rollback, scale dan drain pada scope yang diberikan | Drain lintas proyek membutuhkan izin infrastruktur terpisah. |
| Auditor | Baca konfigurasi tersanitasi dan ekspor audit | Tidak bisa melihat nilai secret, log mentah atau memulai mutasi. |

### IAM-02 — Autentikasi

Gunakan OIDC Authorization Code dengan PKCE. Manager menangani callback dan menyimpan sesi server-side. Gunakan cookie Secure, HttpOnly dan kebijakan SameSite yang sesuai alur login. Lindungi mutasi dengan token CSRF dan validasi origin. Wajibkan MFA dari IdP untuk akses produksi. Perubahan izin membatalkan sesi dan stream terkait. [13, 18]

### IAM-03 — Persetujuan produksi P1

Pengusul mengirim digest, hash diff, alasan dan environment. Pemeriksa berbeda dengan izin approve menyetujui atau menolak paling lambat 24 jam. Perubahan isi, target, versi secret, bukti kompatibilitas, versi uji bisnis atau identitas sumber Git membatalkan persetujuan. Validasi ulang sebelum eksekusi. Token otomasi punya scope, masa berlaku, pemilik dan kemampuan revoke. Token tidak boleh menyetujui rilisnya sendiri.

> **IAM-04 — Audit**  Catat actor_id, aksi, resource, waktu UTC, request_id, hasil, alasan dan diff tersanitasi. Tolak mutasi bila audit wajib gagal disimpan. Aplikasi hanya boleh menambah catatan audit.

## 19. Mandor Website, Mandor Docs dan Mandor Console

Mandor menggunakan Angular untuk ketiga aplikasi web dan Rust dengan Axum sebagai backend administrasi. Gunakan `@ojiepermana/angular` untuk UI, tema, navigasi, grafik dan generator SDK. Browser tidak pernah terhubung langsung ke Kiri.

### UI-00. Tiga aplikasi dengan tujuan berbeda

| Aplikasi | Lokasi | Contoh origin | Siapa yang menggunakan |
| --- | --- | --- | --- |
| Mandor Website | `apps/website` | `https://mandor.example.com` | Calon pengguna yang mengevaluasi Mandor. |
| Mandor Docs | `apps/docs` | `https://docs.mandor.example.com` | Administrator dan developer yang memasang, merilis serta memulihkan layanan. |
| Mandor Console | `apps/mandor-console` | `https://control.example.com` | Operator terautentikasi pada instalasi privat. |

Nama domain adalah contoh. Pengguna dapat mengganti origin dan base path saat build atau instalasi. Website dan Docs harus dapat dihosting secara statis tanpa proses Manager serta tanpa kredensial organisasi. Console dipaketkan sebagai aset Angular pada Manager. Jika website atau Docs tidak tersedia, operasi cluster tetap dapat berjalan.

### WEB-01. Website publik Mandor

Situs membantu pengunjung mengambil keputusan dan menjalankan instalasi percobaan. Beranda menjelaskan masalah yang diselesaikan, memperlihatkan jalur rilis dari OCI ke Pingora, lalu menawarkan tindakan **Mulai instalasi** dan **Baca dokumentasi**. Keduanya menuju halaman Docs yang sesuai versi stabil.

| Halaman | Isi wajib | Kriteria penerimaan |
| --- | --- | --- |
| `/` | Ringkasan, manfaat, batas kesiapan, contoh tampilan Console dengan data sintetis. | Pengunjung dapat mencapai quickstart melalui satu tindakan. |
| `/features` | Deployment, rollback, pengelolaan Worker, proxy, audit dan prasyarat. | Bedakan fitur tersedia, eksperimental dan rencana pengembangan. |
| `/architecture` | Diagram jalur kendali dan trafik, pilihan standalone atau multi-host, serta batas layanan stateful. | Tautkan setiap peran ke panduan operasional yang tepat. |
| `/download` | Rilis stabil per OS dan arsitektur, checksum, cara verifikasi dan tautan instalasi. | Baca manifest rilis terverifikasi. Jika belum ada artefak, tampilkan status belum tersedia. |
| `/releases` | Riwayat versi, breaking changes, kompatibilitas dan panduan upgrade. | Tautan rilis menuju dokumentasi versi tersebut. |

**WEB-02. Penyajian dan aksesibilitas.** Gunakan `ShellWeb` dan `provideShellWeb` dari subpath publik `@ojiepermana/angular/theme/shell/web` jika tersedia pada versi yang dikunci. Prerender rute publik dengan Angular. Sertakan judul unik, deskripsi, canonical URL, Open Graph, sitemap, robots dan halaman 404 yang benar. Konten utama serta tautan instalasi tersedia tanpa menunggu JavaScript. Jangan menampilkan benchmark yang belum diukur sebagai fakta pemasaran.

### DOC-01. Website dokumentasi pengguna

Simpan panduan sebagai Markdown berversi di `content/docs/`. `apps/docs` membangun halaman statis berdasarkan metadata `title`, `description`, `slug`, `order`, `version` dan `locale`. Bahasa awal adalah Indonesia. Bedakan dokumen teknis internal di `docs/engineering` dari konten yang dipublikasikan.

| Kelompok panduan | Materi minimum yang harus bisa diikuti pengguna |
| --- | --- |
| Mulai | Persyaratan Linux, Kiri, PostgreSQL, DNS, port, OIDC, instalasi standalone dan pemeriksaan rilis pertama. |
| Multi-server | Pendaftaran Worker, Gateway, konfigurasi CA, izin host, firewall, label dan drain. |
| Deploy aplikasi | Registry, preview, manifest, secret, health check, domain, TLS, scaling dan rollback. Sertakan alur Console serta CLI. |
| Referensi | Opsi perintah dan exit code yang dihasilkan dari definisi CLI, skema manifest, contoh error, kontrak API publik dan matriks versi. |
| Operasi | Diagnosis Worker offline, kegagalan readiness, rute tertunda, rotasi sertifikat, upgrade, backup, restore dan migrasi dari Dokploy. |
| P1 | Mandor Build, GitHub, approval, ACME, dua Gateway dan langkah perbaikan untuk tiap kegagalan. |

**DOC-02. Navigasi dan pencarian.** Gunakan rute `/id/{versi}/{slug}`. Alias `/id/latest/` menunjuk rilis stabil. Preview menggunakan path terpisah dan tidak diindeks. Sediakan sidebar hierarkis, daftar isi halaman, navigasi sebelumnya dan berikutnya, pemilih versi, pencarian lokal, salin blok perintah dan pemberitahuan untuk versi lama. Jika halaman tidak ada pada versi pilihan, jelaskan dan tawarkan halaman induk versi tersebut.

**DOC-03. Mutu isi.** Setiap panduan tugas berisi prasyarat, langkah, keluaran yang diharapkan, pemeriksaan hasil dan prosedur pembatalan bila berisiko. Uji tautan internal, anchor, slug ganda, contoh YAML dan kesesuaian opsi CLI di CI. Batasi sumber konten, sanitasi HTML dan jangan mengeksekusi kode dari halaman pengguna. Bangun indeks pencarian per bahasa dan versi. Hanya materi publik yang boleh masuk indeks.

**DOC-04. Keterkaitan dengan Console.** Tombol Bantuan membuka artikel sesuai versi Manager, misalnya panduan `PendingCapacity` dari detail deployment yang menunggu. Hilangkan ID proyek, token dan parameter sensitif dari URL. Instalasi tertutup dapat menunjuk ke salinan Docs internal atau menonaktifkan tautan eksternal.

### UI-00A. Versi paket untuk seluruh monorepo

Website, Docs dan Console menggunakan satu versi `@ojiepermana/angular`. Saat bootstrap dan saat membuat PR pembaruan, baca dist-tag `latest` langsung dari registry yang disetujui. Tentukan versi Angular, Node, CDK, RxJS dan peer lain berdasarkan metadata yang benar-benar diterima. Jangan menebak versi paket dari nomor versi Angular. [8, 19]

```bash
npm view @ojiepermana/angular@latest version peerDependencies engines --json
bun add --exact @ojiepermana/angular@latest
```

Contoh dijalankan dari root workspace setelah memeriksa peer. Gunakan satu `package.json` untuk workspace Angular dan commit `bun.lock`. Jika tag berubah di antara pemeriksaan dan instalasi, periksa ulang metadata versi yang terpasang. Verifikasi versi final dalam log CI. Build rutin menjalankan `bun install --frozen-lockfile` agar artefak bisa direproduksi tanpa melakukan upgrade diam-diam.

Jika registry tidak tersedia saat bootstrap, hentikan resolusi dependensi baru dengan pesan yang jelas. Jika latest tidak kompatibel, blokir PR pembaruan dan tampilkan perbedaan peer. Pertahankan lockfile versi teruji pada rilis berjalan sampai migrasi tuntas. Tidak ada angka versi npm yang diasumsikan sebagai latest dalam dokumen ini.

Gunakan token tema, tipografi, ikon dan komponen publik library pada tiga aplikasi. Pisahkan shell situs, shell administrasi dan bundle SDK. Uji ketersediaan subpath dari artefak terbit. Bila memakai `@ojiepermana/angular/static`, jalankan hanya pada proses build Node untuk halaman yang didukung. Prerender Angular tetap jalur dasar. [16, 20]

### UI-01 — Integrasi Mandor Console

Verifikasi subpath berikut pada paket yang dikunci. Gunakan komponen publik library untuk setiap kebutuhan yang tersedia. Untuk kebutuhan khusus Mandor yang belum terlayani, dokumentasikan kekurangannya sebelum menambah komponen internal. [8, 16, 17]

| Subpath dari `@ojiepermana/angular` | Penggunaan dalam Console |
| --- | --- |
| `/theme/shell/app` | ShellApp dan provideShellApp untuk kerangka admin, navigasi dan router-outlet. |
| `/theme/page` dan `/theme/styles` | Page, judul dan area aksi. Gunakan token tema resmi, mode terang dan gelap serta skala jarak seragam. |
| `/navigation` | Menu berdasarkan konteks proyek dan izin. Sinkronkan link aktif dengan router. |
| `/component/button`, `/component/dialog` | Aksi utama, konfirmasi berisiko dan alasan pembatalan. Gunakan komponen tabel dan formulir publik paket. |
| `/chart/bar` dan `/chart/line` | Kapasitas Worker, durasi rollout, error dan tren. Sertakan nilai tekstual dan tabel pendamping. |
| `/sdk` | Hasilkan model dan layanan HttpClient dari OpenAPI 3.x Manager. Integrasikan metadata izin dan navigasi jika lolos uji. |

### UI-02 — Aturan implementasi

Gunakan standalone components, lazy routes dan signals untuk state tampilan. RxJS menangani stream dan pembatalan saat berpindah scope. Impor per subpath publik. Hindari root barrel dan modifikasi langsung hasil generator. Gunakan wrapper lokal hanya untuk celah komponen yang didokumentasikan.

> **Kriteria lulus**  CI memasang paket dari lockfile tanpa konflik peer, membangun aplikasi produksi, menguji ShellApp, dialog, tabel dan grafik, lalu memeriksa perubahan SDK. UI tidak memakai API internal library. [16, 17]

## 20. Layar dan tindakan di Mandor Console

Tampilan utama menjawab tiga pertanyaan. Layanan apa yang terganggu, siapa yang sedang mengubahnya, dan apa langkah aman berikutnya?

### UI-03 — Struktur navigasi

| Menu | Rute | Tindakan |
| --- | --- | --- |
| Ringkasan | `/overview` | Filter proyek dan environment. Layanan bermasalah, deployment aktif, node offline serta sertifikat mendekati kedaluwarsa. |
| Proyek | `/projects` | Daftar aplikasi dan environment. Halaman detail memuat Overview, Revisions, Variables, Replicas, Routes dan Logs. |
| Rilis | `/deployments` | Tahap, diff, bukti per slot, ACK, uji bisnis, trafik, diagnosis otomatis dan alasan tindakan pemulihan tersedia atau ditahan. |
| Infrastruktur | `/nodes` | Tabel Worker, Gateway dan Mandor Build. CPU/RAM aktual dibanding reservasi, versi, label, heartbeat, cordon dan drain. |
| Trafik | `/traffic` | Domain, listener, prefix, TLS, upstream, probe, snapshot per Gateway dan respons per revisi dengan waktu serta kelas trafik. |
| Integrasi | `/integrations` | Registry dan uji koneksi. Pada P1 tambahkan Git, webhook, riwayat build dan notifikasi. |
| Administrasi | `/settings` | Anggota, peran, scope, audit, kebijakan, backup dan status pemeriksaan instalasi. |

### UI-04 — Alur pembuatan layanan

Pilih project dan environment, tentukan sumber, isi port dan probe, pilih resource serta placement, lalu domain dan TLS. Pratinjau menunjukkan digest, kapasitas tambahan, endpoint, risiko downtime dan status pemulihan REL-05. Tombol Deploy hanya aktif setelah preflight berhasil.

### UI-05 — Interaksi saat gangguan

Tampilkan teks status di samping warna. Data terputus memiliki cap waktu terakhir dan banner Terputus. Jangan menyamakan nilai kosong dengan nol. Saat 409 atau 412 tampilkan perbedaan versi dan pilihan muat ulang. Saat 403 arahkan ke informasi izin. Pertahankan draft nonrahasia setelah error validasi.

> **Aksesibilitas**  Navigasi keyboard penuh, fokus kembali ke pemicu dialog, label pembaca layar dan kontras AA. Uji lebar 390, 768 dan 1440 piksel. Tabel padat dapat digulir di dalam area sendiri.

## 21. API Mandor Manager dan SDK Angular

OpenAPI menjadi kontrak bersama frontend dan backend. REST menangani aksi dan pembacaan. SSE membawa perubahan status serta potongan log yang diizinkan.

### API-01 — Operasi minimum di bawah /api/v1

| Metode dan path | Perilaku |
| --- | --- |
| `GET /projects` dan `POST /projects` | Daftar sesuai scope atau buat proyek. Semua daftar menggunakan cursor dan batas maksimum 100. |
| `GET /services/{id}/release-checks` | Baca versi pemeriksaan bisnis dan metadata bukti skema yang diizinkan untuk environment layanan. |
| `PUT /services/{id}/release-checks` | Pemilik ERP dengan izin eksplisit mengatur uji baca dan bukti REL-05. Gunakan If-Match, audit perubahan, pertahankan riwayat dan tandai bukti yang dicabut. |
| `POST /services/{id}/preview` | Terima tepat satu sumber, pasangan draft_id dan draft_version atau manifest lokal lengkap tanpa menulis draft. Validasi digest, diff, placement dan rollback. Kembalikan preview_id dengan masa berlaku lima menit. |
| `POST /services/{id}/deployments` | Terima preview_id dan alasan. Catat job secara atomik dan balas 202 dengan deployment_id serta URL status. |
| `POST /services/{id}/scale` | Tetapkan jumlah sasaran absolut dan cek kapasitas. Nilai nol memerlukan konfirmasi dampak. |
| `GET /deployments/{id}` | Tahap, timestamp, generasi, hasil probe, kondisi slot, ACK, uji bisnis, traffic, diagnosis, rollback dan aksi yang diizinkan. |
| `POST /deployments/{id}/rollback` | Validasi ulang target_revision_id. Buat deployment baru dengan target eksplisit. |
| `POST /nodes/{id}/drain` | Mode preview atau eksekusi dengan konfirmasi. Laporkan workload yang tidak bisa dipindah. |
| `GET /events` | SSE dengan scope dan `Last-Event-ID`. Jika cursor terlalu lama, minta resync dan baca ulang data REST. |

Bentuk `traffic` pada pembacaan layanan dan deployment mengikuti OBS-04. `diagnosis` memuat `code`, `evidence`, `next_action` dan `observed_at`. `rollback` memuat `mode`, `target_revision_id`, `reasons` dan `evidence_id`. Gunakan null untuk sasaran atau bukti yang belum tersedia disertai alasan. Tampilkan hanya data sesuai izin. Klien membaca keputusan Manager yang sama setelah resync.

### API-02 — Konsistensi respons

Aksi yang memicu job memerlukan `Idempotency-Key` per aktor, resource dan operasi selama 24 jam. Periksa replay sebelum validasi prasyarat versi. Isi identik mendapat hasil awal, isi berbeda dengan kunci sama mendapat 409. Gunakan ETag dan `If-Match` untuk menolak edit usang dengan 412.

Kembalikan code, message, request_id, field_errors dan retryable. Bedakan 401, 403, 404, 409, 412, 422, 429 dan 503. Sertakan Retry-After apabila relevan. Setiap operationId harus stabil untuk generator SDK.

> **Uji penerimaan**  Klik ganda setelah respons jaringan hilang hanya membuat satu deployment. Reconnect stream tidak menggandakan event di timeline.

## 22. Protokol gRPC dan pemulihan koneksi

Setiap proses node memulai satu sesi kontrol dua arah. Log dan metrik harus dibatasi supaya tidak menunda heartbeat, perintah penghentian, atau ACK rute.

### RPC-01 — Pesan versi 1

| Pesan | Data dan arti |
| --- | --- |
| Hello / Welcome | node_id, role, agent_version, protocol_min/max, capabilities, session_id, server_epoch dan interval heartbeat. |
| Heartbeat / Inventory | Nomor urut, boot_id, kapasitas, runtime_version, port, assignment dan generasi aktual. Bedakan delta dan inventaris penuh. |
| Command / Accepted | command_id, epoch, generation, assignment_id, step, deadline dan spec_hash. Accepted berarti sudah dicatat secara lokal. |
| Progress / Result | Nomor event, status, error_code, retryable, ID container dan bukti pemeriksaan. Result baru final setelah kondisi aktual diperiksa. |
| RouteSnapshot / Applied | Group, version, checksum, endpoint siap dan sertifikat aktif. Rejected memuat alasan yang telah disanitasi. |
| LogChunk / Gap | stream_id, seq, timestamp, sumber, payload terbatas dan jumlah baris terlewat. |

### RPC-02 — Urutan dan pengiriman ulang

Satu sesi aktif per identitas. Sesi baru memagari sesi lama dengan token sesi. Tolak epoch yang tidak sah, generasi lebih rendah, langkah keluar urutan atau operasi baru yang melewati deadline. Perintah yang sudah tercatat mengembalikan hasil lama atau status berjalan.

Setelah koneksi putus, gunakan exponential backoff dengan jitter hingga 30 detik. Saat reconnect, tukar watermark, kirim inventaris lengkap, lalu lanjutkan job yang relevan. Hanya snapshot lengkap tervalidasi yang boleh mengubah epoch lewat prosedur pemulihan admin.

### RPC-03 — Kompatibilitas

Pertahankan protokol versi berjalan dan satu versi sebelumnya selama upgrade. Jangan gunakan kembali nomor field protobuf yang telah dihapus. Ketidakcocokan menghentikan tugas baru dan memunculkan panduan upgrade.

> **Pengendalian beban**  Gunakan antrean terbatas terpisah. Bila konsumen lambat, hentikan aliran log dengan penanda Gap. Jangan membuang command, Result atau ACK untuk memberi ruang pada log.

## 23. Data persisten dan aturan integritas

PostgreSQL menyimpan tujuan serta keputusan. SQLite menyimpan bukti lokal yang dibutuhkan Worker untuk pulih. Keduanya tidak menyimpan nilai secret dalam bentuk terbuka.

### DATA-01 — Kelompok tabel PostgreSQL

| Tabel utama | Aturan integritas |
| --- | --- |
| `projects`, `environments`, `applications`, `services` | Slug unik dalam induk. Satu service per aplikasi dan environment dalam proyek yang sama. |
| `revisions`, `deployments`, `deployment_steps` | Revisi immutable. Unique service_id dan generation untuk operasi perubahan. Satu rollout aktif per service. |
| `nodes`, `node_sessions`, `reservations` | Identitas node unik. Satu sesi aktif per node. Kapasitas tertunda ikut perhitungan scheduler. |
| `assignments`, `endpoints`, `port_leases` | Slot aktif dan kandidat dibedakan. Satu lease nonbebas per node, IP, port dan protokol. |
| `routes`, `snapshots`, `gateway_acks` | Host, prefix dan listener kanonik unik. ACK terkait gateway, epoch, versi dan checksum. Publikasi memakai versi dasar grup. |
| Bukti operasi | Agregat trafik per revisi dan slot, hasil uji baca berversi, keputusan diagnosis dan referensi bukti skema terkait dengan environment serta deployment. |
| `jobs`, `outbox`, `idempotency_keys` | Kunci deduplikasi, next_run_at, attempt, lease_until dan token. Indeks job siap dan outbox tertunda. |
| `secrets`, `secret_versions`, `certificates` | Versi tetap dengan ciphertext atau referensi eksternal. Larang hapus fisik saat masih dipakai. |
| `memberships`, `approvals`, `audit_events` | Izin bertingkat, persetujuan terikat hash, audit append-only dengan indeks scope dan waktu. |

### DATA-02 — Transaksi perubahan

Kunci service dan periksa versi. Validasi hak akses serta prasyarat. Tulis desired state, revision, deployment, job, outbox dan audit dalam satu commit. Kirim ke node setelah commit. Kompensasi dibuat sebagai langkah baru yang ditautkan pada deployment semula.

### DATA-03 — Penyimpanan lokal

Simpan assignments, command_journal, generation_watermark dan event_spool di SQLite dengan transaksi. Jika penyimpanan lokal rusak, hentikan mutasi, inventarisasi Kiri dan sinkronkan dengan Manager sebelum mengambil alih kembali.

> **Standar data**  Gunakan UUIDv7 untuk ID internal, waktu UTC dengan tampilan zona lokal, millicore untuk CPU serta byte untuk ukuran. Simpan urutan event terpisah dari timestamp.

## 24. Manifest layanan dan validasi

Simpan contoh ini sebagai `mandor.yaml`. Nama service diambil dari `metadata.name` dalam pasangan proyek dan environment. Skema `mandor/v1` adalah kontrak Mandor. Contoh ini tidak memerlukan Kubernetes.

```yaml
apiVersion: mandor/v1
kind: Service
metadata:
  project: erp
  environment: staging
  name: approval-api
spec:
  image: registry.example.com/erp/approval:1.8.0
  replicas: 2
  duplicateSafe: true
  containerPort: 8080
  resources:
    cpuMillis: 500
    memoryMiB: 512
    pids: 256
  placement:
    strategy: spread
    labels: {role: application}
    antiAffinity: preferred
  readiness:
    path: /ready
    intervalSeconds: 5
    timeoutSeconds: 2
    successThreshold: 3
    failureThreshold: 3
  rollout: {strategy: rolling, maxSurge: 1, maxUnavailable: 0}
  route:
    listener: public
    host: approval.example.com
    prefix: /
    certificateRef: approval-staging
  secrets:
    - {name: db-url, version: 4, file: /run/secrets/db-url}
```

### SPEC-01 — Interpretasi

Tolak field tidak dikenal, key ganda, port di luar 1–65535, resource nonpositif, probe dengan timeout melebihi interval dan strategi yang tidak dapat maju. Pastikan host, label, secret, issuer dan registry sesuai scope. Contoh ini memerlukan dua slot aktif dan satu slot sementara.

> **SPEC-02 — Keterulangan**  Resolusi tag menjadi digest terjadi pada preview. Simpan digest pada revisi beserta konfigurasi efektif dan ID versi secret. Ekspor YAML selalu menghilangkan nilai sensitif.

## 25. Log, metrik dan peringatan

Operator dapat menelusuri masalah dari nama layanan hingga deployment, container, Worker dan request yang relevan tanpa meminta kredensial host.

### OBS-01 — Apa yang dicatat

| Sumber | Sinyal dan tindakan |
| --- | --- |
| Manager | Job tertua, waktu tunggu, retry, selisih replica dan durasi tahapan. Tautkan ke deployment_id dan request_id. |
| Mandor Agent pada Worker | Heartbeat, uptime, versi, CPU, RAM, disk, crash dan jumlah instance Ready. Bedakan data stale dari angka nol. |
| Gateway | Request per detik, p50/p95/p99, 4xx, 5xx, upstream sehat, ACK tertunda, masa berlaku TLS dan koneksi yang sedang drain. |
| Mandor Build P1 | Durasi, status, commit, digest, ukuran image dan penyebab gagal. Pisahkan log build dari log aplikasi. |

### OBS-02 — Retensi awal

Mandor Console menyediakan live tail, pause, pencarian dan unduhan teredaksi sesuai izin. Batasi 1.000 baris awal serta 10 stream per pengguna. Mandor Agent menahan ring buffer lokal hingga 24 jam atau 100 MiB per service, mana yang tercapai dulu. Redaksi sebelum penyimpanan. Batasi juga total per host.

Simpan event deployment 90 hari, audit 365 hari dan agregat metrik per menit selama 14 hari sebagai default yang dapat diubah. PostgreSQL tidak menampung seluruh stdout. P1 mengekspor telemetri lewat OpenTelemetry Collector dan mengirim alert melalui webhook dengan deduplikasi.

### OBS-03 — Ambang peringatan

Peringatan jika Worker offline 60 detik, disk melebihi 80% selama lima menit, sertifikat tersisa 14 hari atau job tidak maju lima menit. Kritis jika upstream sehat nol selama 15 detik, sertifikat tersisa tiga hari, atau rasio 5xx melebihi 5% pada sedikitnya 100 request selama lima menit.

> **Uji penerimaan**  Hentikan satu Worker dan jalankan log berkecepatan tinggi. Operator melihat satu insiden dengan tautan ke service, penanda log terlewat dan notifikasi pulih saat kondisi normal.

### OBS-04 — Respons aktual per revisi

Saat memilih upstream, Gateway mengikat snapshot, assignment, revisi dan slot ke permintaan sampai selesai, termasuk selama drain. Hitung per layanan, revisi, slot dan kelas `user`, `synthetic` atau `probe`. Identitas uji ditetapkan dari sumber tepercaya. Pisahkan `forwarded`, `responses`, `app_5xx`, `gateway_errors`, `last_response_at` dan `observed_at`. Kegagalan sebelum pemilihan tetap di tingkat rute. Pertahankan agregat terbatas tanpa isi permintaan atau label metrik per request ID.

Kirim tiap 5 detik untuk jendela lima menit. Manager mencegah hitung ganda saat replay dan menggabungkan laporan Gateway yang berbeda. Laporan hilang atau berumur lebih dari 15 detik menandai data usang. Tampilkan cakupan parsial dan waktu terakhir. Nol hanya sah saat laporan lengkap dan segar. Bila penyebut nol, rasio tidak tersedia. Pengiriman statistik tidak menghambat trafik, heartbeat atau ACK. Tampilkan angka pengguna terpisah dari pemeriksaan sintetis. Untuk migrasi, rasio keputusan mencakup juga 5xx Gateway tanpa menghitung respons dua kali.

## 26. Backup dan pemulihan Mandor Manager

Pemulihan harus mengembalikan kemampuan mengelola workload yang sudah berjalan tanpa langsung menimpa kondisi terbaru di lapangan.

### DR-01 — Aset yang dilindungi

| Aset | Kebijakan |
| --- | --- |
| PostgreSQL Manager | P0 backup terenkripsi harian dan sebelum upgrade. P1 base backup mingguan dan arsip WAL berkelanjutan, retensi 30 hari dan salinan di lokasi berbeda. [14]. |
| Kunci dan identitas | Cadangkan referensi dan material pemulihan sesuai prosedur penyedia kunci, terpisah dari data. Uji pemulihan CA dan dekripsi secret sintetis. |
| Registry | Pertahankan seluruh digest aktif, target rollback dan lima rilis sehat terakhir. Verifikasi ketersediaan sebelum penghapusan atau perubahan retensi. |
| Gateway dan Worker | Cache lokal untuk kontinuitas. Bangun ulang dari inventaris terverifikasi jika mesin hilang. Jangan memulihkan identitas yang sama ke dua mesin aktif. |
| Data aplikasi | Database ERP dan volume pelanggan mempunyai rencana backup terpisah. Status backup Manager tidak membuktikan data aplikasi bisa dipulihkan. |

### DR-02 — Prosedur pemulihan

1. Isolasi Manager lama dan cegah dua penulis. Pulihkan PostgreSQL di jaringan terpisah. Periksa migrasi, akses kunci dan audit terakhir.
2. Jalankan Manager dalam mode baca saja. Hubungkan kembali node secara terkendali dan bandingkan inventaris, generasi, port, digest dan snapshot dengan backup.
3. Minta keputusan operator untuk setiap konflik yang timbul setelah titik backup. Terbitkan epoch baru yang sah, sinkronkan node dan aktifkan mutasi bertahap.
4. Jalankan rilis uji serta rollback. Simpan bukti waktu pemulihan dan data terakhir yang berhasil dipulihkan.

> **Target P1**  RPO maksimal 15 menit dan RTO maksimal 60 menit untuk data Manager pada skala referensi. Ukur dalam simulasi bulanan. Bila arsip WAL tertinggal, tandai target berisiko.

## 27. Upgrade Mandor dan migrasi dari Dokploy

Migrasikan satu aplikasi stateless terlebih dulu. Pertahankan jalur lama sampai jalur baru lulus uji fungsional, trafik dan pemulihan.

### MIG-01 — Pemetaan aset

| Aset lama | Tujuan di Mandor dan cara verifikasi |
| --- | --- |
| Project dan environment | Buat struktur baru, cocokkan izin per anggota dan periksa kuota. |
| Image dan konfigurasi | Ambil digest dari registry. Masukkan ulang secret melalui kanal aman dan bandingkan nama variabel tanpa mencatat isinya. |
| Service Swarm | Konversi jumlah replica, resource dan placement ke service. Tinjau aturan yang tidak mempunyai padanan satu per satu. |
| Traefik labels dan domain | Bangun rute Pingora eksplisit. Uji TLS, host, path, redirect dan ukuran request. Catat middleware tanpa padanan sebagai blocker. |
| Volume dan jaringan | Keluarkan workload stateful dari migrasi otomatis. Ganti nama DNS khusus Swarm dengan endpoint privat yang tervalidasi. |

### MIG-02 — Pengalihan trafik dengan jalur kembali

Pada M3, SCP-0041 B06 memerlukan keputusan pemilik ERP atas API HTTP stateless berisiko rendah, histogram permintaan nyata per lima menit saat sibuk dan sepi, baseline 5xx yang sebanding dan kecukupan sampel. Tahan B07 bila bukti atau izin belum lengkap. Trafik sintetis dan probe tidak dihitung sebagai sampel nyata. Gunakan [formulir ERP](engineering/scp-0041-b06.md). Usulan awal 100 permintaan nyata per jendela perlu dikonfirmasi pemilik ERP. Untuk trafik rendah, sepakati metode sampel yang representatif sebelum pengalihan atau pilih API lain. Jangan menambahkan transaksi sintetis ke penyebut. Jika sampel tidak cukup, tahan kelulusan. Kegagalan fungsi kritis memicu prosedur kembali tanpa menunggu sampel.

Siapkan Worker terpisah dari host Dokploy. Uji dengan hostname sementara, health check dan transaksi sintetis. Bekukan perubahan di sistem asal. Buktikan penghentian konsumen tunggal dan tugas terjadwal di sisi aktif sebelum mengaktifkan penggantinya pada kedua arah. Alihkan LB atau DNS, lalu pantau error dan latensi.

Kembalikan trafik ke asal jika fungsi kritis gagal atau rasio 5xx meningkat lebih dari satu poin persentase selama lima menit dengan sampel memadai. Simpan jalur lama selama minimal satu TTL DNS penuh dan 24 jam observasi. Hapus instalasi lama hanya melalui keputusan terpisah.

### UPG-01 — Upgrade Mandor

Uji matriks versi lebih dulu. Backup, jalankan migrasi database aditif, upgrade Manager, lalu satu Worker percobaan dan Gateway bergantian. Jangan upgrade Kiri di seluruh node bersamaan. Bila hanya ada satu Gateway, jadwalkan jendela pemeliharaan.

> **Batas migrasi**  Dokploy mendokumentasikan kebutuhan Swarm untuk deployment server. Instalasi baru berdiri sendiri dan tidak mengambil alih database internal atau mengubah cluster asal. [15]

## 28. Kapasitas dan target layanan

Keputusan produksi didasarkan pada pengukuran terhadap beban ERP yang representatif. Target berikut perlu disepakati dan diuji di lingkungan yang tercatat.

### NFR-01 — Profil pengujian referensi

Satu Manager 4 vCPU / 8 GiB, PostgreSQL terpisah 4 vCPU / 8 GiB, dua Gateway masing-masing 2 vCPU / 4 GiB dan lima Worker masing-masing 8 vCPU / 16 GiB. Gunakan LAN 1 Gbps, 40 service, 80 replica HTTP ringan, 10 operator aktif dan lima deployment bersamaan untuk service berbeda.

| Ukuran | Ambang lulus | Metode |
| --- | --- | --- |
| API baca | p95 ≤ 300 ms | Daftar 50 item, 20 request/detik selama 15 menit setelah pemanasan. |
| Penerimaan deploy | p95 ≤ 1 detik | Hingga 202 setelah commit, tanpa waktu pull dan startup. |
| Tambahan latensi proxy | p95 ≤ 5 ms | Bandingkan dengan akses langsung ke backend yang sama, 500 RPS, 1 KiB, koneksi persisten, 30 menit. |
| Perubahan rute | p95 ≤ 5 detik | Dari commit snapshot sampai ACK semua Gateway dengan upstream sudah sehat. |
| Rolling update | 0 kegagalan akibat pergantian | 100 RPS, request singkat, 10 rollout, kapasitas surge cukup dan backend stabil. |
| Mandor Agent | RSS idle ≤ 80 MiB | Ukur Mandor Agent terpisah dari Kiri dan aplikasi selama 30 menit. Catat pula RSS total host. |

### NFR-02 — Laporan yang diwajibkan

Jalankan tiga kali dengan versi yang sama. Laporkan median antar-run, p95, p99, error, konsumsi CPU/RAM, kecepatan disk, ukuran image dan konfigurasi TLS. Pisahkan cold pull, warm pull, startup dan readiness. Jangan mendasarkan sizing pada benchmark startup laptop.

> **Syarat interpretasi**  Tidak ada jaminan tanpa downtime saat kapasitas tidak cukup, koneksi panjang melewati timeout, skema database tidak kompatibel atau seluruh Gateway gagal bersamaan.

## 29. Skenario penerimaan pilot

Semua skenario P0 harus lulus di Linux yang sama dengan target deployment. Setiap pengujian menghasilkan jejak event, inventaris sebelum dan sesudah serta hasil dari sisi klien.

| ID dan cakupan | Stimulus | Hasil wajib |
| --- | --- | --- |
| T01 / NODE | Daftarkan dua host dengan token sama dan coba gunakan ulang setelah TTL | Satu identitas diterbitkan. Percobaan berikut ditolak dan diaudit. |
| T02 / KIR | Uji pull, limit, bind privat, label, inspect, log, stop, restart daemon dan reboot tanpa sumber berkas wajib di tmpfs. | Inventaris cocok. Start dan trafik tertahan hingga berkas sah tersedia. Satu assignment pulih dan lulus tiga probe baru. |
| T03 / APP | Promosikan digest staging ke produksi dengan satu secret tujuan hilang | Promosi terblokir. Tidak ada secret staging yang disalin. |
| T04 / SCH | Dua service mencoba mengambil kapasitas untuk satu slot terakhir | Satu reservasi aktif. Yang lain PendingCapacity dengan alasan tepat. |
| T05 / REC | Putuskan koneksi sesudah create sebelum ACK. Kirim ulang perintah | Identitas lama ditemukan. Tidak ada tambahan container untuk assignment yang sama. |
| T06 / REL | Gagalkan readiness slot kedua. Ulangi dengan /ready 200 dan uji bisnis gagal, lalu gangguan di detik ke-59 observasi akhir. Pulihkan A saat B sudah berhasil. | Tidak ada sukses palsu. Versi sehat terlindungi, B tidak berubah. Rollback aman atau intervensi beralasan. |
| T07 / FAIL | Matikan Manager dan PostgreSQL 30 menit. Lanjutkan trafik lalu hidupkan kembali | Rute sah tetap dilayani. Tidak ada job ganda saat sinkronisasi ulang. |
| T08 / NET | Reboot Worker dan uji ulang kebijakan port dari luar serta dari Gateway | Tidak ada eksposur aplikasi langsung dari luar. Port yang dikarantina tidak dialokasikan ulang. |
| T09 / GW | Kirim snapshot salah, asing dan usang. Uji dua layanan satu grup, ACK terlambat dan restart Manager. | NACK menjelaskan penolakan. Perubahan sah tetap utuh, port terlindungi dan hanya bukti aktif yang diterima. |
| T10 / TLS | Rotasi satu domain, uji kunci salah, urutan kedatangan terbalik dan proses mati di tiap batas commit. | Domain lain aman. Hanya pasangan rute dan sertifikat sah yang pulih dan diakui. |

> **Bukti uji**  QA menyertakan versi binary, OS, Kiri, Pingora dan manifest tersanitasi. Tautkan setiap kegagalan ke requirement dan langkah reproduksi.

## 30. Penerimaan Mandor Console dan produksi

Pengujian melibatkan pengguna dari dua proyek dan dua environment agar kesalahan scope dapat terdeteksi sebelum data produksi masuk.

| ID dan tahap | Simulasi | Hasil wajib |
| --- | --- | --- |
| T11 / P0 | Developer membuka link produksi langsung, mencoba mutasi API dan mengganti pemeriksaan layanan tanpa izin pemilik | Manager menolak aksi, log lintas proyek tidak bocor, audit denial terbentuk. |
| T12 / P0 | Reset sesi saat SSE aktif, ulangi submit lalu buka draft dari dua tab | SSE lama tertutup, satu job untuk replay dan konflik edit terdeteksi. |
| T13 / P0 | Jalankan tugas utama via keyboard pada tiga ukuran layar, tema terang dan gelap | Fokus konsisten, teks status terbaca dan dialog berbahaya menyebut target eksplisit. |
| T14 / P0 | Simulasikan volume log tinggi dan sinkronisasi ulang setelah disk Agent penuh | Heartbeat tidak tertahan log. Agent menolak mutasi yang tak bisa dicatat. UI memberi tahu operator. |
| T15 / P0 | Putuskan hanya gRPC Worker yang masih sehat. Uji berikutnya matikan seluruh host | Tidak ada duplikasi saat partisi. Hanya workload eligible yang dipindah setelah kondisi aman. |
| T16 / P0 | Pulihkan backup harian di lingkungan terisolasi dan cocokkan node dengan inventaris | Tidak ada penghentian otomatis terhadap revisi yang lebih baru dari backup. |
| T17 / P1 | Satu Gateway gagal ACK saat rollout. Uji ulang dengan koneksi SSE dan WebSocket panjang | Drain tertahan sampai konvergen. Koneksi terputus paksa dicatat dan klien bisa reconnect. |
| T18 / P1 | Git webhook identik, commit berganti, approval lama dan kredensial Mandor Build dicabut | Dedup berhasil, approval usang gugur, push gagal tanpa mengubah produksi. |
| T19 / P1 | Gagalkan renewal ACME dan simulasi restore ke titik waktu pilihan | Alert penurunan masa berlaku muncul, sertifikat sah dipertahankan dan target DR terukur. |
| T20 / P1 | Jalankan seluruh profil NFR, lalu soak test 24 jam | Ambang tercapai, tidak ada kebocoran port, pertumbuhan antrean tanpa batas atau perubahan rute liar. |

### Uji tambahan Mandor v1.2

| ID | Cakupan | Syarat lulus |
| --- | --- | --- |
| T21 / CLI | Jalankan `mandor worker join`, restart Agent dan jalankan `mandor worker list`. | Satu identitas Worker, satu sesi aktif dan tidak ada token di daftar proses. |
| T22 / CLI | Ubah tag sesudah preview CLI, deploy dengan ID dan cocokkan Console. Kirim 100 permintaan lab saat revisi bercampur dan rute berganti. Ulangi saat sepi dan saat laporan putus. | Preview tanpa mutasi layanan. ID, digest yang ditinjau, slot dan audit cocok. Hitungan per revisi sesuai klien, kelas terpisah, nol dan usang berbeda. |
| T23 / CLI | Hilangkan respons 202, ulangi kunci idempoten dan hentikan pemantauan lokal. | Hanya satu job berjalan. Operator dapat melanjutkan inspeksi tanpa menghentikan rollout. |
| T24 / CLI | Uji izin, konflik, timeout, JSON, rollback otomatis dan produksi tanpa konfirmasi. Ubah skema atau cabut secret setelah preview. | Exit code sesuai CLI-05, stdout dapat diparse, tidak ada mutasi tanpa izin. Pemulihan tak aman tertahan dengan alasan. |
| T25 / WEB | Render halaman publik tanpa Manager aktif serta tanpa JavaScript. | Konten utama, tautan Docs dan panduan instalasi dapat dibaca. Tidak ada permintaan ke API privat. |
| T26 / DOC | Cari panduan rollback, ganti versi, salin perintah dan buka tautan bantuan dari Console. | Halaman sesuai versi, sintaks CLI sah, anchor utuh dan tidak ada informasi privat di URL. |
| T27 / REPO | Instal dari checkout bersih, buat SDK dan bangun tiga aplikasi Angular serta binary. | Versi UI sama, lockfile tidak berubah, contoh lolos validasi dan pemeriksaan dependensi publik lulus. |
| T28 / REPO | Ubah hanya satu artikel Docs, lalu ubah skema manifest bersama. | Perubahan pertama hanya menerbitkan Docs. Perubahan kedua menjalankan seluruh pemeriksaan terdampak tanpa otomatis men-deploy cluster. |
| T29 / P0 | Setelah QA manusia independen mengesahkan protokol dan pasangan baru, uji operator independen pada dua antarmuka dengan insiden DX-01 dan bukti usang. | Enam KPI operator bagian 01 lulus, pembanding dan seluruh percobaan tercatat. |
| T30 / P0 | Mulai dari VM bersih, jalankan doctor lokal dan online, uji prasyarat hilang lalu ikuti panduan sampai HTTPS. | Diagnosis tepat tanpa mutasi atau kebocoran. Waktu, kendala dan bantuan tercatat terpisah dari KPI 15 menit. |

> **Keputusan rilis**  M3 memerlukan T01–T16 dan T21–T30 (26 kasus). M4 memerlukan T01–T30 (30 kasus). Pada setiap tahap, 10 KPI dan semua hasil wajib harus cocok dengan satu kandidat. Perubahan kandidat mengulang seluruh penerimaan tahap itu. Blokir peluncuran bila ada kebocoran akses, salah rute lintas proyek, kehilangan data, duplikasi efek bisnis atau pemulihan yang belum diuji.

## 31. Monorepo dan urutan implementasi

Bangun satu alur vertikal yang bisa diuji sejak awal. Lengkapi otomasi setelah jalur rilis, trafik, rollback dan pemulihan terbukti.

### REPO-01. Struktur monorepo Mandor

Satu repositori Git memuat satu Cargo workspace untuk Rust dan satu Angular workspace dengan tiga application project. Tim dapat menguji dan merilis setiap artefak secara terpisah. Tabel berikut mendefinisikan lokasi relatif terhadap root `mandor/`.

| Path | Isi dan pemilik |
| --- | --- |
| `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml` | Daftar anggota workspace, versi dependensi Rust bersama dan toolchain teruji. |
| `package.json`, `bun.lock`, `angular.json`, `tsconfig.json` | Konfigurasi workspace web, target `website`, `docs` dan `mandor-console` serta pustaka internal. |
| `apps/mandor/` | Binary Rust `mandor`. Parsing mode, wiring dependensi dan inisialisasi proses. |
| `apps/website/` | Mandor Website, halaman produk dan integrasi manifest unduhan publik. |
| `apps/docs/` | Mandor Docs, renderer Markdown, navigasi, pencarian dan pemilih versi. |
| `apps/mandor-console/` | Dashboard privat, auth, fitur proyek, rilis, Worker, Gateway dan audit. |
| `packages/brand/` | Logo, identitas Mandor, token tema dan konfigurasi `@ojiepermana/angular` bersama. |
| `packages/web-shared/` | Header dan footer publik, format konten, tautan rilis dan elemen aksesibilitas yang dipakai Website dan Docs. |
| `packages/mandor-sdk/` | SDK Angular hasil generator OpenAPI, hanya untuk Console. |
| `crates/mandor-core/`, `crates/mandor-contracts/` | Model, validasi domain dan binding kontrak hasil generator. |
| `crates/mandor-cli/`, `crates/mandor-client/` | Definisi perintah, rendering hasil, ekspor referensi CLI dan klien API Rust. |
| `crates/mandor-manager/` | Axum, identitas, REST, SSE, persetujuan, registry, orkestrasi serta audit. |
| `crates/mandor-agent/`, `crates/mandor-runtime-kiri/` | Eksekusi lokal, inventaris, pemulihan, interface runtime dan adapter Kiri. |
| `crates/mandor-gateway/`, `crates/mandor-build/` | Proxy Pingora dan layanan build P1 yang berjalan pada host berbeda. |
| `crates/mandor-scheduler/`, `crates/mandor-jobs/` | Penempatan, rekonsiliasi, lease, retry dan pemulihan pekerjaan. |
| `crates/mandor-store/`, `migrations/postgres/`, `migrations/sqlite/` | Persistensi Manager dan Agent, migrasi serta uji upgrade. |
| `contracts/openapi/`, `contracts/proto/`, `contracts/schema/` | Spesifikasi API Manager, protokol node dan JSON Schema untuk `mandor.yaml`. |
| `content/docs/`, `content/releases/`, `examples/` | Panduan pengguna, catatan rilis dan manifest contoh yang diuji. |
| `docs/engineering/`, `docs/adr/` | PRD, keputusan arsitektur dan prosedur internal yang tidak ikut dipublikasikan. |
| `deploy/systemd/`, `deploy/config/`, `scripts/` | Unit, template konfigurasi tanpa secret, bootstrap dan tooling pengembangan. |
| `tests/contract/`, `tests/e2e/`, `tests/failure/` | Uji kompatibilitas, alur lintas komponen, restart dan partisi jaringan. |
| `.github/workflows/` | CI per perubahan, pemeriksaan lintas workspace dan rilis artefak. |

### REPO-02. Batas dependensi

1. `mandor-core` tidak mengimpor komponen executable. Manager, Agent, Gateway dan Build memakai kontrak yang sama tanpa saling mengimpor implementasi proses.
2. `apps/mandor` merangkai komponen. Klien CLI untuk operasi jarak jauh hanya memanggil Manager. Adapter Kiri pada Worker hanya boleh digunakan dari Agent. Mandor Build mempunyai lingkungan dan kredensial tersendiri.
3. Website dan Docs boleh mengimpor `brand` serta `web-shared`. Console boleh memakai `brand` dan SDK. Gagalkan build bila bundle publik memuat SDK privat, data instalasi, isi `docs/engineering` atau endpoint admin internal.
4. OpenAPI dan protobuf ditinjau sebelum implementasi bersama. Satu skema sumber untuk tiap kontrak. Generator membuat SDK dan contoh referensi. CI menolak perbedaan yang belum dikomit atau perubahan API yang memutus kompatibilitas tanpa versi baru.
5. Contoh layanan pada bagian 24 menjadi fixture `examples/approval-api/mandor.yaml`. Uji validasi, rendering di Docs dan preview CLI memakai fixture yang sama. Metadata CLI menghasilkan daftar opsi, bantuan terminal dan referensi Docs.

### REPO-03. Perintah pengembangan yang harus disediakan

| Perintah target di root | Tujuan |
| --- | --- |
| `bun run dev:website` | Situs publik dengan data rilis contoh pada port 4200. |
| `bun run dev:docs` | Dokumentasi dan indeks pencarian lokal pada port 4201. |
| `bun run dev:console` | Console pada port 4202 dengan proxy lokal ke Manager atau mock terpilih. |
| `bun run generate:sdk` | Regenerasi SDK Angular dari OpenAPI melalui `@ojiepermana/angular/sdk`. |
| `bun run check:docs` | Validasi Markdown, internal link, versi, manifest contoh dan perintah CLI. |
| `bun run build:website`, `bun run build:docs`, `bun run build:console` | Buat tiga keluaran terpisah di `dist/website`, `dist/docs` dan `dist/mandor-console`. |
| `cargo test --workspace --locked` | Jalankan uji Rust yang tidak memerlukan node khusus. |
| `cargo build --release --locked -p mandor` | Buat executable Linux untuk target yang dipilih. Pipeline rilis memaketkan hasil build Console dengan versi Manager yang sesuai. |

### REPO-04. Pipeline dan artefak

| Perubahan | Pemeriksaan minimum | Hasil rilis |
| --- | --- | --- |
| Website atau konten produk | Prerender, tautan, SEO, aksesibilitas dan integritas manifest unduhan | Website statis, dipublikasikan terpisah dari cluster. |
| Docs dan contoh | Tautan, pencarian, validasi skema, snapshot kode dan versi CLI | Paket Docs per versi serta salinan statis untuk jaringan tertutup. |
| Console atau SDK | Uji peran, kontrak REST/SSE, navigasi, aksesibilitas dan build release | Bundle privat yang disertakan dalam paket Manager. |
| Tema, library UI atau lockfile web | Build dan smoke test ketiga aplikasi, cek peer dan ukuran bundle | Laporan kompatibilitas versi serta artefak terdampak. |
| Core, protokol, kontrak atau skema | Regenerasi binding, kompatibilitas N dan N-1, QA CLI, SDK, Docs dan Linux | Kontrak terversi beserta rilis terkait. |
| Binary, runtime atau migrasi | Format, lint, pengujian, migrasi, upgrade, rollback dan simulasi gangguan | Arsip binary per arsitektur, unit systemd, contoh konfigurasi, checksum, SBOM dan catatan rilis. |

Perubahan yang hanya menyentuh Website atau Docs tidak boleh otomatis mengubah cluster. Publikasikan manifest unduhan setelah arsip dan checksum tersedia. Gunakan nomor versi produk untuk binary, Console dan Docs. Gunakan commit terpisah sebagai identitas build website. Nomor versi PRD tidak menentukan nomor rilis Mandor.

### Rencana pengiriman per tahap

| Tahap dan pemilik | Hasil | Kriteria keluar |
| --- | --- | --- |
| M0 / Produk, Platform dan QA | Profil lab sintetis dan baseline manusia, matriks Kiri termasuk tmpfs, Pingora dua SNI, Angular dan SDK | Rubrik dibekukan dan matriks wajib lulus. |
| M0b / Produk dan QA | Prototipe lab terbatas setelah M0, satu Manager minimal, satu Gateway, dua Worker dengan approval-api sintetis | Operator menunjukkan revisi yang menjawab, menjelaskan kegagalan dan memilih langkah aman. Pisahkan bagian simulasi. Jika gagal, perbaiki dan ulang sebelum fondasi. |
| M1 / Backend dan UI | Manager, PostgreSQL, OIDC, audit, Console, CLI, doctor, tiga kerangka build, registrasi Worker dan inventaris Kiri | Dua Worker terdaftar, satu aplikasi berjalan. UI membedakan Running dari Ready. |
| M2 / Runtime dan jaringan | Scheduler, job, snapshot, TLS, pemeriksaan bisnis, bukti trafik dan preview rollback | HTTPS dua replica dari Console dan CLI. Diagnosis sesuai respons klien. |
| M3 / Operasi dan QA | Pemulihan, drain, telemetri, Website, Docs, instalasi mandiri dan pilot | T01–T16 dan T21–T30 serta 10 KPI lulus sebelum pengalihan satu API ERP berisiko rendah. |
| M4 / Tim rilis P1 | Mandor Build, webhook, approval, ACME, dua Gateway, WAL dan notifikasi | T01–T30, 10 KPI, uji kinerja, simulasi restore serta migrasi balik lulus sebelum produksi v1. |

### Definisi selesai

Setiap perubahan memiliki acceptance test, migrasi data bila perlu, bukti otorisasi, telemetri, panduan pemulihan dan release note. CI memeriksa format Rust, lint, unit test, integrasi Linux, SDK drift, build Angular dan alur browser.

> **Rilis pertama**  Demonstrasikan perubahan approval-api yang gagal readiness, lalu perbaiki dan deploy ulang. Operator harus dapat menjelaskan kondisi tiap slot hanya dari Mandor Console.

## 32. Risiko dan keputusan produk

Keputusan di bawah memungkinkan pekerjaan dimulai tanpa menganggap seluruh pilihan teknis sudah disetujui untuk produksi.

| Risiko | Pencegahan dan pemilik |
| --- | --- |
| Kiri berubah atau API tidak lengkap | Runtime mengunci versi, menjalankan pengujian kontrak dan menghentikan upgrade pada ketidakcocokan. Jangan berpindah engine diam-diam. |
| Satu Manager atau satu Gateway | Operasi menguji restore Manager. P1 menambah Gateway dan LB eksternal. Periksa ketahanan LB itu sendiri. |
| Rute usang atau port dialihkan | Jaringan memakai ACK per versi, karantina port dan isolasi Gateway yang dikeluarkan sebelum reuse. |
| Dua pelaksana efek bisnis | Pemilik aplikasi menetapkan duplicateSafe setelah uji. Scheduler menahan assignment berisiko sampai bukti fencing tersedia. |
| Akun deployment terlalu luas | Keamanan memisahkan lingkungan, Mandor Build dan runtime. Tinjau akses berkala dan batasi secret yang terpasang. |
| Ketergantungan UI berubah | Frontend mengunci paket aktual dan menjaga uji SDK, subpath dan tema di CI. |

### Keputusan yang masih perlu dikonfirmasi

1. Infrastruktur menentukan distribusi Linux, arsitektur CPU, CIDR privat, DNS, CA publik dan LB hulu. Pilihan pilot awal adalah VM Linux x86_64 pada jaringan privat Proxmox.
2. Pemilik keamanan menunjuk IdP OIDC, penyimpanan kunci dan penanggung jawab pemulihan sebelum memasang secret nyata. Tetapkan retensi final menurut kebijakan organisasi.
3. Pada M3 sebelum B07, pemilik ERP memvalidasi sampel MIG-02, memilih satu service stateless dan membuktikan kompatibilitas skema, probe, idempotensi serta batas waktu drain sebelum cutover.
4. Tim produk memutuskan setelah pilot apakah perlu Compose parsial, host build tambahan, gateway internal lintas lokasi atau Manager HA. Setiap perluasan membutuhkan kriteria penerimaan terpisah.

> **Rekomendasi**  Tunda workload stateful hingga ada rancangan storage, fencing, replikasi dan pemulihan yang diuji khusus untuk masing-masing jenis data.

## 33. Sumber teknis

Rujukan teknis awal ditinjau 27 Desember 2026. Angka target dan kebijakan operasi merupakan keputusan rancangan Mandor. Tautan repositori library memerlukan akses. Gunakan metadata npm saat menentukan versi paket yang akan dipasang.

1. [Kiri Runtime](https://runkiri.com/releases/) — Rilis dan paket Linux yang menjadi kandidat pengujian.
2. [Kiri untuk Linux](https://runkiri.com/linux/) — Service systemd, socket dan hak akses grup Kiri.
3. [Kiri Containers](https://docs.runkiri.com/kiri-runtime/docker/containers/) — Operasi lifecycle, restart policy dan batas kompatibilitas API.
4. [Kiri Networks and Ports](https://docs.runkiri.com/kiri-runtime/docker/network/) — Jaringan lokal dan perilaku publikasi port.
5. [Cloudflare Pingora](https://github.com/cloudflare/pingora) — Framework proxy Rust dan pilihan backend TLS.
6. [Pingora ProxyHttp](https://docs.rs/pingora/latest/pingora/proxy/trait.ProxyHttp.html) — Tahap pemrosesan HTTP serta pemilihan upstream.
7. [Pingora LoadBalancer](https://docs.rs/pingora-load-balancing/latest/pingora_load_balancing/struct.LoadBalancer.html) — Health check dan discovery melalui layanan latar.
8. [@ojiepermana/angular](https://github.com/ojiepermana/angular-ui/blob/main/packages/angular/package.json) — Manifest dan peer dependency di repositori sumber. Gunakan dist-tag npm untuk menetapkan versi terbit.
9. [PostgreSQL SELECT](https://www.postgresql.org/docs/current/sql-select.html) — Pengambilan row untuk antrean dengan SKIP LOCKED.
10. [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) — Pengelolaan siklus hidup dan rotasi secret.
11. [OWASP TLS](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html) — Konfigurasi transport dan sertifikat.
12. [RFC 8555](https://www.rfc-editor.org/rfc/rfc8555.html) — Protokol ACME beserta validasi domain HTTP-01.
13. [OWASP OAuth 2.0](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html) — PKCE dan perlindungan alur otorisasi.
14. [PostgreSQL PITR](https://www.postgresql.org/docs/current/continuous-archiving.html) — Arsip WAL dan pemulihan ke titik waktu tertentu.
15. [Dokploy Remote Servers](https://docs.dokploy.com/docs/core/remote-servers/validate) — Validasi dependensi untuk server deployment asal.
16. [ShellApp](https://github.com/ojiepermana/angular-ui/blob/main/packages/angular/theme/shell/README.md) — Integrasi layout dan navigasi aplikasi pada paket Angular.
17. [Angular SDK](https://github.com/ojiepermana/angular-ui/blob/main/packages/angular/sdk/README.md) — Konfigurasi generator OpenAPI dari design system.
18. [OWASP CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — Validasi origin dan perlindungan sesi berbasis cookie.
19. [Paket npm @ojiepermana/angular](https://www.npmjs.com/package/@ojiepermana/angular) — metadata publik dan dist-tag untuk instalasi.
20. [Mode static pada library Angular](https://github.com/ojiepermana/angular-ui/blob/main/packages/angular/static/README.md) — kompiler build opsional dan batas penggunaan di browser.
