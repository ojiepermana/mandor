# Pembanding lokal untuk sesi M0

Ikuti [protokol B02](../../../../docs/engineering/scp-0059-b02.md). Alat ini memakai Python 3.9+ pada macOS atau Linux dan peramban modern. Jalankan semua perintah dari akar repositori sebagai pemilik paket. Periksa jam komputer dan gunakan mesin lab satu pengguna di bawah pengawasan QA independen. QA memegang akun mesin, terminal dan penyimpanan privat. Peserta hanya mendapat halaman peramban.

## Pemeriksaan teknis terpisah

Jalankan tes dan latihan ini sebelum membuka layanan sesi. Keduanya membuat paket contoh netral di direktori sementara. Latihan memakai port yang sama dengan layanan sesi. Pastikan hanya satu layanan aktif.

```sh
python3 -B tests/contract/baseline/session/test_session.py
python3 -B tests/contract/baseline/session/test_session.py --demo
```

QA dapat membuka [latihan lokal](http://127.0.0.1:59059/) di jendela privat baru setelah terminal latihan menampilkan alamat tersebut. Periksa navigasi keyboard, tampilan sempit, pencatatan dan pemuatan ulang. Tutup tab, hentikan latihan dengan Ctrl+C lalu tutup jendela privat sebelum membuka layanan sesi. Bila port sudah dipakai, tahan latihan sampai QA memastikan proses mana yang aktif. Alamat halaman latihan dan sesi terpandu identik. Gunakan perintah di terminal untuk membedakannya. Peserta hanya hadir saat sesi terpandu.

## Persiapan terbatas untuk QA

Simpan paket di `~/.local/share/mandor-scp0059` di luar Git dan folder sinkronisasi. Gunakan direktori milik akun QA dengan mode `0700` serta berkas reguler `0600` tanpa tautan. Isi masukan berikut disiapkan secara privat.

- `cases/01.json` hingga `04.json` menurut urutan yang dibekukan dan `private-pairs/01.json` hingga `04.json` untuk pasangan cadangan. Tiap kaset memuat teks `symptom`, `dokploy`, `logs` serta larik `http` berisi pasangan teks `path` dan `response`. Setiap jalur GET harus unik dan relatif terhadap akar. Permintaan hanya memilih rekaman lokal.
- `key.json` berisi kunci penilaian serta peta ID kasus, jenis, varian dan pasangan. Hanya QA yang membaca kunci. Jaga materi ini, pengesahan dan register tetap di penyimpanan terbatas. Jangan mencetak isi, membagikan tangkapan layar, menyalin ke percakapan atau mengindeksnya.

```sh
python3 -B tests/contract/baseline/session/qa.py --check
python3 -B tests/contract/baseline/session/qa.py --status
```

`--check` memeriksa struktur dan sidik seluruh paket tanpa menulis persetujuan. `--status` membaca jumlah dimulai, dikirim, melewati tenggat dan mengalami interupsi. Nilai `approved` menyatakan kecocokan catatan pengesahan lokal. Sebelum pengesahan nilai ini `false`.

Hanya QA manusia yang telah menyelesaikan [pemeriksaan protokol](../../../../docs/engineering/scp-0059-b02.md#pemeriksaan-sebelum-pengesahan) boleh menjalankan perintah interaktif berikut di terminal privat. Gunakan kode samaran QA yang berbeda dari OP-01. Catat waktu tunggu dan bukti independensi secara terpisah.

```sh
python3 -B tests/contract/baseline/session/qa.py
python3 -B tests/contract/baseline/session/qa.py --check
```

Catatan `approval.json` mengikat waktu UTC, ID samaran, peserta, tenggat, protokol, alat, kaset, pasangan dan kunci melalui SHA256 dan metadata lokal. QA harus memeriksa kewenangan manusia secara langsung. Alat ini mengandalkan pengawasan fisik dan izin akun lokal. Orang dengan akses akun yang sama dapat membaca atau mengubah data. Peserta hanya menggunakan satu tab peramban privat tanpa ekstensi, berbagi layar, penyimpanan formulir, bantuan penulisan daring atau sinkronisasi. Jangan membuka terminal atau alat pengembang untuk peserta.

## Membuka dan memulihkan sesi

```sh
python3 -B tests/contract/baseline/session/server.py
```

Buka [petunjuk](http://127.0.0.1:59059/) pada mesin yang sama. Halaman terkunci sampai ada pengesahan yang cocok. Muat ulang halaman sesudah QA mengesahkan. QA memeriksa kesiapan peserta dan jam sebelum setiap kasus. Hanya OP-01 yang menekan tombol mulai. Di antara kasus, QA dapat mencatat jeda secara terpisah. Gunakan Ctrl+C untuk menghentikan layanan.

- Jika koneksi terputus, periksa `qa.py --status`, kemudian gunakan tab semula dan muat ulang. Jika proses berhenti, jalankan lagi perintah server yang sama. Bila tab hilang, QA mengawasi peserta mengambil alih sesi aktif. Hanya satu klien memiliki kendali. Catatan yang belum dikirim dapat hilang saat pemuatan ulang.
- Jika penyimpanan gagal, layanan memblokir permintaan sesi. Hentikan layanan dan laporkan kegagalan kepada QA. QA perlu memeriksa ruang, izin dan register, lalu melakukan pemulihan dari berkas terakhir yang tersimpan. Penulisan memakai penggantian atomik dan sinkronisasi. Bila bukti awal atau hasil permintaan diragukan, tahan sesi untuk peninjauan QA.
- Jika paket berubah atau pengesahan gagal, tahan sesi. Pertahankan semua berkas dan minta QA meninjau versi lama serta menetapkan tindak lanjut sesuai protokol. Perintah pengesahan menolak penggantian bukti atau register yang telah ada.
- QA mencatat gangguan, bantuan dan SSH yang terjadi di luar halaman secara privat. Tutup jendela privat sesudah sesi. Bagikan hanya rekap tersanitasi.

## Waktu dan batas bukti

`register.json` menyimpan urutan, waktu UTC, durasi dalam milidetik, tindakan dan hasil privat per kasus. Server mencatat awal tepat sebelum menyimpan dan mengirim gejala, sehingga latensi tulis dan render lokal ikut terukur. Waktu identifikasi pertama dan pengiriman akhir dicatat terpisah. Tenggat tetap berjalan tanpa tab aktif. Layanan menutup percobaan pada tenggat, atau saat pemulihan jika proses terhenti.

Server menyimpan awal menurut jam monoton dan UTC. Saat proses dimulai ulang pada boot yang sama, durasi terpanjang dari kedua jam menentukan sisa waktu. Kemunduran melewati catatan terakhir atau jam monoton yang kembali ke sebelum awal menutup percobaan. Setiap mulai ulang pada kasus aktif dicatat sebagai gangguan. Setelah reboot, jam monoton kehilangan acuannya. Peralihan tab terdeteksi sebatas sinyal yang berhasil dikirim peramban. Tahan penilaian jika waktu diragukan. QA menilai interupsi, reboot, perubahan jam dan validitas setiap percobaan. Periksa waktu pemulihan dan persetujuan di catatan QA jika benar terjadi.

Layanan hanya mendengarkan `127.0.0.1:59059`. Akses HTTP menyajikan satu kaset aktif. Server memeriksa metadata berkas privat, sidik alat, protokol dan kaset aktif. Pemeriksaan penuh sidik kunci serta pasangan cadangan dilakukan lewat `qa.py --check` sebelum dan sesudah sesi. Halaman menampilkan rekaman sintetis, tanpa akses jaringan keluar, penilaian otomatis atau tindakan pada layanan nyata.
