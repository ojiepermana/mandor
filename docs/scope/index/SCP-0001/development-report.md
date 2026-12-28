# Matriks Kiri SCP-0001

Basis 0250b36, desain dipertahankan. Lab lokal ini menguji guest Linux, tanpa klaim untuk Proxmox atau penerimaan produk T02. VM QEMU 7.2.22, TCG x86_64, CPU max, 2 vCPU, RAM 1536 MiB, disk sementara 6 GiB. QEMU berjalan dalam container arm64 tanpa privileged, mount host atau port publik. Jaringan QEMU dibatasi dengan restrict=on, akses SSH hanya melalui loopback dalam container.

## B01

Pada 28 Desember 2026, jam berikut dalam UTC guest. Debian 12.15 genericcloud, kernel 6.1.0-59-cloud-amd64, systemd, cgroup v2. SHA512 image cocok dengan [daftar Debian](https://cloud.debian.org/images/cloud/bookworm/latest/SHA512SUMS) saat pengunduhan, `13fdbdd402156a8ba32e985c5fdf25288d6be4e0adb24a99ae3201335d0ccc960cdb484dcb9378ed7706cf56f3294bba74a4e81e2def278f3e7881abbd16d368`. SHA256 kiri-lite_0.3.4_amd64.deb cocok dengan [daftar Kiri](https://download.runkiri.com/SHA256SUMS-linux), `f0fa753df65a348c59eee21121c4ca5844a915e56b1891a2a877fe8efb84bcbb`.

Kiri 0.3.4 engine saja, API 1.48 linux/amd64. Unit paket dengan Delegate=yes. Akun Agent satu satunya anggota tambahan grup kiri. Socket eksplisit `/run/kiri/docker.sock` mode 0660 root:kiri, alias Docker dinonaktifkan. Dua namespace guest mewakili Gateway (10.7.41.2) dan jaringan lain (10.7.42.2). Registry TLS di loopback port 5443 menyajikan BusyBox statis Debian dengan endpoint sintetis /health.

| Waktu | Pemeriksaan | Hasil |
| --- | --- | --- |
| Sebelum pull | GET containers/json?all=1 | 0 objek |
| 12:39:53 | POST images/create, GET image berdasarkan digest | Manifest sha256:6d5f4e0c4c28d1ae878018989a23469b2abab1f20183f15ea9bdefc9a988b72d cocok dengan RepoDigests, linux/amd64 |
| 12:40:02 sampai 12:40:10 | Create, start, inspect, list dengan filter label | Satu ID 8ee0f5b6c980, mandor.install=lab, mandor.assignment=one, running, Gateway mendapat 200 di 10.7.41.1:18080 |
| Sebelum stop | Logs, stats, events | HTTP 200, log kosong, stats memuat CPU, memori dan PID, event pull, create dan start terbaca |
| 12:40:24 | Stop, remove, list semua | 204, 204, 0 objek |

Inventaris sebelum dan sesudah cocok. Lanjut B02. Log kosong hanya membuktikan endpoint dapat diakses.

## B02

Objek f339a87137b6, 12:41:06 sampai 12:41:20 UTC. Inspeksi API dan cgroup v2 dari PID utama 939 cocok. Helper Linux sementara dimasukkan ke cgroup objek untuk setiap beban secara terpisah. Proses utama tetap hidup, /health dari Gateway kembali 200.

| Batas | Nilai efektif dan bukti |
| --- | --- |
| CPU 500 mCPU | cpu.max 50000 100000. Selama empat detik sibuk, nr_throttled naik 0 ke 40, throttled_usec dari 0 ke 1992062 |
| Memori 512 MiB | memory.max dan memory.peak 536870912. Alokasi 545 MiB memicu oom_kill 0 ke 1, helper berakhir dengan SIGKILL |
| PID 256 | pids.max 256. Satu proses utama, satu helper dan 254 anak mencapai pids.current 256. Fork ke 257 ditolak EAGAIN (11), pids.events max 0 ke 1. Kembali satu proses sesudah pembersihan |
| Port | Inspect dan ss menunjukkan 10.7.41.1:18080 menuju 8080/tcp. Gateway menerima 200. Tujuan 10.7.42.1:18080 menolak koneksi dari jaringan lain (curl 7) |

## B03

ID e339c6a03de0. Image B01 dengan perintah membaca berkas wajib sebelum menjalankan HTTP. Bind /run/one/required ke /required, RW=false. Tmpfs khusus 1 MiB read only, mode berkas 0400. Kebijakan unless-stopped. Pencatatan sched_process_exec di tracefs guest ikut menyaksikan awal shell dan exec HTTP pada PID yang sama. Hitung PID unik, termasuk shell yang keluar sebelum HTTP. Inventaris API, label, cgroup dari PID dan ss diperiksa langsung. Semua waktu pada 28 Desember 2026 dalam UTC guest.

| Putaran | Waktu cek | PID sebelum → sesudah | Assignment | CPU, MiB, PID maksimum | Bind privat | Probe baru |
| --- | --- | --- | --- | --- | --- | --- |
| Proses 1 | 12:42:17 | 1298 → 1341 | 1 | 500 mCPU, 512, 256 | 10.7.41.1:18080 | 200 200 200 |
| Proses 2 | 12:42:22 | 1341 → 1371 | 1 | 500 mCPU, 512, 256 | 10.7.41.1:18080 | 200 200 200 |
| Proses 3 | 12:42:27 | 1371 → 1402 | 1 | 500 mCPU, 512, 256 | 10.7.41.1:18080 | 200 200 200 |
| Daemon 1 | 12:42:51 | 1402 → 1483 | 1 | 500 mCPU, 512, 256 | 10.7.41.1:18080 | 200 200 200 |
| Daemon 2 | 12:43:08 | 1483 → 1588 | 1 | 500 mCPU, 512, 256 | 10.7.41.1:18080 | 200 200 200 |
| Daemon 3 | 12:43:26 | 1588 → 1716 | 1 | 500 mCPU, 512, 256 | 10.7.41.1:18080 | 200 200 200 |

SIGKILL hanya untuk PID aplikasi setelah verifikasi cgroup. Penghitung restart berturut turut 1, 2, 3. Untuk tiga putaran daemon, systemctl stop kiri diikuti systemctl start kiri. Satu permintaan yang dimulai sebelum stop selesai dengan HTTP 200 saat shutdown. Saat unit sudah inactive (12:42:47, 12:43:04, 12:43:21), PID lama hilang, jumlah koneksi aktif pada port 18080 nol dan sambungan baru ditolak (curl 7). Sesudah tiga probe, nol koneksi menetap. Ketersediaan selama daemon berhenti tidak terbukti. Ini mengukur penghentian teratur, tanpa menyimpulkan perilaku crash daemon.

### Reboot guest

Boot awal fbeb437d. Setiap reboot, systemd mengaktifkan kedua jaringan dan trace kernel sebelum Kiri. Registry lab tidak ikut menyala. Sumber sintetis tetap terputus tanpa salinan berkas. Setelah terbukti berkas hilang, percobaan mount dengan parameter size tidak valid sengaja digagalkan. Klien dari namespace Gateway mencoba probe setiap 250 ms. Tabel mencatat detik sejak boot menurut jam monoton kernel.

| Boot | Jaringan siap | Mount gagal | Mount sah | Exec pertama | Koneksi ditolak sebelum mount | PID | Cek UTC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 76816c14 | 38,208950 | 54,638262 | 59,057483 | 60,037192 | 77 | 639 | 12:44:59 |
| ee2896ee | 29,548896 | 43,160305 | 47,638750 | 48,714352 | 65 | 631 | 12:46:09 |
| b5af3aeb | 47,184253 | 60,186129 | 64,705123 | 65,791753 | 62 | 629 | 12:47:55 |

Pada ketiga boot, inspect sempat mencatat upaya start yang gagal dengan exit 127, PID 0. Trace kernel menunjukkan nol exec aplikasi dan klien tidak pernah tersambung sampai pemulihan. Setelah tmpfs read only siap, POST start oleh Agent mendapat 204. Satu PID aplikasi per boot, masing masing satu assignment, batas 500 mCPU, 512 MiB, 256 PID, bind privat yang sama dan tiga respons 200 baru. Sembilan putaran awal belum memasang filter sumber.

## B04

Pada 12:47:56 UTC, penambahan rute dari 10.7.42.2 menuju 10.7.41.1 melalui 10.7.42.1 membuktikan bind saja **gagal**. Klien luar mendapat 200. Aturan INPUT juga gagal, respons 200 dan penghitung aturan nol. Kedua profil tidak layak. Pull referensi sha256 berisi 64 nol mengembalikan HTTP 200 dengan error manifest unknown pada aliran. Inspect image memberi 404, tidak ada create, inventaris tetap satu. Pemeriksaan wajib membaca aliran error.

Filter raw PREROUTING pada 10.7.41.1 port TCP 18080 menerima sumber 10.7.41.2 melalui vgw dan membuang yang lain. Tiga permintaan Gateway berhasil, tiga percobaan dari 10.7.42.2 ke alamat yang sama timeout (curl 28, enam paket DROP), tiga ke 10.7.42.1 ditolak (curl 7). Profil ini harus diuji ulang dengan aturan aktif sebelum Kiri.

### Profil final dengan filter sebelum Kiri

Unit lab-net.service mengaktifkan trace, veth dan filter. Unit kiri.service mensyaratkan Requires dan After pada lab-net.service serta dua ExecStartPre yang memeriksa aturan PREROUTING dan DROP. Pengukuran diulang dengan ID dan label yang sama. Setiap baris memeriksa satu assignment, satu PID cgroup, CPU 50000/100000, memory.max 536870912, pids.max 256 dan listener privat 10.7.41.1:18080. Setelah tiga probe 200, permintaan Gateway tambahan mendapat 200. Klien 10.7.42.2 dengan rute eksplisit ke IP privat timeout, port pada 10.7.42.1 menolak koneksi. DROP kumulatif kembali nol ketika guest reboot.

| Putaran | UTC | PID pulih | Probe | Gateway | Luar ke privat dan lokal (curl) | DROP kumulatif |
| --- | --- | --- | --- | --- | --- | --- |
| Proses 1 | 12:49:04 | 834 | 200 200 200 | 200 | 28, 7 | 10 |
| Proses 2 | 12:49:11 | 873 | 200 200 200 | 200 | 28, 7 | 12 |
| Proses 3 | 12:49:19 | 911 | 200 200 200 | 200 | 28, 7 | 14 |
| Daemon 1 | 12:49:39 | 991 | 200 200 200 | 200 | 28, 7 | 16 |
| Daemon 2 | 12:49:59 | 1107 | 200 200 200 | 200 | 28, 7 | 18 |
| Daemon 3 | 12:50:18 | 1217 | 200 200 200 | 200 | 28, 7 | 20 |
| Boot 1 | 12:51:25 | 646 | 200 200 200 | 200 | 28, 7 | 2 |
| Boot 2 | 12:52:47 | 639 | 200 200 200 | 200 | 28, 7 | 2 |
| Boot 3 | 12:53:56 | 641 | 200 200 200 | 200 | 28, 7 | 2 |

Waktu berikut dalam detik sejak boot. Dua kolom pertama berasal dari ActiveEnterTimestampMonotonic masing masing unit. Tiga kolom waktu berikutnya memakai trace kernel.

| Boot | lab-net aktif | Kiri aktif | Mount gagal | Mount sah | Exec pertama | Probe tertolak sebelum pulih |
| --- | --- | --- | --- | --- | --- | --- |
| cd6b328c | 28,974507 | 29,662466 | 37,415333 | 42,058578 | 43,215587 | 47 |
| 7a728733 | 37,552582 | 38,039234 | 46,565774 | 51,220226 | 52,255380 | 48 |
| 938ae025 | 30,500719 | 31,041351 | 38,580586 | 43,213887 | 44,334613 | 45 |

Pada ketiga reboot sumber sintetis tidak tersedia dan mount sengaja digagalkan sebelum pemulihan. Nol exec aplikasi sebelum tmpfs sah, nol koneksi berhasil dan nol listener saat berkas absen. Sesudah mode 0400 pada tmpfs read only diverifikasi, POST start mendapat 204 dan dua exec pada PID yang sama menunjukkan satu awal proses. Ketiga penghentian daemon kembali memutus proses lama. Permintaan sebelum stop selesai dengan 200, sedangkan saat inactive koneksi baru gagal.

Verifikasi tambahan setelah boot ketiga menggunakan [check.py](../../../../tests/contract/kiri/check.py) dengan ID lengkap menghasilkan PID 641, 50000/100000, 536870912, 256, tiga 200 dan dua paket DROP.

### Penolakan dan penghentian

Pengulangan digest nol dengan registry profil final mendapati manifest unknown, inspect 404 dan inventaris tetap hanya e339c6a03de0. Klien menahan create setelah error. Uji ini membuktikan penolakan referensi absen, tanpa klaim mengenai manipulasi isi layer. Pada percobaan pencatatan pertama, curl 23 gagal menulis berkas sebagai Agent. Pengulangan memakai pengalihan keluaran oleh pengendali lab tanpa memperluas hak Agent.

Lima crash mulai 12:54:29, pulih pada 12:54:34, 12:54:42, 12:54:49, 12:54:57 dan 12:55:04 dengan PID 779, 817, 856, 893 dan 932. Penghitung restart 1 sampai 5. Setiap putaran tetap satu assignment dan Gateway 200, kedua tujuan klien luar gagal. Stop eksplisit memberi 204. Pada 12:55:15 dan 12:55:21 status exited, PID 0, penghitung 5 dan probe Gateway gagal. Restart unit Kiri mempertahankan exited, PID 0 dan penghitung 5 pada 12:55:27.

## B05

| Profil Kiri Linux 0.3.4 | Keputusan Runtime |
| --- | --- |
| Bind privat saja atau hanya filter INPUT | Incompatible. Klien luar dengan rute berhasil mengakses aplikasi. |
| Debian 12.15 QEMU, filter PREROUTING aktif sebelum Kiri, bind berkas individual wajib dan start terkendali setelah tmpfs sah | Lulus matriks lokal AC-1, AC-2 dan AC-3. Sembilan restart profil final, tiga reboot tanpa start dini, penolakan jaringan dan digest serta stop terverifikasi. |
| Proxmox, versi lain atau perubahan filter, kebijakan restart dan jenis mount | Belum diuji. Ulangi matriks sebelum memberi dukungan. |

Gunakan [prosedur lab](../../../../tests/contract/kiri/README.md). Hentikan integrasi bila filter, limit, bind, identitas, urutan exec atau stop tidak dapat dibuktikan. Siapkan jeda saat menghentikan daemon. Pengujian ini tidak memberikan jaminan kontinuitas saat daemon mati. T02 produk masih memerlukan distribusi berkas resmi pada M2. Data dan kunci lab bersifat sementara.

Leader gpt-6.3-astra medium menulis fixture dan menjalankan pengukuran. Sesi Developer dua arah runtime01 dan evidence01 menelaah bukti tanpa mengubah sumber. Metadata Codex untuk kedua sesi mengonfirmasi gpt-6.2-sol high. Dokumen desain dipertahankan ketika status spec berubah.
