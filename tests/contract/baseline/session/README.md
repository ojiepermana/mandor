# Pembanding lokal untuk sesi M0

Ikuti [protokol B02](../../../../docs/engineering/scp-0059-b02.md). Alat ini khusus eksplorasi M0 dan M0b dengan pemeriksaan privat oleh sesi QA AI independen. Sebelum T29, QA manusia independen wajib mengesahkan pasangan baru di luar alat ini. Pembekuan eksplorasi tidak berlaku untuk penerimaan atau klaim 10×.

Gunakan Python 3.9+ pada macOS atau Linux dan peramban modern. Jalankan semua perintah dari akar repositori sebagai pemilik paket. Periksa jam komputer dan gunakan mesin lab satu pengguna. Pengelola lab membatasi akses ke terminal dan penyimpanan privat. Peserta hanya mendapat halaman peramban.

## Pemeriksaan teknis terpisah

Jalankan tes dan latihan ini sebelum membuka layanan sesi. Keduanya membuat paket contoh netral di direktori sementara. Latihan memakai port yang sama dengan layanan sesi. Pastikan hanya satu layanan aktif.

```sh
python3 -B tests/contract/baseline/session/test_session.py
python3 -B tests/contract/baseline/session/test_session.py --demo
```

QA dapat membuka [latihan lokal](http://127.0.0.1:59059/) di jendela privat baru setelah terminal latihan menampilkan alamat tersebut. Periksa navigasi keyboard, tampilan sempit, pencatatan dan pemuatan ulang. Tutup tab, hentikan latihan dengan Ctrl+C lalu tutup jendela privat sebelum membuka layanan sesi. Bila port sudah dipakai, tahan latihan sampai QA memastikan proses mana yang aktif. Alamat halaman latihan dan sesi mandiri identik. Gunakan perintah di terminal untuk membedakannya. Peserta hanya hadir saat sesi mandiri.

## Persiapan terbatas untuk QA

Simpan paket di `~/.local/share/mandor-scp0059` di luar Git dan folder sinkronisasi. Gunakan direktori milik akun QA dengan mode `0700` serta berkas reguler `0600` tanpa tautan. Isi masukan berikut disiapkan secara privat.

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

Buka [petunjuk](http://127.0.0.1:59059/) pada mesin yang sama. Halaman terkunci sampai ada pembekuan yang cocok. Muat ulang halaman sesudah pembekuan. Pengelola memeriksa jam sebelum sesi. OP-01 memastikan kesiapan sendiri sebelum setiap kasus. Membuka petunjuk belum menjalankan waktu. Hanya OP-01 yang menekan tombol mulai untuk setiap kasus. Di antara kasus, pengelola dapat mencatat jeda secara terpisah. Gunakan Ctrl+C untuk menghentikan layanan.

- Saat menjalani sesi sendiri, OP-01 mencatat waktu gangguan, perubahan jam, bantuan, SSH atau perpindahan tab di luar halaman dengan kode samaran tanpa isi kasus. Jika koneksi putus, muat ulang tab semula. Waktu tetap berjalan. Jika tab hilang atau layanan berhenti, tahan sesi dan beri tahu koordinator dengan jenis serta waktu gangguan saja. Jangan membuka terminal atau memulai kasus baru.
- Pengelola memeriksa `qa.py --status` dan menjalankan lagi perintah server yang sama jika proses berhenti. Bila tab hilang, setelah akses dipastikan hanya OP-01 yang mengambil alih sesi aktif. Hanya satu klien memiliki kendali. Catatan yang belum dikirim dapat hilang saat pemuatan ulang. QA AI menilai dampak gangguan sesudah sesi. Tahan penilaian jika bukti diragukan.
- Jika penyimpanan gagal, layanan memblokir permintaan sesi. Hentikan layanan dan laporkan kegagalan kepada QA. QA perlu memeriksa ruang, izin dan register, lalu melakukan pemulihan dari berkas terakhir yang tersimpan. Penulisan memakai penggantian atomik dan sinkronisasi. Bila bukti awal atau hasil permintaan diragukan, tahan sesi untuk peninjauan QA.
- Jika paket berubah atau pengesahan gagal, tahan sesi. Pertahankan semua berkas dan minta QA meninjau versi lama serta menetapkan tindak lanjut sesuai protokol. Perintah pengesahan menolak penggantian bukti atau register yang telah ada.
- Pengelola lab mencatat gangguan, bantuan dan SSH yang terjadi di luar halaman secara privat. Tutup jendela privat sesudah sesi. Sesudah B03, sesi QA AI independen menilai register dan catatan tambahan secara privat memakai kunci serta rubrik beku. Bagikan hanya rekap tersanitasi tanpa jawaban, sidik privat atau rincian kasus.

## Waktu dan batas bukti

`register.json` menyimpan urutan, waktu UTC, durasi dalam milidetik, tindakan dan hasil privat per kasus. Server mencatat awal tepat sebelum menyimpan dan mengirim gejala, sehingga latensi tulis dan render lokal ikut terukur. Waktu identifikasi pertama dan pengiriman akhir dicatat terpisah. Tenggat tetap berjalan tanpa tab aktif. Layanan menutup percobaan pada tenggat, atau saat pemulihan jika proses terhenti.

Server menyimpan awal menurut jam monoton dan UTC. Saat proses dimulai ulang pada boot yang sama, durasi terpanjang dari kedua jam menentukan sisa waktu. Kemunduran melewati catatan terakhir atau jam monoton yang kembali ke sebelum awal menutup percobaan. Setiap mulai ulang pada kasus aktif dicatat sebagai gangguan. Setelah reboot, jam monoton kehilangan acuannya. Peralihan tab terdeteksi sebatas sinyal yang berhasil dikirim peramban. Tahan penilaian jika waktu diragukan. QA menilai interupsi, reboot, perubahan jam dan validitas setiap percobaan. Periksa waktu pemulihan dan persetujuan di catatan QA jika benar terjadi.

Layanan hanya mendengarkan `127.0.0.1:59059`. Akses HTTP menyajikan satu kaset aktif. Server memeriksa metadata berkas privat, sidik alat, protokol dan kaset aktif. Pemeriksaan penuh sidik kunci serta pasangan cadangan dilakukan lewat `qa.py --check` sebelum dan sesudah sesi. Halaman menampilkan rekaman sintetis, tanpa akses jaringan keluar, penilaian otomatis atau tindakan pada layanan nyata.
