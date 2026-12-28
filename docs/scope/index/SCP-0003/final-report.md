# Matriks web Mandor · M0

## Catatan perubahan untuk tim Frontend

Tim dapat memeriksa kompatibilitas Website, Docs dan Console dari satu lockfile sebelum menerima pembaruan. Perintah dan versi tersedia dalam [panduan CI](../../../../tests/contract/web/README.md). Perubahan ini hanya menyediakan percobaan sintetis di Linux arm64. Belum ada aplikasi produk yang dirilis.

### Hasil yang dapat diperiksa

| Sasaran | Hasil di lab | Bukti |
| --- | --- | --- |
| AC-1 | Tiga build teroptimasi berjalan dengan nol konflik peer. Jalur publik untuk shell dan halaman berada di layout pada 22.3.41. | [Versi dan render](development-report.md) |
| AC-2 | Model dan klien HttpClient dapat dibuat ulang dengan isi identik. Pemeriksaan menolak drift dan memeriksa pemisahan SDK privat. | [Kontrak sintetis](../../../../tests/contract/web/openapi.yaml) dan [pemeriksaan SDK](../../../../tests/contract/web/sdk.mjs) |
| AC-3 | Satu penguncian melayani ketiga target. Setiap eksekusi memakai direktori baru. | [Matriks](../../../../tests/contract/web/matrix.mjs) dan [hasil uji](test-report.md) |

### Perbaikan dan batas penggunaan

Grafik Console kini memperoleh konteks dari ChartContainer. [BUG-001](bugs/BUG-001.md) mencatat kegagalan awal dan pengulangan setelah perbaikan. Gunakan model daftar bernama agar klien mempertahankan tipe respons. Gunakan impor publik layout dari versi teruji. Jalur theme untuk shell dan halaman pada rancangan awal tidak diekspor. Tema tetap tersedia melalui theme/styles dan theme/theme.css.

Jika pembaruan gagal, pertahankan manifest, lockfile dan digest SDK dari revisi teruji sebagai satu kesatuan. Bandingkan metadata dan keluaran generator sebelum mencoba lagi. Untuk membatalkan eksperimen, hentikan eksekusi lab dan kembalikan perubahan fixture melalui commit terpisah. Tidak ada migrasi data, perubahan Manager atau deployment. Izin pemilik terbatas pada lab lokal terisolasi untuk web. Waktu UTC, hash dan hasil perintah menjadi bukti. Tidak ada data operator yang dipakai.

[Tinjauan independen](review-report.md) mencatat dua keterbatasan diagnostik. Hasil ini mencakup bagian web T27. T27 lengkap, interaksi browser, pengujian lintas arsitektur dan kelulusan M0 masih memerlukan bukti tersendiri.

## Riwayat di main

Seluruh perubahan berada di repositori Mandor, tugas web untuk SCP-0003. Baseline 8856c94. Penulis fixture adalah Sol 6.2. Leader Astra 6.3 menangani integrasi, laporan dan Git.

| Commit | Tahap dan isi | Pemeriksaan |
| --- | --- | --- |
| 37630a1 | B01 dan B02, manifest, lock, shell, kontrol dan laporan awal | Tiga build, render, perbaikan grafik |
| 06c7622 | B03, kontrak, SDK dan respons Console | Diff dua keluaran, tsc, HttpClient |
| 06c0f3c | B04 dan B05, pemeriksaan registry, graf dan panduan CI | Pemasangan beku dan verifikasi terpadu |
| cd00e02 | Tinjauan independen dan catatan pengembangan | Diff lengkap dari baseline dan pemeriksaan tambahan Leader |
| 74dc7dd | Bukti Tester dari arsip bersih | Tiga build, SDK, graf dan lockfile, exit 0 |

Progres dan indeks ditutup dalam commit dokumentasi tersendiri. Tidak ada PR. Publikasi langsung ke main mengikuti instruksi pemilik setelah pemeriksaan akhir. Matriks ini tidak membuka M0b selama prasyarat lain tertunda.
