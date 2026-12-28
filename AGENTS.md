# Mandor

## Graphify sebelum setiap commit

Aturan ini berlaku untuk semua sesi koordinator dan pelaksana, termasuk commit dokumentasi, hasil uji dan perbaikan.

1. Dari akar repositori, selesaikan perubahan dan pilih berkas milik tugas dengan Git. Periksa diff staged. Pastikan isi setiap berkas yang akan di-commit sesuai dengan versi yang dipindai.
2. Jalankan skill `$graphify . --update` sesudah perubahan terakhir dan sebelum setiap `git commit`. Bila graph belum ada, jalankan `$graphify .`. Sertakan ekstraksi semantik dokumen yang berubah. Pertahankan graph dan cache di `graphify-out/` sebagai keluaran lokal.
3. Pastikan manifest mencakup masukan terkini dan periksa kesehatan graph, JSON, laporan dan HTML. Bila pembaruan gagal, perbaiki dahulu. Jika ada perubahan lanjutan, ulangi pembaruan. Jangan lewati hook dengan `--no-verify`.
4. Setelah commit, periksa status Git dan catat revisi yang diuji dalam laporan sesi. Jangan memasukkan cache, graph lokal, atau pekerjaan sesi lain ke commit.
