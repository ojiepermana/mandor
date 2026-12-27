# 0002. Merilis dari terminal dan melanjutkan pemantauan

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Membuat hasil rilis dapat diperiksa lagi setelah jaringan terputus. CLI memakai API dan melanjutkan inspeksi berdasarkan ID menjadi pendekatan yang diusulkan. Putus terminal tidak mengubah siklus rilis.

[SCP-0026](../../scope/mandor-cli/scope.md#scp-0026) · M2 · P0 · mandor-cli · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 04, CLI-03, CLI-04, CLI-05, CLI-06  
Prasyarat teknis · [SCP-0025](../mandor-manager/0005-rilis-dua-slot/index.md).  
Area sasaran · `crates/mandor-cli/`, `crates/mandor-client/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim CLI menangani bagian ini di `mandor-cli`. Membuat hasil rilis dapat diperiksa lagi setelah jaringan terputus.

Target M2 memerlukan bukti pada batas komponen ini. Preview tidak membuat job, kehilangan respons dapat dipulihkan dan penghentian pemantauan tidak membatalkan rilis.

## Requirements

**User stories**

Sebagai pengguna terminal, saya ingin merilis dari terminal dan melanjutkan pemantauan. Tujuan saya adalah membuat hasil rilis dapat diperiksa lagi setelah jaringan terputus.

**Acceptance criteria**

- **AC-1**: Dari fixture bagian 24, preview tidak mengubah service dan deploy --wait berakhir pada HTTPS dari dua replica.
- **AC-2**: Putus pemantauan tidak membatalkan rilis. Replay mengembalikan ID awal dan target ambigu gagal sebelum mutasi.
- **AC-3**: Preview tidak membuat job, kehilangan respons dapat dipulihkan dan penghentian pemantauan tidak membatalkan rilis.

## Options considered

### Option 1: CLI memakai API dan melanjutkan inspeksi berdasarkan ID

**Pros**: Putus terminal tidak mengubah siklus rilis. (basis: PRD 04, CLI-03, CLI-04, CLI-05)

**Cons**: Pemanggil menyimpan kunci dan ID operasi.

### Option 2: Koneksi terminal mengendalikan pekerjaan

**Pros**: Implementasi pemantauan singkat. (basis: perbandingan terhadap PRD 04)

**Cons**: Putus jaringan memberi hasil akhir yang ambigu.

## Decision

**Chosen option**: Option 1, CLI memakai API dan melanjutkan inspeksi berdasarkan ID. (basis: PRD 04, CLI-03, CLI-04, CLI-05)

deploy -f mandor.yaml --dry-run menampilkan digest, diff, trafik, resource dan preview_id. deploy --preview-id ID mengirim keputusan, bentuk -f tanpa dry run menggabungkan preview dan konfirmasi. Tolak konflik --project dan --env dengan manifest. Produksi eksplisit, --yes tidak melompati validasi. Mode noninteraktif tanpa konfirmasi wajib gagal. --idempotency-key dipakai ulang hanya untuk isi sama. --wait mengamati hingga terminal atau --timeout. deployment inspect membaca ulang. Cancel eksplisit, scale, logs, drain dan rollback diaktifkan saat kemampuan M3 tersedia.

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

**Data model sketch** dan **State transitions**

Preview → konfirmasi → 202 → pengamatan → terminal atau hasil belum diketahui. Tidak ada mutasi langsung pada socket.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| mandor deploy dan deployment inspect | Lokal atau integrasi | manifest atau preview_id, context, kunci | ID, status, digest, exit code | Sesi CLI, server dan environment ditampilkan sebelum mutasi. Data JSON ke stdout, diagnostik ke stderr. | Hilang 202 sebelum ID diketahui menampilkan kunci dan instruksi replay identik. Setelah ID diketahui tampilkan ID untuk inspeksi. Jangan membuat kunci baru. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| mandor deploy dan deployment inspect | ID, status, digest, exit code | Respons preview dan deployment Manager, status terminal dan timeout lokal sesuai CLI-05 |
| Verifikasi | referensi rilis dari fixture | Bukti B01, B02, B03, B04 dan bukti lokal terkait T22, T23, T24 |

**Key invariants** · Putus pemantauan tidak membatalkan rilis. Replay mengembalikan ID awal dan target ambigu gagal sebelum mutasi.

**Security model** · Sesi CLI, server dan environment ditampilkan sebelum mutasi. Data JSON ke stdout, diagnostik ke stderr.

**Failure modes** · Hilang 202 sebelum ID diketahui menampilkan kunci dan instruksi replay identik. Setelah ID diketahui tampilkan ID untuk inspeksi. Jangan membuat kunci baru.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan ID, status, digest, exit code sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Hubungkan parser dan deteksi konflik. Periksa target eksplisit dari manifest.
- AC-2 · Hilangkan 202 lalu panggil ulang dengan kunci sama. Uji timeout dan JSON satu objek.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T22, T23, T24. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-cli/0002-deploy-terminal.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0025 | Hubungkan parser dan deteksi konflik | target eksplisit dari manifest | AC-1 | 1 |
| B02 | B01 | Hubungkan preview serta konfirmasi | ringkasan dan satu 202 | AC-1 | 2 |
| B03 | B02 | Pantau deployment dan inspeksi ulang | status terminal atau ID pemulihan | AC-1 | 2 |
| B04 | B03 | Uji respons hilang dan mode mesin | JSON serta exit code terverifikasi | AC-2 | 1 |
| B05 | B04 | Tulis contoh terminal yang dapat diulang | referensi rilis dari fixture | AC-3 | 1 |

## Consequences

**Positive** · Putus terminal tidak mengubah siklus rilis.

**Negative / tradeoffs** · Pemanggil menyimpan kunci dan ID operasi.

**Neutral** · CLI menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan referensi rilis dari fixture dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 04, CLI-03, CLI-04, CLI-05, CLI-06 dan [SCP-0026](../../scope/mandor-cli/scope.md#scp-0026).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
