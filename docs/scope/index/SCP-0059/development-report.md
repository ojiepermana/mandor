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

## Riwayat B02 v1 · Persiapan pada 5edb731

B01 terintegrasi pada `dd49d53`. [Protokol](../../../engineering/scp-0059-b02.md) dan [alat lokal](../../../../tests/contract/baseline/session/README.md) siap ditinjau. Empat pasangan tersamar dan kunci penilaian disiapkan oleh agen pendamping sebagai draf privat di luar repo. Draf ini belum dinilai setara atau disahkan QA manusia.

| Pemeriksaan teknis | Hasil pada contoh terpisah |
| --- | --- |
| Tinjauan statis audit59session | Sumber alat ditulis sesi Sol dan ditinjau sesi Astra. Penguncian proses, penahanan saat penulisan gagal, pemulihan waktu monoton dan batas akses peserta diperiksa ulang. Tidak ada temuan utama tersisa. |
| `python3 -B tests/contract/baseline/session/test_session.py` | 12/12 lulus, keluar 0. Sesi penguji smoke59session juga memeriksa sisa 1 ms sebelum tenggat dan timeout pada atau setelah 300.000 ms saat pemulihan. |
| `node --check tests/contract/baseline/session/app.js` | Keluar 0. |
| Peramban pada `--demo` | Perubahan versi di tengah uji mengunci sesi. Pada versi tetap, tiga alat menampilkan bukti contoh, muat ulang mempertahankan waktu, identifikasi tersimpan dan pengiriman kembali ke jeda antarkasus. Sesudahnya perbaikan jam lintas restart diuji otomatis. |

## Riwayat sebelum perubahan kebijakan QA

Pada paket peserta, `qa.py --check` memeriksa struktur dan `qa.py --status` melaporkan nol percobaan serta belum ada pengesahan. Halaman petunjuk di [loopback](http://127.0.0.1:59059/) terverifikasi terkunci tanpa timer. Sesi macOS ini memakai layanan sementara `local.mandor.scp0059.operator`. Untuk menghentikannya setelah sesi, gunakan `launchctl remove local.mandor.scp0059.operator`. Jika layanan tidak aktif, jalankan `python3 -B tests/contract/baseline/session/server.py` dari akar repo.

QA independen harus mengendalikan akun lab dan penyimpanan privat. Hak akses berkas saja tidak memisahkan dua orang pada akun yang sama. Sebelum pengesahan, pastikan peserta hanya dapat memakai peramban dan belum melihat materi penilaian. Ikuti prosedur QA pada panduan alat. Setelah pengesahan yang sah dan pemeriksaan kesiapan, OP-01 sendiri memulai setiap kasus. Catat hasil pengukuran secara privat dan bagikan hanya rekap tersanitasi. B03, M0b serta gerbang GA tetap tertahan.

## B02 v2 · Bukti AC-2

Pada 2026-12-30T07:21:00.475993+00:00, AI-01 (sesi QA AI qa59ai, terpisah dari penyusun materi dan pengembang) membekukan [protokol v2](../../../engineering/scp-0059-b02.md) dan paket lokal setelah meninjau kesetaraan empat pasangan, kecukupan bukti, kunci terpisah, rubrik dan tenggat 300 detik per kasus. Pemeriksaan di atas kertas mencakup 16 kombinasi dari empat pasangan, dua urutan alat dan dua penempatan varian. Rubrik, tenggat dan kebutuhan bukti tetap sama. Keputusan dan sidik disimpan privat. Kesetaraan merupakan penilaian sebelum pengukuran. Belum ada bukti kesetaraan waktu dari peserta.

- dev59ai memperbarui [alat](../../../../tests/contract/baseline/session/README.md). verify59ai meninjau perubahan secara terpisah. Panduan lama yang ditemukan saat tinjauan telah disesuaikan.
- `python3 -B tests/contract/baseline/session/test_session.py` dan `node --check tests/contract/baseline/session/app.js` keluar 0 dengan 17 tes lulus. Uji mencakup izin eksplorasi, penolakan bukti tidak sah, perubahan paket dan pencatatan waktu. Permintaan mulai hanya diuji pada demo sementara.
- Sesudah pembekuan, pemeriksaan privat cocok. Layanan lokal dimulai ulang. GET / menghasilkan 200, operasi open menghasilkan ready dan status menunjukkan nol percobaan. Akses lokal bergantung pada kepercayaan terhadap pengguna akun lab.
- B03 menunggu OP-01 memulai sendiri di [halaman petunjuk](http://127.0.0.1:59059/). Setelah sesi, QA AI menilai secara privat. Tahan M0b dan GA. Pembekuan hanya berlaku untuk eksplorasi M0/M0b. Setiap T29 memerlukan QA manusia independen dan pasangan baru. Belum ada klaim 10×.

## B03 · Rekonsiliasi 30 Desember 2026

OP-01 melaporkan sesi selesai. Pada 14.48–14.49 WIB, Leader dan sesi QA AI terpisah memeriksa instans lokal pada `a9346a2` secara baca saja. Pemeriksaan integritas privat lulus. `qa.py --status` menunjukkan pembekuan sah dan nol percobaan tercatat. Register tidak ditemukan. Angka ini tidak menentukan apa yang terjadi di lingkungan lain.

Layanan asli berjalan sekali sejak 14.21 WIB. Akun, jalur program, kunci proses dan aset halaman cocok dengan instans lab. Waktu perubahan direktori paket mendahului proses tersebut. Pemeriksaan lokasi khusus tugas dan direktori sementara standar pada akun aktif tidak menemukan register alternatif atau demo yang tersisa. [Server](../../../../tests/contract/baseline/session/server.py) menyimpan register sebelum menyajikan gejala. [Peramban](../../../../tests/contract/baseline/session/app.js) hanya menyimpan ID klien di penyimpanan sesi. Penyebab selisih belum diketahui.

**Keputusan QA AI untuk AC-3 adalah tahan.** Durasi, hasil dan median belum dapat dinilai. Pertahankan tab asal, layanan dan bukti privat. Cocokkan perangkat, akun lab, alamat lokal, perkiraan waktu dan penanda selesai empat kasus tanpa tangkapan layar atau jawaban. QA memeriksa [status dan integritas](../../../../tests/contract/baseline/session/README.md) di lingkungan asal sebelum menilai register lengkap. Jika bukti tidak dapat dipulihkan dan paparan mungkin terjadi, QA harus memutuskan pengulangan dengan varian baru sesuai [protokol](../../../engineering/scp-0059-b02.md). Jangan menjalankan ulang paket lama.

## B03 R2 · Persiapan pengulangan

OP-01 mengonfirmasi alamat, komputer dan pesan akhir sesi awal. Saat diperiksa kembali pada `c2cd42e`, proses asli masih memegang kunci layanan. Operasi `open` menunjukkan `ready`, urutan 0 dan 0 kasus selesai. Tidak ada register pada lokasi alternatif terkait atau berkas sementara yang dapat dipulihkan. QA AI memutuskan **ulang**. Penyebab selisih belum diketahui. Layanan lama dihentikan dan paket lama tetap utuh saat diperiksa dengan alat dari revisi tersebut. Catat kemungkinan efek belajar dan sesi awal yang tidak dapat dinilai dalam interpretasi hasil.

Pada 2026-12-30T08:33:04.201636+00:00, AI-02 (qa59repeat) membekukan empat pasangan baru setelah peninjauan privat terpisah dari penyusun materials59repeat dan pengembang dev59repeat. [Protokol v2](../../../engineering/scp-0059-b02.md), rubrik dan tenggat 300 detik tetap berlaku. QA memeriksa kebaruan delapan varian dan 16 kombinasi urutan alat serta penempatan varian di atas kertas. Pengesahan terbatas pada eksplorasi M0/M0b.

- verify59repeat meninjau alat. Demo dibedakan dari R2 melalui label, port dan awalan kode.
- `python3 -B tests/contract/baseline/session/test_session.py` lulus 21 tes. Uji HTTP memakai data netral untuk empat pengiriman, mulai ulang, pemulihan tiap salinan yang hilang dan penolakan saat salinan berbeda atau rusak. `node --check tests/contract/baseline/session/app.js` lulus. Chromium pada lebar 390 piksel menyelesaikan empat contoh dan menampilkan kode yang sama setelah muat ulang.
- [R2](http://127.0.0.1:59060/) pada mesin lab merespons HTTP 200 dan siap dengan nol percobaan saat diperiksa. OP-01 sendiri memilih mulai. Bagikan hanya kode selesai kepada koordinator. Jika kode tidak muncul, pertahankan tab dan laporkan gangguan tanpa isi kasus.
- Kode mencocokkan catatan akhir dan tidak membuktikan identitas peserta. Kedua salinan berada pada mesin yang sama. Kerusakan perangkat atau hilangnya kedua salinan sekaligus tetap berisiko. Jika bukti tidak cocok, tahan penilaian dan ikuti [prosedur pemulihan](../../../../tests/contract/baseline/session/README.md). AC-3 dan gerbang GA masih terbuka.

## B03 R2 · Rekonsiliasi 30 Desember 2026

OP-01 melaporkan sesi selesai. Pada 17.01–17.02 WIB, Leader dan QA AI independen memeriksa instans lab di `c92cc31` secara baca saja. Pemeriksaan integritas paket lulus. Register utama, direktori pemulihan dan register kedua tidak ditemukan. Lokasi alternatif terkait pada akun lab serta berkas sementara yang diperiksa tidak menyediakan salinan. Proses asli masih berjalan sejak 15.33 WIB, memegang port dan kunci yang sesuai. Aset halaman cocok dengan revisi tersebut. Operasi `open` menunjukkan status siap, urutan nol dan nol kasus selesai. Pemeriksaan status juga tidak menghasilkan kode akhir.

[Server](../../../../tests/contract/baseline/session/server.py) menyimpan kedua salinan sejak awal kasus pertama dan memeriksanya kembali sebelum memberikan kode akhir. Kode hanya dapat dicocokkan dengan register yang tersedia. Penyebab perbedaan dengan laporan peserta belum diketahui. Jangan menyimpulkan durasi atau nilai peserta dari penghitung nol.

**Keputusan QA AI adalah tahan.** Pertahankan tab, layanan dan paket. Jangan memuat ulang, menekan mulai atau menjalankan pemulihan. Cocokkan secara privat lingkungan peramban, alamat dan port, label sesi, waktu selesai dan kode lengkap bila tersedia. Jika ditemukan satu salinan yang sah, pertahankan sumber dan minta QA memeriksa [syarat pemulihan](../../../../tests/contract/baseline/session/README.md) sebelum tindakan apa pun. Penilaian memerlukan register yang utuh dan cocok dengan paket beku.
