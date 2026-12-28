# 0001. Melihat dua Worker dan membedakan Running dari Ready

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menunjukkan dari browser apa yang benar terjadi pada aplikasi contoh. Ringkasan status berbasis observasi terakhir menjadi pendekatan yang diusulkan. Operator melihat selisih proses dan kesiapan.

[SCP-0015](../../scope/mandor-console/scope.md#scp-0015) · M1 · P0 · mandor-console · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 01, 19, 20, 31, UI-01, UI-03, UI-05<br>
Prasyarat teknis · [SCP-0009](../brand/0001-bahasa-tampilan/index.md), [SCP-0014](../mandor-agent/0001-replica-pertama.md).<br>
Area sasaran · `apps/mandor-console/`, `packages/mandor-sdk/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Menunjukkan dari browser apa yang benar terjadi pada aplikasi contoh.

Target M1 memerlukan bukti pada batas komponen ini. Console dan CLI menampilkan dua Worker yang sama. Operator dapat membedakan Running, Ready, rute belum terbit dan data usang.

## Requirements

**User stories**

Sebagai operator, saya perlu tahu apakah proses yang hidup sudah siap dan apakah Gateway sudah bisa mengirim permintaan kepadanya.

**Acceptance criteria**

- **AC-1**: Dua Worker muncul di Console dan CLI. Probe 500 memperlihatkan proses hidup tanpa kesiapan, lalu tiga 200 mengubah tampilan.
- **AC-2**: Saat stream lama ditutup, data proyek lama tidak muncul pada proyek baru. Fokus tetap dapat ditelusuri dengan keyboard.
- **AC-3**: Console dan CLI menampilkan dua Worker yang sama. Operator dapat membedakan Running, Ready, rute belum terbit dan data usang.

## Options considered

### Option 1: Ringkasan status berbasis observasi terakhir

**Pros**: Operator melihat selisih proses dan kesiapan. (basis: PRD 01, 19, 20, 31)

**Cons**: UI perlu memperlihatkan data yang sudah usang.

### Option 2: Satu indikator kesehatan

**Pros**: Lebih ringkas. (basis: perbandingan terhadap PRD 01)

**Cons**: Kegagalan probe sulit dibedakan dari proses mati.

## Decision

**Chosen option**: Option 1, Ringkasan status berbasis observasi terakhir. (basis: PRD 01, 19, 20, 31)

Sesudah login, /overview menampilkan konteks proyek dan environment serta jumlah masalah. /nodes memakai tabel dengan tautan identitas, versi, kapasitas aktual dan reservasi. Detail contoh memperlihatkan proses, readiness dan rute belum terbit secara terpisah. REST memasok keadaan awal. SSE memperbarui menurut urutan. Saat berpindah proyek, batalkan stream dan bersihkan state sebelumnya.

## Rationale

Operator melihat selisih proses dan kesiapan. Pilihan ini penting pada M1 karena menunjukkan dari browser apa yang benar terjadi pada aplikasi contoh. Satu indikator kesehatan juga layak dipertimbangkan. Kegagalan probe sulit dibedakan dari proses mati.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellApp, Page, tabel, tombol dan dialog dari subpath publik. Saat memuat, pertahankan judul dan target. Bedakan daftar kosong, 403 dan banner Terputus dengan waktu terakhir. Konflik 409 atau 412 memperlihatkan diff dan pilihan muat ulang. Simpan draft nonrahasia saja. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

**Data model sketch** dan **State transitions**

Proyeksi signal per scope dan event_seq. Memuat → kosong atau berisi → Terputus → resync.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/nodes dan /services/{id} | GET | ID service, filter, cursor | dua identitas, Running, Ready, waktu terakhir | Operator hanya melihat lingkup yang diberi. Alamat privat disamarkan bila izin infrastruktur tidak ada. | 403 menampilkan informasi izin. Saat stream putus tampilkan cap waktu dan baca ulang tanpa mengubah kosong menjadi nol. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/nodes dan /services/{id} | dua identitas, Running, Ready, waktu terakhir | nodes.last_seen, inventaris Agent, hasil probe per assignment dan registri endpoint |
| Verifikasi | demo M1 dari Console dan CLI | Bukti B01–B04 untuk T13, T21. Saat penerimaan, sertakan candidate_id, kasus, putaran dan hasil klien serta inventaris sebelum dan sesudah yang telah disaring. |

**Key invariants** · Saat stream lama ditutup, data proyek lama tidak muncul pada proyek baru. Fokus tetap dapat ditelusuri dengan keyboard.

**Security model** · Operator hanya melihat lingkup yang diberi. Alamat privat disamarkan bila izin infrastruktur tidak ada.

**Failure modes** · 403 menampilkan informasi izin. Saat stream putus tampilkan cap waktu dan baca ulang tanpa mengubah kosong menjadi nol.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan dua identitas, Running, Ready, waktu terakhir sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Ubah probe menjadi 500 pada proses hidup. Bandingkan status lokal dengan ringkasan dan detail sebelum dan sesudah tiga 200.
- AC-2 · Putus SSE saat berganti proyek, kirim event terlambat dari proyek lama lalu pulihkan dengan REST. Pastikan fokus dapat ditelusuri dan data lama tidak muncul.
- AC-3 · T13, T21 · Bandingkan dua node_id dengan terminal. Ubah probe dari 500 ke dua 200, lalu 500. Pastikan proses tetap Running dan hitungan sukses mulai ulang. Tiga 200 baru menghasilkan Ready, dengan rute tetap belum terbit. Putuskan stream dan verifikasi cap waktu terakhir.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0001-status-pertama.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0009, SCP-0014 | Hubungkan login dan ringkasan ke SDK | halaman privat berisi data nyata | AC-1 | 1 |
| B02 | B01 | Pisahkan proses, kesiapan dan rute di detail | dua Worker dan status satu replica tanpa rute | AC-1 | 2 |
| B03 | B02 | Uji putus sambung serta hak akses | banner dan filter sesuai peran | AC-2 | 1 |
| B04 | B03 | Bandingkan urutan probe dan putus sambung di dua klien | demo M1 dari Console dan CLI | AC-3 | 1 |

## Consequences

**Positive** · Operator melihat selisih proses dan kesiapan.

**Negative / tradeoffs** · UI perlu memperlihatkan data yang sudah usang.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan demo M1 dari Console dan CLI dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 01, 19, 20, 31, UI-01, UI-03, UI-05 dan [SCP-0015](../../scope/mandor-console/scope.md#scp-0015).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
