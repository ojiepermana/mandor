# Pengujian SCP-0003 · T27 bagian web

Tester test03 menjalankan matriks pada 28 Desember 2026. Metadata Codex mengonfirmasi sesi anak gpt-6.2-sol medium dengan READY dan TASK. Revisi kode 06c0f3c identik untuk tests/contract/web pada cd00e02. Lingkungan Linux arm64 dengan Node 26.10.0, Bun 1.5.0 dan pengguna node. Fixture hanya baca. Tidak ada perubahan produksi.

Tester mengekstrak `git archive 06c0f3c:tests/contract/web` ke direktori kosong di container. Perintah `PATH=/tmp:$PATH node matrix.mjs` memasang dependensi dari awal. Cache paket dapat digunakan. Leader memeriksa keluaran aktual. Registry dibaca pada 11:34:09 UTC dan proses mencetak PASS pada 11:34:25.405 UTC.

| Kriteria dan harapan | Hasil teramati | Exit |
| --- | --- | --- |
| AC-1, tiga build dan nol konflik | 259 paket, 14 ekspor, npm ls tanpa konflik. ShellWeb untuk Website dan Docs. ShellApp, tombol, dialog, input, tabel dan dua grafik pada render Console. | 0 |
| AC-2, SDK dan isolasi | Dua hash 8fc4e809… sama dengan sdk.sha256. tsc berhasil. Simulasi registry mati, tag berpindah dan operationId berubah ditolak. Graf tiap situs berisi 356 modul browser dan 349 server tanpa SDK privat. | 0 |
| AC-3, instalasi ulang dan regenerasi | Lockfile identik. Console memuat layanan SDK pada 396 modul browser dan 389 modul server. HTML menampilkan STALE 0 true 202 sample 503 true. | 0 |

SHA256 bun.lock adalah `3729ece656bb7de5e7a4d2622b3b49ab2acc835e1d717a0670a18846a041c5d0`. Lihat [catatan pengembangan](development-report.md) untuk matriks peer, hash lengkap SDK, uji negatif tambahan dan batas cakupan. Tidak ada skenario wajib eksperimen web yang dilewati. Tidak ada klaim kelulusan T27 untuk binary atau alur browser produk.

Tester mengonfirmasi exit 0 untuk pembandingan lockfile sebelum dan sesudah eksekusi, serta tidak ada perubahan di tests/contract/web. Instalasi memakai --ignore-scripts. Bun melaporkan dua skrip postinstall diblokir. Tidak ada skrip yang diaktifkan untuk meluluskan percobaan.
