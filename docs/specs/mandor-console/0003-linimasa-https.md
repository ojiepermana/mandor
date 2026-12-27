# 0003. Membuktikan rilis HTTPS yang sama di dua antarmuka

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mencocokkan riwayat, slot dan rute dengan respons dari luar. Linimasa tunggal berbasis ID Manager menjadi pendekatan yang diusulkan. Terminal dan browser dapat mengamati operasi yang sama.

[SCP-0028](../../scope/mandor-console/scope.md#scp-0028) · M2 · P0 · mandor-console · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 01, 03, 20, 21, US-01, UI-03, UI-04, UI-05, CLI-06  
Prasyarat teknis · [SCP-0026](../mandor-cli/0002-deploy-terminal.md), [SCP-0027](0002-proyek-dan-layanan.md).  
Area sasaran · `apps/mandor-console/`, `tests/e2e/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Mencocokkan riwayat, slot dan rute dengan respons dari luar.

Target M2 memerlukan bukti pada batas komponen ini. Kedua cara deploy menghasilkan HTTPS dua slot dalam target 15 menit dan ID tiap operasi cocok di kedua klien.

## Requirements

**User stories**

Sebagai operator, saya ingin membuktikan rilis HTTPS yang sama di dua antarmuka. Tujuan saya adalah mencocokkan riwayat, slot dan rute dengan respons dari luar.

**Acceptance criteria**

- **AC-1**: Rilis pertama dari setiap antarmuka mencapai HTTPS dalam 15 menit pada lingkungan awal setara dengan dua replica sehat.
- **AC-2**: ID, digest, slot dan audit per operasi sama di CLI dan Console. Submit ganda menghasilkan satu job.
- **AC-3**: Kedua cara deploy menghasilkan HTTPS dua slot dalam target 15 menit dan ID tiap operasi cocok di kedua klien.

## Options considered

### Option 1: Linimasa tunggal berbasis ID Manager

**Pros**: Terminal dan browser dapat mengamati operasi yang sama. (basis: PRD 01, 03, 20, 21)

**Cons**: Klien perlu menyelaraskan snapshot dan stream.

### Option 2: Membangun riwayat dari log klien

**Pros**: Murah untuk demo lokal. (basis: perbandingan terhadap PRD 01)

**Cons**: Perubahan dari klien lain tidak terlihat.

## Decision

**Chosen option**: Option 1, Linimasa tunggal berbasis ID Manager. (basis: PRD 01, 03, 20, 21)

Deploy dari wizard mengirim satu kunci per tindakan yang dipertahankan selama hasil belum pasti. /deployments menampilkan tahap, waktu, diff, revisi sasaran dan aktual per slot, bukti probe, ACK serta kegagalan. /traffic menautkan host, listener, prefix, TLS, upstream dan versi Gateway. Baca keadaan awal dan watermark bersama, lalu SSE sesuai SCP-0008. Konfirmasi HTTPS menggunakan klien di luar jalur admin dengan alamat tujuan siap tanpa menunggu DNS.

## Rationale

Terminal dan browser dapat mengamati operasi yang sama. Pilihan ini penting pada M2 karena mencocokkan riwayat, slot dan rute dengan respons dari luar. Membangun riwayat dari log klien juga layak dipertimbangkan. Perubahan dari klien lain tidak terlihat.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellApp, Page, tabel, tombol dan dialog dari subpath publik. Saat memuat, pertahankan judul dan target. Bedakan daftar kosong, 403 dan banner Terputus dengan waktu terakhir. Konflik 409 atau 412 memperlihatkan diff dan pilihan muat ulang. Simpan draft nonrahasia saja. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

**Replay B02 dan pengujian kehilangan respons.** Sebelum submit, klien menyimpan rekaman lokal terlindung per aktor dan instalasi berisi target, preview_id, If-Match, alasan tersanitasi yang sama dengan kiriman dan Idempotency-Key. Tanpa nilai secret atau token akses. Setelah restart CLI atau muat ulang browser, pastikan aktor sama dan kirim ulang permintaan identik tanpa preview baru. Manager memeriksa hak saat ini lalu hasil idempotensi sebelum expiry preview dan versi. Selama 24 jam hasil commit lama tetap berlaku. Jika tidak ada bukti dan preview habis, minta preview serta konfirmasi baru. Hapus rekaman setelah ID tersimpan atau batas replay berlalu.

**Data model sketch** dan **State transitions**

Timeline per deployment_id dan cursor. Menunggu → diterima → berjalan → berhasil atau gagal. Jendela baru membaca status yang sama.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/deployments/{id} | GET | deployment_id dan cursor | langkah, slot, status rute, aktor dan durasi | Alamat upstream disamarkan menurut izin. Hak aksi berasal dari Manager, sumber audit console atau cli. | Koneksi terputus menampilkan waktu terakhir, baca ulang sesudah resync. Klik ulang mempertahankan kunci asli. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/deployments/{id} | langkah, slot, status rute, aktor dan durasi | Deployment, deployment_steps, gateway_acks dan audit Manager. Durasi sejak Worker siap dan image tersedia sampai respons HTTPS klien |
| Verifikasi | penerimaan M2 | Bukti B01, B02, B03, B04 dan bukti lokal terkait T12, T22 |

**Key invariants** · ID, digest, slot dan audit per operasi sama di CLI dan Console. Submit ganda menghasilkan satu job.

**Security model** · Alamat upstream disamarkan menurut izin. Hak aksi berasal dari Manager, sumber audit console atau cli.

**Failure modes** · Koneksi terputus menampilkan waktu terakhir, baca ulang sesudah resync. Klik ulang mempertahankan kunci asli.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan langkah, slot, status rute, aktor dan durasi sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Hubungkan aksi deploy dan status awal. Periksa satu ID terlihat di browser.
- AC-2 · Reset sesi saat SSE aktif, ulangi submit dan cocokkan linimasa kedua klien dengan jejak server.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T12, T22. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0003-linimasa-https.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0026, SCP-0027 | Hubungkan aksi deploy dan status awal | satu ID terlihat di browser | AC-1 | 1 |
| B02 | B01 | Tampilkan tahap, slot dan trafik | linimasa dari bukti Manager | AC-1 | 2 |
| B03 | B02 | Pulihkan stream dan konflik | status sinkron sesudah resync | AC-1 | 2 |
| B04 | B03 | Jalankan dua jalur deploy dan ukur HTTPS | dua transkrip serta durasi dari klien | AC-2 | 2 |
| B05 | B04 | Tinjau demo dan dokumentasikan bukti | penerimaan M2 | AC-3 | 1 |

## Consequences

**Positive** · Terminal dan browser dapat mengamati operasi yang sama.

**Negative / tradeoffs** · Klien perlu menyelaraskan snapshot dan stream.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan penerimaan M2 dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 01, 03, 20, 21, US-01, UI-03, UI-04, UI-05, CLI-06 dan [SCP-0028](../../scope/mandor-console/scope.md#scp-0028).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
