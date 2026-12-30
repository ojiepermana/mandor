# Pembanding lokal R2 untuk sesi M0

Ikuti [protokol B02](../../../../docs/engineering/scp-0059-b02.md). Alat ini khusus eksplorasi M0 dan M0b dengan pemeriksaan privat oleh sesi QA AI independen. Sebelum T29, QA manusia independen wajib mengesahkan pasangan baru di luar alat ini. Pembekuan eksplorasi tidak berlaku untuk penerimaan atau klaim 10×.

Gunakan Python 3.9+ pada macOS atau Linux dan peramban modern. Jalankan semua perintah dari akar repositori sebagai pemilik paket. Periksa jam komputer dan gunakan mesin lab satu pengguna. Pengelola lab membatasi akses ke terminal dan penyimpanan privat. Peserta hanya mendapat halaman peramban.

## Pemeriksaan teknis terpisah

Jalankan tes dan latihan ini sebelum membuka layanan sesi. Keduanya membuat paket contoh netral di direktori sementara. Latihan memakai port loopback acak dan direktori sementara yang menampung paket serta kedua salinan register.

```sh
python3 -B tests/contract/baseline/session/test_session.py
python3 -B tests/contract/baseline/session/test_session.py --demo
```

QA membuka alamat yang dicetak terminal latihan di jendela privat baru. Pastikan tajuk bertuliskan **LATIHAN**. Periksa navigasi keyboard, tampilan sempit, pencatatan dan pemuatan ulang. Kode akhir latihan berawalan `LATIHAN-`. Tutup tab, hentikan latihan dengan Ctrl+C lalu tutup jendela privat. Peserta hanya hadir saat sesi mandiri.

## Persiapan terbatas untuk QA

Simpan paket di `~/.local/share/mandor-scp0059-r2` di luar Git dan folder sinkronisasi. Gunakan direktori milik akun QA dengan mode `0700` serta berkas reguler `0600` tanpa tautan. Pertahankan paket terdahulu secara terpisah. Siapkan empat kasus baru beserta pasangan baru sesuai protokol v2. Alat membuat direktori pemulihan privat `~/.local/share/mandor-scp0059-r2-recovery` saat kasus pertama dimulai. Pastikan direktori tersebut belum ada sebelum pembekuan. Isi masukan berikut disiapkan secara privat.

- `cases/01.json` hingga `04.json` menurut urutan yang dibekukan dan `private-pairs/01.json` hingga `04.json` untuk pasangan cadangan. Tiap kaset memuat teks `symptom`, `dokploy`, `logs` serta larik `http` berisi pasangan teks `path` dan `response`. Setiap jalur GET harus unik dan relatif terhadap akar. Permintaan hanya memilih rekaman lokal.
- `key.json` berisi kunci penilaian serta peta ID kasus, jenis, varian dan pasangan. Hanya QA yang membaca kunci. Jaga materi ini, pengesahan dan register tetap di penyimpanan terbatas. Jangan mencetak isi, membagikan tangkapan layar, menyalin ke percakapan atau mengindeksnya.

```sh
python3 -B tests/contract/baseline/session/qa.py --check
python3 -B tests/contract/baseline/session/qa.py --status
```

`--check` memeriksa struktur seluruh paket dan menampilkan sidik privat tanpa membekukannya. Jaga sidik tetap di terminal QA. `--status` membaca jumlah dimulai, dikirim, melewati tenggat dan mengalami interupsi. Nilai `approved` menyatakan kecocokan catatan pembekuan eksplorasi lokal. Sebelum pembekuan nilai ini `false`.

Hanya sesi QA AI baru yang terpisah dari pembuat dan peserta boleh membekukan paket. Simpan waktu tunggu dan bukti independensi secara terpisah. Catat sidik dari `--check` sebelum [pemeriksaan protokol](../../../../docs/engineering/scp-0059-b02.md#pemeriksaan-sebelum-pengesahan). Tinjau sendiri alat, ketepatan kunci, kesetaraan setiap pasangan, penyamaran, rubrik dan tenggat secara privat. Bila perlu revisi, tahan pembekuan dan ulangi peninjauan pada versi baru. Periksa kembali kecocokan sidik sesudah peninjauan.

Jika Anda memutuskan paket layak, masukkan sidik versi yang Anda tinjau ke variabel lokal `SIDIK_DITINJAU` dan ganti `AI-01` dengan ID samaran pemeriksa berupa `AI-` dan dua angka. Pernyataan berikut mencatat keputusan eksplisit untuk eksplorasi. Jangan menghubungkan hasil pemeriksaan otomatis ke perintah pembekuan.

```sh
python3 -B tests/contract/baseline/session/qa.py --freeze --reviewer AI-01 \
  --fingerprint "${SIDIK_DITINJAU}" --attest REVIEW_INDEPENDEN_TEKNIS_KESETARAAN_RUBRIK_M0_M0B
python3 -B tests/contract/baseline/session/qa.py --check
```

Catatan `approval.json` memuat jenis keputusan AI, cakupan M0/M0b, pernyataan, waktu UTC dan ID samaran. Sidik SHA256 mencakup peserta, tenggat, protokol, alat, kaset, pasangan, kunci dan metadata lokal. CLI menolak sidik yang berubah, label manusia, cakupan penerimaan dan pembekuan ulang. ID samaran menyatakan peran. Koordinator memeriksa independensi sesi lewat bukti penugasan terpisah.

Alat ini mengandalkan izin akun lokal dan kepatuhan peserta selama sesi mandiri. Orang dengan akses akun yang sama dapat membaca atau mengubah data. Peserta hanya menggunakan satu tab peramban privat tanpa ekstensi, berbagi layar, penyimpanan formulir, bantuan penulisan daring atau sinkronisasi. Jangan membuka terminal atau alat pengembang untuk peserta.

## Membuka dan memulihkan sesi

```sh
python3 -B tests/contract/baseline/session/server.py
```

Buka [petunjuk](http://127.0.0.1:59060/) pada mesin yang sama. Pastikan alamat berakhir dengan port 59060 dan tajuk bertuliskan **Lab operator R2**. Tutup tab sesi terdahulu. Halaman terkunci sampai ada pembekuan yang cocok. Muat ulang halaman sesudah pembekuan. Pengelola memeriksa jam sebelum sesi. OP-01 memastikan kesiapan sendiri sebelum setiap kasus. Membuka petunjuk belum menjalankan waktu. Hanya OP-01 yang menekan tombol mulai untuk setiap kasus. Di antara kasus, pengelola dapat mencatat jeda secara terpisah. Gunakan Ctrl+C untuk menghentikan layanan.

- Sesudah empat kasus berakhir, catat dan sampaikan hanya kode selesai berawalan `R2-` kepada koordinator. Jika kode tidak muncul, hentikan sesi dan laporkan gangguan. Koordinator mencocokkannya dengan `completion_code` dari `qa.py --status` dan memeriksa jumlah dikirim serta melewati tenggat. Kode mencocokkan register lokal, termasuk kasus yang melewati tenggat. QA menilai validitas secara terpisah.
- Saat menjalani sesi sendiri, OP-01 mencatat waktu gangguan, perubahan jam, bantuan, SSH atau perpindahan tab di luar halaman dengan kode samaran tanpa isi kasus. Jika koneksi putus, muat ulang tab semula. Waktu tetap berjalan. Jika tab hilang atau layanan berhenti, tahan sesi dan beri tahu koordinator dengan jenis serta waktu gangguan saja. Jangan membuka terminal atau memulai kasus baru.
- Pengelola memeriksa `qa.py --status` dan menjalankan lagi perintah server yang sama jika proses berhenti. Bila tab hilang, setelah akses dipastikan hanya OP-01 yang mengambil alih sesi aktif. Hanya satu klien memiliki kendali. Catatan yang belum dikirim dapat hilang saat pemuatan ulang. QA AI menilai dampak gangguan sesudah sesi. Tahan penilaian jika bukti diragukan.
- Jika penyimpanan gagal, layanan memblokir permintaan sesi. Hentikan layanan dan laporkan kegagalan kepada QA. QA memeriksa ruang, izin, register dan salinan pemulihan. Tahan sesi serta penilaian bila bukti diragukan.
- Jika paket berubah atau pengesahan gagal, tahan sesi. Pertahankan semua berkas dan minta QA meninjau versi lama serta menetapkan tindak lanjut sesuai protokol. Perintah pengesahan menolak penggantian bukti atau register yang telah ada.
- Pengelola lab mencatat gangguan, bantuan dan SSH yang terjadi di luar halaman secara privat. Tutup jendela privat sesudah sesi. Sesudah B03, sesi QA AI independen menilai register dan catatan tambahan secara privat memakai kunci serta rubrik beku. Bagikan hanya rekap tersanitasi tanpa jawaban, sidik privat atau rincian kasus.

## Pemulihan terbatas oleh QA

Pada tiap tindakan server menyimpan `register.json` di direktori pemulihan lalu di direktori utama. Setiap penulisan memakai berkas sementara, penggantian atomik dan sinkronisasi ke disk. Sebelum konfirmasi, server membaca kembali kedua berkas dan memeriksa izin, integritas, kecocokan pembekuan serta kesamaan isi dengan data yang hendak disimpan. Halaman dan `--status` hanya memberikan kode setelah empat kasus berakhir dan kedua salinan lolos pemeriksaan. Kode tetap sama saat layanan dimulai ulang.

Kedua salinan berada di mesin yang sama. Bila tepat satu berkas hilang, hentikan layanan, simpan bukti yang masih ada dan periksa kode terdahulu bila tersedia. Sesudah QA memeriksa integritas dan menyetujui pemulihan, jalankan perintah berikut.

```sh
python3 -B tests/contract/baseline/session/qa.py --recover
python3 -B tests/contract/baseline/session/qa.py --check
python3 -B tests/contract/baseline/session/qa.py --status
```

Pemulihan memerlukan kunci layanan bebas dan satu sumber valid yang cocok dengan pembekuan. Alat membuat salinan baru pada jalur kosong lalu memeriksa kedua berkas. Bila kedua berkas ada tetapi berbeda, rusak, hilang seluruhnya atau kode tidak cocok, tahan sesi dan penilaian. Pertahankan seluruh bukti untuk QA. Jangan menimpa, menghapus atau memilih salinan sendiri. Catat jeda dan dampak gangguan sebelum QA memutuskan tindak lanjut.

## Waktu dan batas bukti

`register.json` menyimpan urutan, waktu UTC, durasi dalam milidetik, tindakan dan hasil privat per kasus. Server mencatat awal tepat sebelum menyimpan dan mengirim gejala, sehingga latensi tulis dan render lokal ikut terukur. Waktu identifikasi pertama dan pengiriman akhir dicatat terpisah. Tenggat tetap berjalan tanpa tab aktif. Layanan menutup percobaan pada tenggat, atau saat pemulihan jika proses terhenti.

Server menyimpan awal menurut jam monoton dan UTC. Saat proses dimulai ulang pada boot yang sama, durasi terpanjang dari kedua jam menentukan sisa waktu. Kemunduran melewati catatan terakhir atau jam monoton yang kembali ke sebelum awal menutup percobaan. Setiap mulai ulang pada kasus aktif dicatat sebagai gangguan. Setelah reboot, jam monoton kehilangan acuannya. Peralihan tab terdeteksi sebatas sinyal yang berhasil dikirim peramban. Tahan penilaian jika waktu diragukan. QA menilai interupsi, reboot, perubahan jam dan validitas setiap percobaan. Periksa waktu pemulihan dan persetujuan di catatan QA jika benar terjadi.

Layanan hanya mendengarkan `127.0.0.1:59060`. Akses HTTP menyajikan satu kaset aktif. Server memeriksa metadata berkas privat, sidik alat, protokol dan kaset aktif. Pemeriksaan penuh sidik kunci serta pasangan cadangan dilakukan lewat `qa.py --check` sebelum dan sesudah sesi. Halaman menampilkan rekaman sintetis, tanpa akses jaringan keluar, penilaian otomatis atau tindakan pada layanan nyata.
