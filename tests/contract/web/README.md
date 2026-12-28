# Matriks kompatibilitas web SCP-0003

Percobaan ini memakai tiga aplikasi Angular kecil dan satu kontrak OpenAPI sintetis. Console memanggil klien hasil generator lewat `HttpTestingController`. Website dan Docs merender halaman publik pada rute `/`.

## Menjalankan di CI

Jalankan dari direktori kerja kosong pada runner Linux terisolasi, sebagai pengguna biasa, tanpa kredensial. Pasang salinan folder ini sebagai `/fixture` hanya baca. Sediakan Node 26.10.0 dengan npm serta Bun 1.5.0 di PATH. Runner perlu akses ke registry npm publik.

```sh
node /fixture/matrix.mjs
```

Proses membuat ruang kerja sementara di direktori aktif dan menghapusnya setelah selesai. Setiap pemanggilan memasang dependensi dari `bun.lock` dengan `--frozen-lockfile --ignore-scripts`. Bandingkan baris PASS dan digest dari dua pemanggilan pada checkout terpisah. Simpan stdout yang sudah disaring beserta waktu UTC dan exit code. Anggap setiap exit selain nol sebagai penghalang pembaruan.

| Pemeriksaan | Bukti yang harus terlihat |
| --- | --- |
| Paket terbit | Waktu UTC, arsitektur, versi Node, versi paket, rentang peer, engines dan integritas registry sesuai lock. `npm ls --all --offline` keluar 0. |
| Ekspor | Ekspor komponen, grafik, navigasi, tema, layout dan SDK terdaftar dalam paket terpasang. |
| Generator | Dua direktori bersih memberi SHA256 sama dengan `sdk.sha256`. Digest meliputi nama dan isi setiap berkas termasuk manifest. TypeScript mengompilasi layanan dan model. |
| Simulasi | Registry mati, tag berpindah dengan rentang peer baru dan perubahan operationId harus ditolak. |
| Website dan Docs | ShellWeb dan judul terlihat pada HTML. Graf browser dan server serta berkas publik lolos pemeriksaan pemisahan SDK. |
| Console | Build browser menyertakan layanan SDK. Prerender tambahan menampilkan ShellApp, batang, garis serta `STALE 0 true 202 sample 503 true`. |
| Penguncian | Isi lock sama sebelum instalasi, setelah instalasi dan setelah seluruh rangkaian. |

## Kombinasi yang diuji

Linux arm64, Node 26.10.0, Bun 1.5.0. Paket `@ojiepermana/angular` 22.3.41, Angular 22.3.4, CDK dan Material 22.3.5, CLI, build dan SSR 22.3.2, Lucide 1.96.0, RxJS 7.8.2 dan TypeScript 6.0.3. Lihat `package.json` untuk versi langsung dan `bun.lock` untuk seluruh resolusi.

Paket menerbitkan `layout/shell/web`, `layout/shell/app` dan `layout/page`. Ketiganya menggantikan nama rancangan `theme/shell/web`, `theme/shell/app` dan `theme/page` yang absen pada versi ini. Gunakan provider yang diekspor bersama masing masing shell. Setiap grafik memerlukan induk `Chart` dari `chart/core`. Dialog dan grafik diperiksa melalui render HTML. Interaksi browser berada di luar uji ini.

Generator SDK membaca `openapi.yaml` melalui `ng generate @ojiepermana/angular:sdk --config sdk.config.json`. Daftar memakai referensi ke model `DeploymentList`. Percobaan array langsung menghasilkan `Observable<unknown>` pada versi ini. Data dan URL hanya untuk lab. Hasil generator bersifat sementara.

## Meninjau pembaruan

Saat bootstrap atau PR pembaruan, periksa `npm view @ojiepermana/angular@latest version peerDependencies engines dist.integrity --json` pada registry yang disetujui. Bila registry gagal, hentikan resolusi. Tinjau selisih rentang peer dan sesuaikan versi tepat di salinan lab. Jalankan `bun add --exact @ojiepermana/angular@latest --ignore-scripts`, lalu periksa kembali metadata versi terpasang dan tag. Pertahankan lock teruji selama kandidat gagal.

Jika digest SDK berubah, bandingkan keluaran generator lama dan baru di lab, terutama operationId, bentuk model dan metode HttpClient. Perbarui `sdk.sha256` hanya setelah perbedaan disetujui. Jalankan ulang matriks dari salinan bersih untuk menguji penguncian baru.
