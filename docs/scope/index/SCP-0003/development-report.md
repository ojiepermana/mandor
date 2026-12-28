# SCP-0003 · Pemeriksaan matriks web

## Sesi Developer

Pada 28 Desember 2026, metadata Codex untuk sesi dev03web menunjukkan gpt-6.2-sol dengan tingkat penalaran medium, sesuai penugasan. Leader mengonfirmasi pesan READY dan menerima laporan pemeriksaan ekspor setelah TASK. Pekerjaan berupa eksperimen terpisah sesuai [spec web](../../../specs/_root/0001-kompatibilitas-web.md) di lab Linux lokal. Izin terbatas pada SCP-0003. Acuan awal main 8856c94.

## Pemeriksaan awal

| Kriteria | Harapan | Hasil awal | Pemeriksaan Leader | Exit | Status |
| --- | --- | --- | --- | --- | --- |
| AC-1 | Impor publik tiga aplikasi | Nama shell dan halaman di PRD tidak tersedia di 22.3.41. Deklarasi paket memuat ShellApp, ShellWeb dan PageComponent melalui layout. | npm view dan npm pack dalam container Linux arm64 Node 26.10.0 | 0 | Perlu uji build dan render |
| AC-2 | Regenerasi SDK yang identik | Paket memuat skematik SDK dan konfigurasi publik. | Pemeriksaan README dan isi tarball | 0 | Perlu uji generator |
| AC-3 | Pemasangan dari satu lockfile | Belum diuji | Belum dijalankan | — | Terbuka |

## Pengalihan dan bukti registry

Metadata sesi anak Codex mengonfirmasi dev03b memakai gpt-6.2-sol medium dan dbg03 memakai gpt-6.2-sol high. Keduanya mengirim READY lalu menerima TASK. Leader Astra mengoordinasikan eksperimen dan memeriksa bukti. Fixture berdiri sendiri, tanpa pemanggilan penuh develop atau pembuatan aplikasi produk.

Pada 2026-12-28T11:22:52Z, Leader menjalankan `node registry.mjs` di Linux arm64. npm mengembalikan @ojiepermana/angular 22.3.41 dengan integritas `sha512-0VuxOuThfYSJRT7enGOMYgipzQm9GpSuu4CEyiDUQO+6l4gcUAe/lmLEWkE/ki0SBnjp5PnVegw3Vkp2K5MaDw==`. Hasil `npm ls --all` keluar 0. Bun 1.5.0. SHA256 bun.lock di fixture dan lab sama, `3729ece656bb7de5e7a4d2622b3b49ab2acc835e1d717a0670a18846a041c5d0`.

| Dependensi | Rentang dari registry | Versi lab |
| --- | --- | --- |
| Node | ^26.0.0 atau ^28.0.0 atau ^30.0.0 | 26.10.0 |
| Angular common, core, forms, platform-browser, router | >=22.3.0 <23.0.0 | 22.3.4 |
| Angular CDK dan Material | >=22.3.0 <23.0.0 | 22.3.5 |
| @lucide/angular | >=1.61.0 <2.0.0 | 1.96.0 |
| RxJS | >=7.8.0 <8.0.0 | 7.8.2 |

Prerender awal memuat shellweb serta nama Mandor Website dan Mandor Docs dalam HTML masing masing. Console perlu bukti tambahan pada [BUG-001](bugs/BUG-001.md).

Pada 11:23:52 dan 11:24:00 UTC, pemeriksaan registry sebelum dan setelah `bun add --exact @ojiepermana/angular@latest --ignore-scripts` di direktori baru memberikan metadata identik. Manifest terpasang menyatakan 22.3.41. Bun mengurutkan nama dependensi. Perbandingan objek JSON dan SHA256 lockfile cocok. Tidak ada peningkatan versi.

Ekspor publik terkonfirmasi melalui manifest terpasang untuk layout/shell/app, layout/shell/web, layout/page, theme/styles, navigation, component/button, component/dialog, component/table, component/input, chart/core, chart/bar, chart/line dan sdk. Ketiga jalur lama di tabel awal tidak ada. Gunakan ShellApp, ShellWeb beserta provider dan PageComponent pada jalur layout. Tidak perlu komponen pengganti lokal.

## B02

Pada 2026-12-28T11:24:24Z sampai 11:24:33Z, Leader menguji salinan bersih. `bun install --frozen-lockfile --ignore-scripts`, `node prepare.mjs`, lalu `ng build <target> --progress=false` untuk website, docs dan console keluar 0. Output optimasi aktif. Uji tambahan `node prepare.mjs --render-console` dan build Console keluar 0, satu rute statis. HTML memuat nama dan shell masing masing serta kedua jenis grafik di Console. `npm ls --all` dan `cmp bun.lock /fixture/bun.lock` keluar 0. AC-1 lulus pada fixture B02. Periksa kembali sesudah integrasi SDK.
