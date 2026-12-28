# 0001. Membuktikan komponen web dan generator SDK kompatibel

**Date**: 2026-12-27  
**Status**: Accepted

## Summary

Mencari satu kombinasi paket yang dapat dipasang ulang untuk tiga aplikasi. Matriks artefak terbit dan build beku menjadi pendekatan yang diusulkan. Ketiga aplikasi memakai satu hasil resolusi.

[SCP-0003](../../scope/_root/fondasi.md#scp-0003) · M0 · P0 · _root · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 19, 32, UI-00A, UI-01, WEB-02<br>
Prasyarat teknis · profil lab terisolasi, akses uji dan izin pemilik sarana.<br>
Area sasaran · `tests/contract/`, `packages/mandor-sdk/`.

[Hasil percobaan 28 Desember 2026](../../scope/index/SCP-0003/final-report.md) mencakup lab sintetis dan keputusan kompatibilitas.

## Context

Tim Frontend menangani bagian ini di `_root`. Mencari satu kombinasi paket yang dapat dipasang ulang untuk tiga aplikasi.

Belum ada bukti kemampuan di sistem sasaran. Hasil pengamatan harus dapat diulang sebelum konfigurasi dipakai.

## Requirements

**User stories**

Sebagai operator, saya ingin membuktikan komponen web dan generator SDK kompatibel. Tujuan saya adalah mencari satu kombinasi paket yang dapat dipasang ulang untuk tiga aplikasi.

**Acceptance criteria**

- **AC-1**: Ketiga build produksi lolos dengan nol konflik peer dan semua impor melalui ekspor publik.
- **AC-2**: Dua regenerasi model dan HttpClient identik, pemasangan ulang tidak mengubah lockfile dan artefak publik bebas SDK privat.
- **AC-3**: Ketiga aplikasi bisa dibangun dari penguncian yang sama dan dua regenerasi klien memberi hasil identik.

## Options considered

### Option 1: Matriks artefak terbit dan build beku

**Pros**: Ketiga aplikasi memakai satu hasil resolusi. (basis: PRD 19, 32, UI-00A, UI-01)

**Cons**: Pembaruan tertahan jika satu konsumen gagal.

### Option 2: Menguji paket dari checkout sumber

**Pros**: Memudahkan diagnosis ekspor. (basis: perbandingan terhadap PRD 19)

**Cons**: Tidak membuktikan isi paket terbit.

## Decision

**Chosen option**: Option 1, Matriks artefak terbit dan build beku. (basis: PRD 19, 32, UI-00A, UI-01)

Gunakan runner Linux bersih dan registry yang disetujui. Rekam keluaran npm view @ojiepermana/angular@latest version peerDependencies engines --json, waktu dan integritas artefak. Turunkan Node, Angular, CDK, RxJS dan peer lain dari metadata. Bandingkan versi sesudah bun add --exact @ojiepermana/angular@latest. Ulangi pemeriksaan jika tag bergerak. Satu package.json dan bun.lock. Buktikan bun install --frozen-lockfile di checkout kedua. Periksa subpath publik /theme/shell/app, /theme/shell/web, /theme/page, /theme/styles, /navigation, /component/button, /component/dialog, tabel, formulir, /chart/bar, /chart/line dan /sdk. Smoke test ShellApp dan ShellWeb beserta provider bila tersedia. Gunakan fixture OpenAPI 3.x memuat daftar, error dan aksi 202. Prerender Angular menjadi dasar. /static hanya opsional pada proses Node.

## Rationale

Ketiga aplikasi memakai satu hasil resolusi. Pilihan ini penting pada M0 karena mencari satu kombinasi paket yang dapat dipasang ulang untuk tiga aplikasi. Menguji paket dari checkout sumber juga layak dipertimbangkan. Tidak membuktikan isi paket terbit.

## Feature design

**Data model sketch** dan **State transitions**

Satu baris per versi, peer dan ekspor. Terlihat → diuji → terkunci atau diblokir.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| CI matriks web | Lokal atau integrasi | metadata registry, OpenAPI, tiga target | versi tepat, ekspor dan perbedaan SDK | Runner baca paket tanpa akses instalasi privat. Rahasia registry tidak ikut log. | Frontend menghentikan resolusi bila registry mati. Konflik peer memblokir pembaruan, pertahankan lock teruji bila ada. Catat celah komponen sebelum mengusulkan pembungkus lokal. Kegagalan generator wajib memblokir SDK. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| CI matriks web | versi tepat, ekspor dan perbedaan SDK | Manifest terpasang, lockfile, log resolusi, hasil kompilasi dan diff dua keluaran |
| Verifikasi | matriks kompatibilitas untuk CI | Bukti B01, B02, B03, B04 dan bukti lokal terkait T27 |

**Key invariants** · Dua regenerasi model dan HttpClient identik, pemasangan ulang tidak mengubah lockfile dan artefak publik bebas SDK privat.

**Security model** · Runner baca paket tanpa akses instalasi privat. Rahasia registry tidak ikut log.

**Failure modes** · Frontend menghentikan resolusi bila registry mati. Konflik peer memblokir pembaruan, pertahankan lock teruji bila ada. Catat celah komponen sebelum mengusulkan pembungkus lokal. Kegagalan generator wajib memblokir SDK.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan versi tepat, ekspor dan perbedaan SDK sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Rekam metadata dan bentuk contoh minimal tiga target. Periksa matriks peer dari registry.
- AC-2 · Simulasikan tag bergeser, registry tidak tersedia dan operationId berubah. CI harus menjelaskan perbedaan dan menolak drift.
- AC-3 · Regenerasikan SDK bersama contoh respons diagnosis dengan data usang dan nilai nol. Kedua putaran harus identik dan tiga kerangka web harus tetap terpisah.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/_root/0001-kompatibilitas-web.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | Lab siap | Rekam metadata dan bentuk contoh minimal tiga target | matriks peer dari registry | AC-1 | 1 |
| B02 | B01 | Uji paket dan shell pada tiga build | laporan ekspor dan render | AC-1 | 2 |
| B03 | B02 | Regenerasi klien dua kali | diff kosong serta kompilasi SDK | AC-2 | 1 |
| B04 | B03 | Simulasikan pembaruan gagal dan ulangi pemasangan | lockfile tetap dan pesan pemblokiran | AC-2 | 1 |
| B05 | B04 | Dokumentasikan kombinasi dan tinjau celah | matriks kompatibilitas untuk CI | AC-3 | 1 |

## Consequences

**Positive** · Ketiga aplikasi memakai satu hasil resolusi.

**Negative / tradeoffs** · Pembaruan tertahan jika satu konsumen gagal.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [x] Pemilik Frontend mencatat versi, cakupan lulus, kegagalan dan keputusan sebelum fondasi disetujui untuk implementasi.

## References

**Project sources** · [PRD v1.2](../../prd.md), 19, 32, UI-00A, UI-01, WEB-02 dan [SCP-0003](../../scope/_root/fondasi.md#scp-0003).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
