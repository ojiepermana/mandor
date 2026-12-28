# SCP-0059 · Persiapan lab

## B01 · Bukti AC-1

Pada 28 Desember 2026, sesi pengembang dev59lab menjalankan dua putaran pada Docker kiri Linux arm64. [Profil dan hasil](../../../engineering/scp-0059-b01.md) · [Prosedur](../../../../tests/contract/baseline/README.md) · [Agregat](../../../../tests/contract/baseline/evidence.json).

| Pemeriksaan | Hasil |
| --- | --- |
| `python3 tests/contract/baseline/lab.py --save tests/contract/baseline/evidence.json` | Keluar 0. Durasi 300001 dan 300002 ms. Masing-masing 950 respons 200, 50 respons 503 terkontrol dan 30 probe 200. |
| Audit terpisah | Leader mencocokkan identitas image, jadwal tanpa tumpang tindih, latensi, permintaan dan respons dengan dua penghitung layanan. Masing-masing jaringan internal memiliki tiga anggota, penyimpanan tmpfs dan tidak ada port terbit. |
| Tinjauan teknis | audit59lab meninjau sumber Sol secara terpisah dengan rute Astra. Pemeriksaan endpoint, pembersihan saat interupsi dan pembacaan skrip sekali ditambahkan setelah pengukuran dimulai. Tinjauan ulang menyetujui AC-1. |

Kedua putaran menggunakan skrip HTTP dan generator yang sama. Pada putaran kedua, Node memperingatkan sekali tentang sisa waktu tunggu negatif yang dibulatkan menjadi 1 ms. Tidak ada respons di luar jendela atau hilang. Skrip pengendali versi akhir diuji singkat secara terpisah. Dua putaran penuh menggunakan pengendali awal sebagaimana dicatat dalam prosedur.

Pemeriksaan teknis ini tidak menutup tahap GA, membuktikan manfaat 10× atau memvalidasi trafik ERP.

Sesi penguji smoke59lab menjalankan `python3 -B tests/contract/baseline/test_lab.py` (4/4) dan `python3 -B tests/contract/baseline/lab.py --smoke` (6.001 ms). Keduanya keluar 0. Sebanyak 20 respons sintetis dan dua probe cocok, termasuk satu 503. Tidak ada kontainer, jaringan atau volume berlabel lab yang tertinggal.

## B02 · Persiapan selesai, pengesahan tertunda

B01 terintegrasi pada `dd49d53`. [Protokol](../../../engineering/scp-0059-b02.md) dan [alat lokal](../../../../tests/contract/baseline/session/README.md) siap ditinjau. Empat pasangan tersamar dan kunci penilaian disiapkan oleh agen pendamping sebagai draf privat di luar repo. Draf ini belum dinilai setara atau disahkan QA manusia.

| Pemeriksaan teknis | Hasil pada contoh terpisah |
| --- | --- |
| Tinjauan statis audit59session | Sumber alat ditulis sesi Sol dan ditinjau sesi Astra. Penguncian proses, penahanan saat penulisan gagal, pemulihan waktu monoton dan batas akses peserta diperiksa ulang. Tidak ada temuan utama tersisa. |
| `python3 -B tests/contract/baseline/session/test_session.py` | 12/12 lulus, keluar 0. Sesi penguji smoke59session juga memeriksa sisa 1 ms sebelum tenggat dan timeout pada atau setelah 300.000 ms saat pemulihan. |
| `node --check tests/contract/baseline/session/app.js` | Keluar 0. |
| Peramban pada `--demo` | Perubahan versi di tengah uji mengunci sesi. Pada versi tetap, tiga alat menampilkan bukti contoh, muat ulang mempertahankan waktu, identifikasi tersimpan dan pengiriman kembali ke jeda antarkasus. Sesudahnya perbaikan jam lintas restart diuji otomatis. |

## Titik lanjut terbatas

Pada paket peserta, `qa.py --check` memeriksa struktur dan `qa.py --status` melaporkan nol percobaan serta belum ada pengesahan. Halaman petunjuk di [loopback](http://127.0.0.1:59059/) terverifikasi terkunci tanpa timer. Sesi macOS ini memakai layanan sementara `local.mandor.scp0059.operator`. Untuk menghentikannya setelah sesi, gunakan `launchctl remove local.mandor.scp0059.operator`. Jika layanan tidak aktif, jalankan `python3 -B tests/contract/baseline/session/server.py` dari akar repo.

QA independen harus mengendalikan akun lab dan penyimpanan privat. Hak akses berkas saja tidak memisahkan dua orang pada akun yang sama. Sebelum pengesahan, pastikan peserta hanya dapat memakai peramban dan belum melihat materi penilaian. Ikuti prosedur QA pada panduan alat. Setelah pengesahan yang sah dan pemeriksaan kesiapan, OP-01 sendiri memulai setiap kasus. Catat hasil pengukuran secara privat dan bagikan hanya rekap tersanitasi. B03, M0b serta gerbang GA tetap tertahan.
