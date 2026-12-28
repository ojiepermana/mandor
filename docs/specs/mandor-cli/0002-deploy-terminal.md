# 0002. Merilis dari terminal dan melanjutkan pemantauan

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membuat hasil rilis dapat diperiksa lagi setelah jaringan terputus. CLI memakai API dan melanjutkan inspeksi berdasarkan ID menjadi pendekatan yang diusulkan. Putus terminal tidak mengubah siklus rilis.

[SCP-0026](../../scope/mandor-cli/scope.md#scp-0026) · M2 · P0 · mandor-cli · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 04, CLI-03, CLI-04, CLI-05, CLI-06, DX-01, OBS-04, REL-04, REL-05<br>
Prasyarat teknis · [SCP-0025](../mandor-manager/0005-rilis-dua-slot/index.md).<br>
Area sasaran · `crates/mandor-cli/`, `crates/mandor-client/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim CLI menangani bagian ini di `mandor-cli`. Membuat hasil rilis dapat diperiksa lagi setelah jaringan terputus.

Target M2 memerlukan bukti pada batas komponen ini. Preview tidak membuat job. Deploy memakai digest yang ditinjau. Sesudah koneksi putus, operator dapat menemukan kembali ID, trafik per revisi dan langkah aman tanpa mengulang efek.

## Requirements

**User stories**

Sebagai pengguna terminal, saya perlu melanjutkan pemeriksaan setelah sambungan putus dan memastikan revisi yang ditinjau benar-benar menjawab pengguna.

**Acceptance criteria**

- **AC-1**: Preview manifest HTTP stateless dan draft setara mempertahankan digest tanpa membuat job. Deploy --wait melalui ID preview mencapai HTTPS dua replica dan menampilkan status rollback.
- **AC-2**: Target ambigu gagal sebelum mutasi. Putus pemantauan tidak membatalkan rilis. Replay mengembalikan ID awal. Trafik usang tidak tampil sebagai nol.
- **AC-3**: Preview tidak membuat job. Deploy memakai digest yang ditinjau. Sesudah koneksi putus, operator dapat menemukan kembali ID, trafik per revisi dan langkah aman tanpa mengulang efek.

## Options considered

### Option 1: CLI memakai API dan melanjutkan inspeksi berdasarkan ID

**Pros**: Putus terminal tidak mengubah siklus rilis. (basis: PRD 04, CLI-03, CLI-04, CLI-05)

**Cons**: Pemanggil menyimpan kunci dan ID operasi.

### Option 2: Koneksi terminal mengendalikan pekerjaan

**Pros**: Implementasi pemantauan singkat. (basis: perbandingan terhadap PRD 04)

**Cons**: Putus jaringan memberi hasil akhir yang ambigu.

## Decision

**Chosen option**: Option 1, CLI memakai API dan melanjutkan inspeksi berdasarkan ID. (basis: PRD 04, CLI-03, CLI-04, CLI-05)

`mandor deploy -f mandor.yaml --dry-run` menampilkan digest, diff, dampak trafik, kebutuhan resource, status pemulihan dan preview_id. Terapkan hasil tinjauan dengan `mandor deploy --preview-id ID_PREVIEW --wait`. Tolak konflik --project dan --env dengan manifest. Produksi eksplisit, --yes tidak melompati validasi. Mode noninteraktif tanpa konfirmasi wajib gagal. --idempotency-key dipakai ulang hanya untuk isi sama. --wait mengamati hingga terminal atau --timeout. deployment inspect membaca ulang. Cancel eksplisit, scale, logs, drain dan rollback diaktifkan saat kemampuan M3 tersedia.

## Rationale

Putus terminal tidak mengubah siklus rilis. Pilihan ini penting pada M2 karena membuat hasil rilis dapat diperiksa lagi setelah jaringan terputus. Koneksi terminal mengendalikan pekerjaan juga layak dipertimbangkan. Putus jaringan memberi hasil akhir yang ambigu.

## Feature design

| Exit code | Arti |
| --- | --- |
| `0` | Operasi baca selesai, job diterima, atau deployment sukses jika memakai `--wait`. |
| `1` | Error internal yang belum diklasifikasikan. |
| `2` | Argumen, manifest atau konfigurasi tidak valid. |
| `3` | Autentikasi, izin atau persetujuan wajib belum terpenuhi. |
| `4` | Identitas target, versi, preview atau kapasitas bermasalah sebelum eksekusi. |
| `5` | Manager tidak terjangkau, timeout atau hasil akhir belum diketahui. |
| `6` | Deployment gagal, dibatalkan atau dipulihkan melalui rollback otomatis. |

**Sumber preview.** POST /api/v1/services/{id}/drafts dengan manifest dan izin draft mengembalikan 201, draft_id, draft_version dan ETag. Preview menerima tepat satu bentuk, yaitu pasangan draft_id dan draft_version atau manifest lokal lengkap. Bentuk kedua memvalidasi dengan Core lalu menyimpan preview tetap tanpa menulis draft pengguna. Uji kesetaraan kedua jalur dan penolakan bila bentuk bercampur.

**Replay B02 dan pengujian kehilangan respons.** Sebelum submit, klien menyimpan rekaman lokal terlindung per aktor dan instalasi berisi target, preview_id, If-Match, alasan tersanitasi yang sama dengan kiriman dan Idempotency-Key. Tanpa nilai secret atau token akses. Setelah restart CLI atau muat ulang browser, pastikan aktor sama dan kirim ulang permintaan identik tanpa preview baru. Manager memeriksa hak saat ini lalu hasil idempotensi sebelum expiry preview dan versi. Selama 24 jam hasil commit lama tetap berlaku. Jika tidak ada bukti dan preview habis, minta preview serta konfirmasi baru. Hapus rekaman setelah ID tersimpan atau batas replay berlalu.

### Pemantauan dan konfirmasi lintas fase

Saat fitur M3 tersedia, tampilkan perbedaan versi rute aktif dan tujuan pada pembatalan [SCP-0029](../mandor-manager/0006-pemulihan-rilis.md). Jangan laporkan sukses sebelum hasil terminal. Untuk drain [SCP-0032](../mandor-manager/0008-drain-worker.md), sertakan versi inventaris dari simulasi yang dikonfirmasi. Jika dampak berubah, tampilkan konflik dan minta pratinjau baru.

Pada P1, tampilkan sumber Git, build_id, digest dan pengusul manusia sesuai [SCP-0043](../mandor-manager/0010-persetujuan-produksi.md). Preview baru harus mempertahankan ikatan ke asal. Perlihatkan keputusan Manager ketika pemilik token mencoba menyetujui sendiri atau ketika SHA berubah. Gunakan exit code CLI-05 dan pertahankan format JSON tanpa nilai token.

### Rilis dan diagnosis dari terminal

Gunakan proyek, environment dan layanan yang sudah dibuat di Console. Untuk menguji perubahan tag, gunakan ID dari langkah pertama secara eksplisit.

```bash
mandor deploy -f mandor.yaml --dry-run
mandor deploy --preview-id ID_PREVIEW --wait
mandor deployment inspect ID_DEPLOYMENT --output json
```

Ganti kedua ID dengan hasil aktual. Bentuk `deploy -f` tanpa dry run membuat preview baru dan perlu konfirmasi baru. Tolak manifest non-HTTP atau stateful dengan lokasi bidang dan alasan. Preview menyatakan target rollback, mode, alasan, ketersediaan digest, kapasitas, versi secret dan referensi bukti skema dari Manager. Tampilkan status terblokir beserta alasan jika belum ada revisi sehat. Manager tetap menentukan apakah rilis pertama diizinkan.

`mandor status APP --project PROYEK --env LINGKUNGAN` dan `mandor deployment inspect ID` menyajikan `traffic`, `diagnosis` dan `rollback` dari Manager dalam teks serta JSON. Pertahankan urutan informasi yang sama dengan [Console](../mandor-console/0003-linimasa-https.md). Sebutkan revisi dan slot, waktu pengamatan, perbedaan kondisi proses, probe, rute dan respons pengguna, hasil uji baca, alasan dan tindakan berizin. Pisahkan user, synthetic dan probe. Pada jendela lima menit, laporan hilang atau lebih tua dari 15 detik diberi waktu terakhir atau label belum tersedia. Hanya laporan lengkap dan segar dapat menyatakan nol.

Pada T29, ukur diagnosis dari satu perintah dengan protokol §01. Saat Manager menahan pergantian karena uji baca gagal meski readiness 200, tampilkan bukti serta saran aman. Eksekusi rollback M3 selalu memeriksa bukti terkini di Manager.

**Data model sketch** dan **State transitions**

Preview → konfirmasi → 202 → pengamatan → terminal atau hasil belum diketahui. Tidak ada mutasi langsung pada socket.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| mandor deploy dan deployment inspect | Lokal atau integrasi | manifest atau preview_id, context, kunci | ID, status, digest, traffic, diagnosis, rollback, exit code | Sesi CLI, server dan environment ditampilkan sebelum mutasi. Data JSON ke stdout, diagnostik ke stderr. | Hilang 202 sebelum ID diketahui menampilkan kunci dan instruksi replay identik. Setelah ID diketahui tampilkan ID untuk inspeksi. Jangan membuat kunci baru. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| mandor deploy dan deployment inspect | ID, status, digest, traffic, diagnosis, rollback, exit code | Respons preview dan deployment Manager, status terminal dan timeout lokal sesuai CLI-05 |
| Verifikasi | transkrip rilis dengan ID preview yang sama | Bukti B01–B05 untuk T22, T23, T24, T29. Saat penerimaan, sertakan candidate_id, kasus, putaran dan hasil klien serta inventaris sebelum dan sesudah yang telah disaring. |

**Key invariants** · Target ambigu gagal sebelum mutasi. Putus pemantauan tidak membatalkan rilis. Replay mengembalikan ID awal. Trafik usang tidak tampil sebagai nol.

**Security model** · Sesi CLI, server dan environment ditampilkan sebelum mutasi. Data JSON ke stdout, diagnostik ke stderr.

**Failure modes** · Hilang 202 sebelum ID diketahui menampilkan kunci dan instruksi replay identik. Setelah ID diketahui tampilkan ID untuk inspeksi. Jangan membuat kunci baru.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan ID, status, digest, exit code sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Gunakan manifest lokal dan pasangan draft identik secara terpisah. Bandingkan digest, kelayakan rollback dan hasil HTTPS sesudah satu konfirmasi. Tolak kombinasi dua bentuk input.
- AC-2 · Hilangkan 202 lalu panggil ulang dengan kunci yang sama. Uji timeout, putus pemantauan dan JSON satu objek. Bandingkan laporan tanpa pengguna dengan laporan yang hilang.
- AC-3 · T22–T24 · Pindahkan tag sesudah dry run, lalu gunakan ID preview semula. Cocokkan digest dan trafik dua revisi di terminal dan Console. Hilangkan respons 202, tutup terminal dan ulangi kiriman identik. Periksa satu ID dan satu efek. Pada M3, cabut secret target dan periksa penolakan rollback otomatis.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-cli/0002-deploy-terminal.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0025 | Cocokkan target HTTP stateless dengan manifest | penolakan target ambigu atau di luar pilot | AC-1 | 1 |
| B02 | B01 | Terapkan ID preview dan tampilkan kelayakan rollback | digest yang ditinjau dan satu respons 202 | AC-1 | 2 |
| B03 | B02 | Pantau rilis dan tampilkan diagnosis per revisi | status, trafik, bukti pemulihan dan ID operasi | AC-1 | 3 |
| B04 | B03 | Uji replay, tag berpindah dan JSON saat data usang | kode keluar dan hasil kedua klien setara | AC-2 | 1 |
| B05 | B04 | Jalankan contoh preview sampai inspeksi ulang | transkrip rilis dengan ID preview yang sama | AC-3 | 1 |

## Consequences

**Positive** · Putus terminal tidak mengubah siklus rilis.

**Negative / tradeoffs** · Pemanggil menyimpan kunci dan ID operasi.

**Neutral** · CLI menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan transkrip rilis dengan ID preview yang sama dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 04, CLI-03, CLI-04, CLI-05, CLI-06, DX-01, OBS-04, REL-04, REL-05 dan [SCP-0026](../../scope/mandor-cli/scope.md#scp-0026).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
