# B01 · Pengukuran HTTP sintetis

Profil **B01-v1** untuk [AC-1](../../../docs/specs/_root/0011-baseline-diagnosis.md).
Lihat [rekap dua putaran](evidence.json) dan [formulir B01](../../../docs/engineering/scp-0059-b01.md).

## Menjalankan dari akar repositori

Siapkan Python 3.9+, Docker CLI dan konteks lokal `kiri` Linux arm64.
Sebelum menghubungi engine, skrip memeriksa metadata konteks dan mengharuskan
socket Unix `~/.kiri/run/docker.sock`. Semua operasi engine mengarah langsung
ke socket tersebut. Skrip HTTP dan generator dibaca sekali untuk kedua putaran.
Kedua image harus sudah tersedia di engine. Cocokkan ID image dengan
`images` di rekap untuk mengulang profil persis. Skrip memilih ID lokal
satu kali di awal dan memakai ID tersebut di kedua putaran tanpa pull.

```sh
python3 -B tests/contract/baseline/test_lab.py
python3 tests/contract/baseline/lab.py --smoke
python3 tests/contract/baseline/lab.py
```

Uji cepat memakai **B01-smoke** selama enam detik, 20 permintaan sintetis
termasuk satu 503 serta dua probe. Jalankan perintah terakhir untuk dua putaran
berturut-turut selama lima menit per putaran. Tambahkan `--save /tmp/b01-ulang.json`
untuk menyimpan rekap baru setelah kedua putaran lulus dan lab berhenti.
Skrip menolak tujuan yang sudah ada. Durasi penyiapan dan penghentian berada
di luar jendela ukur.

Perintah pertama menjalankan uji luring isolasi dan pembersihan.
Hentikan lab dengan Ctrl+C. Blok `finally` mencocokkan ID yang dikembalikan
Docker dengan inventaris berlabel unik milik putaran. Skrip tetap mengupayakan
seluruh pembersihan bila satu operasi gagal, lalu melaporkan kegagalan.
Jika proses mati paksa,
cari nama jaringan unik berawalan `mandor-b01-` dari keluaran berikut.

```sh
docker --host "unix://$HOME/.kiri/run/docker.sock" network ls --filter label=mandor.b01
docker --host "unix://$HOME/.kiri/run/docker.sock" ps -a --filter label=mandor.b01
```

Cocokkan label `mandor.b01` dengan nama jaringan putaran yang terputus.
Gunakan `docker --host "unix://$HOME/.kiri/run/docker.sock" rm -f ID` hanya untuk ID kontainer dengan
label putaran tersebut, lalu `docker --host "unix://$HOME/.kiri/run/docker.sock" network rm ID_JARINGAN`.

## Profil dan isolasi

Setiap putaran membuat bridge internal IPv4 baru dengan tiga peran Linux
arm64. Setiap kontainer mendapat batas 0,5 CPU, RAM 256 MiB dan 64 PID.
Rootfs hanya baca, tanpa kapabilitas Linux tambahan, port publik, volume
persisten, bind host atau socket Docker. Tiap peran memiliki tmpfs 8 MiB
di `/tmp` serta tmpfs terpisah di `/var/lib/postgresql`. Skrip masuk
melalui stdin. Semua data awal dibentuk ulang dari SQL tetap.

| Peran | Versi dan penyimpanan | Fungsi |
| --- | --- | --- |
| `dummy` | PostgreSQL 19.0 Alpine, tmpfs data 256 MiB | 16 baris dummy, delapan disetujui. Akses TCP lab hanya untuk peran baca `reader` pada jaringan yang sama. |
| `approval-api` | HTTP/1.1 v1, BusyBox nc dan psql dari image PostgreSQL yang sama, tmpfs data 16 MiB | Setiap GET bisnis menghitung ulang delapan persetujuan di PostgreSQL. Tanpa sesi, penulisan bisnis atau keadaan lintas permintaan. |
| `generator` | Node.js 26.10.0, tmpfs data 16 MiB | Jadwal deterministik, tanpa benih acak. Satu koneksi baru per GET, timeout 2 detik, tanpa pengulangan otomatis. |

Sebelum memulai dan sesudah generator keluar, skrip memeriksa konfigurasi
ketiga kontainer dan anggota bridge. Hanya kontainer aktif milik putaran
tersebut yang boleh terhubung. Kode hanya menghubungi alias layanan lab
serta socket lokal PostgreSQL. Dengan sumber tunggal generator sintetis,
**1.000 permintaan sintetis menghasilkan nol permintaan pengguna nyata**.
Nilai `realRequests` mengikuti asal trafik dan isolasi yang diperiksa.
Pemeriksaan mencakup konfigurasi di kedua batas jendela, tanpa penyadapan paket.

## Membaca bukti

Pengukuran awal memakai `docker --context kiri` lokal serta membaca skrip
per putaran. ID objek yang dikembalikan Docker digunakan untuk penghentian.
Versi pengulang menambahkan pemeriksaan socket dan penggunaan endpoint tetap,
pembacaan satu kali kedua skrip serta pembersihan berdasarkan label bila
operasi terputus. Profil, generator, layanan dan cara menghitung tetap sama.

- `startUtc` adalah awal jendela. Jam monoton menentukan jadwal dan batas
  300.000 ms. `elapsedMs` mencatat waktu aktual hingga generator selesai
  menunggu batas, dibulatkan ke milidetik terdekat.
- `synthetic` memuat 1.000 GET `/v1/approval` setiap 300 ms mulai dari
  t=0. Setiap permintaan ke-20 memakai `?fault=1` untuk menyuntikkan
  HTTP 503 setelah kueri berhasil. Harapan per putaran 950 × 200 dan 50 × 503.
- `probes` memuat 30 GET `/health` sejak t=150 ms setiap 10 detik.
  Semua harus menghasilkan 200. Probe mengukur liveness HTTP secara terpisah.
- `service.counts` dan `service.sent` menghitung penanda di sisi layanan
  sebelum dan sesudah menulis respons. S berarti sintetis 200, F sintetis
  503 dan P probe 200. Kegagalan kueri (E, 500) atau rute asing (X, 404)
  menggagalkan putaran. Penanda sementara hanya berada di tmpfs.
- Bandingkan `requests`, `responses`, `http200` dan `http5xx` di klien
  terhadap kedua penghitung layanan untuk setiap kelompok. Selisih,
  kegagalan transport (`errors`), respons hilang atau selesai melewati
  batas (`late`) menggagalkan putaran. Hanya rekap agregat disimpan.
- `latencyMs` mengukur dari sebelum GET hingga akhir respons, termasuk
  DNS dan pembukaan koneksi. p50 dan p95 memakai peringkat terdekat ke
  atas, termasuk respons 503. Latensi dapat berubah karena penjadwalan VM.

Hasil menguji keterulangan profil sintetis. Kecukupan trafik ERP menunggu
SCP-0041 B06. Perbandingan diagnosis 10× memerlukan pengukuran manusia.
