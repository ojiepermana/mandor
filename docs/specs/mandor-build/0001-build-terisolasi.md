# 0001. Menghasilkan digest dari satu commit tepercaya

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengisolasi pembuatan image dari Worker dan kredensial produksi. Build terisolasi dengan satu digest hasil registry menjadi pendekatan yang diusulkan. Staging dan produksi dapat menelusuri commit yang sama.

[SCP-0042](../../scope/mandor-build/scope.md#scp-0042) · M4 · P1 · mandor-build · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 04, 16, 25, CLI-01, BLD-02, BLD-03, OBS-01<br>
Prasyarat teknis · [SCP-0041](../_root/0007-pilot-internal/index.md).<br>
Area sasaran · `crates/mandor-build/`, `crates/mandor-manager/`, `deploy/systemd/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim Runtime menangani bagian ini di `mandor-build`. Mengisolasi pembuatan image dari Worker dan kredensial produksi.

Target M4 memerlukan bukti pada batas komponen ini. Delivery berulang memberi satu build. Bila HEAD berganti, hasil lama dengan digest sama tetap Superseded. Kegagalan push mempertahankan rilis aktif dan operator dapat menelusuri asal image.

## Requirements

**User stories**

Sebagai operator, saya ingin menghasilkan digest dari satu commit tepercaya. Tujuan saya adalah mengisolasi pembuatan image dari Worker dan kredensial produksi.

**Acceptance criteria**

- **AC-1**: Dua delivery identik menghasilkan satu build dan satu digest yang dapat dipromosikan ke kedua environment.
- **AC-2**: Webhook lama dan hasil build terlambat tidak menimpa kandidat terkini meski digest sama. PR eksternal, signature tidak sah dan cabut akses push tidak mengubah produksi. Log tetap teredaksi.
- **AC-3**: Delivery berulang memberi satu build. Bila HEAD berganti, hasil lama dengan digest sama tetap Superseded. Kegagalan push mempertahankan rilis aktif dan operator dapat menelusuri asal image.

## Options considered

### Option 1: Build terisolasi dengan satu digest hasil registry

**Pros**: Staging dan produksi dapat menelusuri commit yang sama. (basis: PRD 04, 16, 25, CLI-01)

**Cons**: Host build dan cache memerlukan kuota sendiri.

### Option 2: Mengandalkan CI eksternal saja

**Pros**: Tidak perlu menyediakan host build. (basis: perbandingan terhadap PRD 04)

**Cons**: Riwayat Git dan kegagalan tidak dikelola Mandor.

## Decision

**Chosen option**: Option 1, Build terisolasi dengan satu digest hasil registry. (basis: PRD 04, 16, 25, CLI-01)

Verifikasi tanda tangan webhook GitHub pada byte asli memakai pustaka teruji sebelum parsing. Cocokkan repo dan branch, deduplikasi delivery_id, abaikan PR eksternal. Checkout tepat commit SHA. Perubahan path aplikasi atau dependensi bersama memicu build. Tolak context di luar checkout. mandor build join dan build start memakai peran khusus pada VM terpisah dengan egress terbatas. Buktikan dukungan Dockerfile Kiri Forge lebih dulu. Batasi 20 menit dan kuota CPU, RAM, log serta cache per proyek dari profil build yang wajib diisi. Push memakai hak tulis terbatas, baca ulang digest dari registry dan periksa sumber sebelum menautkan ke draft. Catat ukuran image, durasi serta log teredaksi terpisah.

## Rationale

Dua commit dapat menghasilkan image yang sama. Identitas sumber dan pembacaan HEAD membedakan persetujuan untuk kedua commit. Ketika penyedia Git tidak dapat dihubungi, promosi Git harus menunggu.

## Feature design

### Urutan commit yang boleh dipromosikan

Untuk setiap build Git, bekukan identitas integrasi, repository, branch, commit SHA dan build_id. Tambahkan digest hasil verifikasi registry saat push berhasil. Urutan kedatangan webhook, jam commit dan kesamaan digest tidak menentukan commit terbaru. Baca HEAD branch langsung dari penyedia terkonfigurasi setelah memeriksa event dan sekali lagi sebelum mengaitkan hasil build ke draft.

Simpan observasi HEAD dengan versi lokal per branch. Dalam transaksi pengaitan, kunci catatan branch, periksa versinya serta versi draft. Bila versi lokal berubah, baca ulang HEAD sebelum mencoba lagi. Tandai hasil dengan SHA berbeda sebagai Superseded dan jangan ganti draft atau rilis aktif. Jika sumber tidak tersedia atau ambigu, tahan promosi sampai ada bukti baru. [SCP-0043](../mandor-manager/0010-persetujuan-produksi.md) memeriksa HEAD kembali saat eksekusi.

**Data model sketch** dan **State transitions**

Webhook unik per sumber dan delivery_id. Build queued → checkout → building → published, failed atau Superseded. Satu hasil berisi SHA, hash konfigurasi, builder_id dan digest.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/integrations/github/events | POST | delivery_id, signature, payload asli | build_id, tahap, exit code, digest | Hanya host build mendapat kredensial push. Tidak ada key produksi atau socket Worker. Batasi laju webhook per integrasi. | Duplikat mengembalikan ID lama. Gagal push, verifikasi atau build menahan deploy. Commit lebih baru menggugurkan kandidat branch lama tanpa membatalkan produksi aktif. Forge gagal berarti gunakan image eksternal untuk kontinuitas dan tahan penerimaan fitur. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/integrations/github/events | build_id, tahap, exit code, digest | Event GitHub terverifikasi, commit hasil checkout, catatan Agent build dan manifest registry |
| Pilih hasil build | Identitas sumber dan alasan penahanan | Integrasi dan branch terdaftar, HEAD dari penyedia Git, SHA checkout, build_id dari Manager dan digest terverifikasi dari registry. |
| Verifikasi | bukti SHA hingga digest dan produksi tetap saat gagal | Bukti B01, B02, B03, B04, B05, B06 dan bukti lokal terkait T18. Saat penerimaan, catat candidate_id, kasus, putaran, inventaris sebelum dan sesudah serta hasil klien tersanitasi. |

**Key invariants** · Webhook lama dan hasil build terlambat tidak menimpa kandidat terkini meski digest sama. PR eksternal, signature tidak sah dan cabut akses push tidak mengubah produksi. Log tetap teredaksi.

**Security model** · Hanya host build mendapat kredensial push. Tidak ada key produksi atau socket Worker. Batasi laju webhook per integrasi.

**Failure modes** · Duplikat mengembalikan ID lama. Gagal push, verifikasi atau build menahan deploy. Commit lebih baru menggugurkan kandidat branch lama tanpa membatalkan produksi aktif. Forge gagal berarti gunakan image eksternal untuk kontinuitas dan tahan penerimaan fitur.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan build_id, tahap, exit code, digest sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Kirim dua delivery identik. Bandingkan build_id, SHA checkout, hasil registry dan digest yang dipilih untuk staging serta produksi.
- AC-2 · Kirim event B lalu A saat HEAD menunjuk B. Selesaikan A terakhir dengan digest sama. Pastikan hanya B tertaut. Ulangi dengan perubahan dependensi bersama, penyedia tak tersedia, timeout dan push ditolak.
- AC-3 · T18 · Telusuri satu draft dari digest ke build_id dan SHA. Ubah HEAD sebelum promosi lalu cabut hak push dari host build. Pastikan approval lama gugur, kegagalan push terpisah dari hasil Superseded, log tersaring dan digest produksi tetap.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-build/0001-build-terisolasi.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0041 | Migrasikan delivery dan rekaman build | deduplikasi per sumber | AC-1 | 1 |
| B02 | B01 | Pilih SHA dengan event terverifikasi dan HEAD | checkout mengacu pada sumber terdaftar | AC-1 | 2 |
| B03 | B02 | Daftarkan host terpisah dan uji Forge | matriks Dockerfile dan batas host | AC-1 | 2 |
| B04 | B03 | Bangun, push dan verifikasi digest | asal image terbukti | AC-1 | 2 |
| B05 | B04 | Periksa ulang HEAD dan tautkan hasil ke draft | asal build, versi draft dan metrik tersimpan | AC-1 | 3 |
| B06 | B05 | Uji urutan terbalik, timeout dan pencabutan akses | hasil lama ditahan meski digest sama | AC-2 | 2 |
| B07 | B06 | Uji penelusuran commit dan dokumentasikan jalur CI eksternal | bukti SHA hingga digest dan produksi tetap saat gagal | AC-3 | 1 |

## Consequences

**Positive** · Staging dan produksi dapat menelusuri commit yang sama.

**Negative / tradeoffs** · Host build dan cache memerlukan kuota sendiri.

**Neutral** · Runtime menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan prosedur fallback CI eksternal dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 04, 16, 25, CLI-01, BLD-02, BLD-03, OBS-01 dan [SCP-0042](../../scope/mandor-build/scope.md#scp-0042).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
