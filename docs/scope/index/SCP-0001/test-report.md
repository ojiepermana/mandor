# Pengujian independen SCP-0001

Sesi test01, gpt-6.2-sol medium menurut metadata Codex, menggunakan sumber 6ea4cb4. Kedua skrip identik dengan eafb3e4 yang ditinjau. Pengujian mengulang gangguan pada guest yang sama dengan pengembangan. Tidak ada instalasi baru atau pengukuran ulang tekanan resource B02. [Bukti B01 dan B02](development-report.md#b01) berasal dari putaran pengembangan.

| Sumber | SHA256 |
| --- | --- |
| check.py | 19ae1771074c26b14285d656403e960c53e5f24faae3ecee3fc8bdbf98ed9a6d |
| registry.py | 3dba61bc4d74666008e3d35e4640669f2f0c0e5ead3d08e1ad2f2e9e3f35f9ac |

## Jalannya pengujian

Semua waktu UTC pada 28 Desember 2026. Pengendali sementara menjalankan [prosedur lab](../../../../tests/contract/kiri/README.md) dan [pelengkap](review-report.md#pelengkap-prosedur-untuk-mengulang-pengukuran). Nama perintah berikut merujuk pada sesi lab sementara.

- Guest 938ae025. Container yang sebelumnya dihentikan tetap berhenti hingga start eksplisit dengan HTTP 204. PID 1098, penghitung restart 0 dan DROP 18 pada 13:01:57.
- Perintah bash process dan bash daemon keluar 0. Saat unit inactive pada 13:02:35, 13:02:55 dan 13:03:15, PID lama hilang. Nol koneksi pada port layanan, permintaan lama selesai dengan 200, probe baru gagal dengan curl 7.
- Percobaan pertama bash suite keluar 1 pada boot 45eda980. SSH putus sesudah simulasi mount gagal. Proses QEMU berhenti dan memory.events pada pembungkus mencatat oom_kill 1. Putaran tanpa hasil pemulihan tidak dihitung. Pada 13:05:13 QEMU kembali menyala dengan disk yang sama dan batas cache translasi TCG 96 MiB, tanpa mengubah RAM guest atau profil aplikasi.
- Boot 7b421bbc memulihkan kondisi awal pada 13:06:10, PID 642 dan tiga 200. Boot ini juga dikecualikan. Pengulangan bash suite keluar 0 dengan tiga reboot guest lengkap.

## Sembilan putaran

Leader memeriksa ulang catatan hasil. Setiap baris menunjukkan satu assignment e339c6a03de0 dan satu PID dalam cgroup. Batas CPU 50000/100000, memori 536870912 dan PID 256 tetap sesuai. Listener privat 10.7.41.1:18080 menghasilkan tiga 200 berturut turut dan 200 dari Gateway. Klien luar mendapat curl 28 pada jalur yang dirutekan dan curl 7 pada 10.7.42.1. Penghitung DROP direset pada setiap boot.

| Putaran | UTC | PID pulih | RestartCount | DROP |
| --- | --- | --- | --- | --- |
| Proses 1 | 13:02:04 | 1156 | 1 | 20 |
| Proses 2 | 13:02:12 | 1201 | 2 | 22 |
| Proses 3 | 13:02:20 | 1239 | 3 | 24 |
| Daemon 1 | 13:02:39 | 1320 | 3 | 26 |
| Daemon 2 | 13:02:59 | 1430 | 3 | 28 |
| Daemon 3 | 13:03:20 | 1540 | 3 | 30 |
| Boot 1 | 13:07:28 | 643 | 0 | 2 |
| Boot 2 | 13:08:39 | 642 | 0 | 2 |
| Boot 3 | 13:09:52 | 642 | 0 | 2 |

Waktu dalam detik sejak boot. Dua kolom aktivasi berasal dari systemd dan tiga waktu berikut dari trace kernel. Kolom terakhir memakai hitungan ketika pemeriksaan mount gagal selesai.

| Boot | Filter aktif | Kiri aktif | Mount gagal | Mount sah | Exec pertama | Probe ditolak |
| --- | --- | --- | --- | --- | --- | --- |
| 6858dccb | 31.289217 | 32.022429 | 42.075848 | 47.294932 | 49.237580 | 52 |
| 6320667c | 31.374367 | 32.225577 | 41.655349 | 46.90617 | 48.655849 | 52 |
| 27d68a7a | 31.307322 | 32.237343 | 42.007017 | 47.30057 | 49.154712 | 52 |

Selama sumber absen dan saat simulasi mount gagal, PID 0 dan exit 127, tanpa exec BusyBox dan tanpa koneksi sukses. Setelah pemulihan tmpfs read only mode berkas 0400, start memberi 204 dan trace menunjukkan dua exec dengan PID sama. PID 642 dipakai lagi pada boot berbeda. Tidak ada duplikasi dalam satu boot.

## Digest, crash dan stop

Perintah bash last keluar 0. check.py mengonfirmasi PID 642, batas cgroup, bind, label, tiga 200 dan kenaikan dua paket DROP. Digest nol menghasilkan manifest unknown dan inspect 404. Klien tidak mengirim create dan hanya ID yang sama tersisa.

| UTC | PID | RestartCount | DROP |
| --- | --- | --- | --- |
| 13:10:25 | 750 | 1 | 6 |
| 13:10:33 | 789 | 2 | 8 |
| 13:10:41 | 835 | 3 | 10 |
| 13:10:49 | 873 | 4 | 12 |
| 13:10:57 | 911 | 5 | 14 |

Rangkaian dimulai pukul 13:10:21. Setiap putaran memberi tiga 200 dan Gateway 200, sementara klien luar mendapat curl 28 dan 7. Stop menghasilkan 204. Pada 13:11:10 dan 13:11:16 status exited, PID nol, penghitung lima dan probe Gateway gagal dengan curl 7. Setelah restart unit Kiri, inspect 13:11:23 tetap exited, PID nol dan penghitung lima. Leader memverifikasi kondisi ini kembali, menghapus objek lab dengan hasil 204 lalu mengonfirmasi inventaris kosong pada 13:11:43.

**Hasil** AC-1, AC-2 dan AC-3 lulus untuk profil lokal dengan filter sebelum Kiri. Proxmox dan T02 produk belum diuji.
