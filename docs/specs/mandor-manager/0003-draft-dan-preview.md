# 0003. Mengunci digest dari draft proyek

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi. Preview tetap per versi draft menjadi pendekatan yang diusulkan. Persetujuan merujuk isi yang sepenuhnya ditinjau.

[SCP-0018](../../scope/mandor-manager/scope.md#scp-0018) · M2 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 08, 11, 16, 21, 24, APP-01, APP-02, BLD-01, SPEC-02, API-01, REL-05<br>
Prasyarat teknis · [SCP-0015](../mandor-console/0001-status-pertama.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-core/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi.

Target M2 memerlukan bukti pada batas komponen ini. Preview mengunci digest selama lima menit. Kelayakan rollback menampilkan target, alasan dan bukti pemilik ERP. Perubahan bukti memerlukan peninjauan ulang.

## Requirements

**User stories**

Sebagai operator, saya ingin mengunci digest dari draft proyek. Saya perlu memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi.

**Acceptance criteria**

- **AC-1**: Kedua bentuk input menghasilkan digest, diff, kebutuhan puncak dan kelayakan rollback yang sama untuk isi dan kondisi identik. Tidak ada reservasi atau deployment.
- **AC-2**: Manager menolak dua bentuk input sekaligus, layanan di luar HTTP stateless, edit usang, referensi lintas environment dan platform yang tidak sesuai.
- **AC-3**: Preview mengunci digest selama lima menit. Kelayakan rollback menampilkan target, alasan dan bukti pemilik ERP. Perubahan bukti memerlukan peninjauan ulang.

## Options considered

### Option 1: Preview tetap per versi draft

**Pros**: Persetujuan merujuk isi yang sepenuhnya ditinjau. (basis: PRD 08, 16, 21, 24)

**Cons**: Draft dan preview perlu dibersihkan terpisah.

### Option 2: Resolusi tag saat eksekusi

**Pros**: Mengurangi penyimpanan sementara. (basis: perbandingan terhadap PRD 08)

**Cons**: Perubahan tag dapat mengganti isi setelah ditinjau.

## Decision

**Chosen option**: Option 1, Preview tetap per versi draft. (basis: PRD 08, 16, 21, 24)

Pemilik membuat proyek, environment, aplikasi dan service. POST /projects/{id}/environments serta /projects/{id}/applications menerima slug dan nama. POST /services memeriksa pasangan dalam proyek. PUT /services/{id}/drafts/{draft_id} memakai If-Match dan menyimpan YAML tervalidasi. Preview memeriksa registry publik atau privat, namespace, platform, kuota, CPU, RAM, label, port dan surge dengan simulasi penempatan yang diperbarui di SCP-0021. Pembuatan preview tidak memesan kapasitas. Tag dicatat untuk informasi, deployment memakai digest tersimpan.

## Rationale

Persetujuan merujuk isi yang sepenuhnya ditinjau. Pilihan ini penting pada M2 karena memberi pengguna kesempatan meninjau tujuan dan perbedaan konfigurasi. Resolusi tag saat eksekusi juga layak dipertimbangkan. Perubahan tag dapat mengganti isi setelah ditinjau.

## Feature design

**Sumber preview.** POST /api/v1/services/{id}/drafts dengan manifest dan izin draft mengembalikan 201, draft_id, draft_version dan ETag. Preview menerima tepat satu bentuk, yaitu pasangan draft_id dan draft_version atau manifest lokal lengkap. Kembalikan 422 untuk input kosong, pasangan tidak lengkap atau bentuk campuran. Bentuk kedua memvalidasi dengan Core lalu menyimpan preview tetap tanpa menulis draft pengguna. Uji kesetaraan kedua jalur dan penolakan bila bentuk bercampur.

### Pemilik pemeriksaan dan bukti

Pada B01 dan B04 simpan versi pemeriksaan layanan di Manager. GET dan PUT `/api/v1/services/{id}/release-checks` mengikuti SCP-0008. Ambil environment dari service. Batasi perubahan pada pemilik ERP yang berizin eksplisit. Audit aktor, waktu dan alasan serta tolak edit usang dengan 412. Simpan riwayat aditif termasuk pencabutan. Uji baca menggunakan path relatif pada rute layanan, parameter waktu terbatas dan kriteria hasil tanpa data sensitif. Pengguna draft tidak dapat mengesahkan skema atau mengganti uji melalui manifest. Ikat versi uji pada preview, deployment dan persetujuan. Uji penolakan lintas proyek serta perubahan versi uji antara preview dan eksekusi di B05.

### Kelayakan rollback sejak preview

P0 menerima layanan HTTP stateless. Tolak proses latar dan beban stateful dengan 422 beserta alasan sebelum membuat job. Simpan isi yang ditinjau selama lima menit. Pada CLI, gunakan `mandor deploy --preview-id ID_PREVIEW --wait` setelah dry run. Menjalankan `deploy -f` kembali membuat preview baru dan dapat memilih digest lain.

Untuk layanan yang sudah berjalan, pilih revisi sehat terakhir yang terbukti. Tampilkan lokasi digest pada Worker yang memenuhi syarat atau kebutuhan pull, versi secret tujuan, kapasitas pengganti serta bukti kompatibilitas skema. Pemilik ERP mencatat bukti di Manager dengan identitas pemilik, waktu, batas berlaku, environment, pasangan revisi atau digest dan versi skema. Periksa masa berlaku dan pencabutan. Sebelum revisi baru mendapat ID, gunakan digest kandidat. Klaim dalam YAML tidak mengesahkan kompatibilitas.

Kembalikan `rollback` berisi `mode`, `target_revision_id`, `reasons` dan `evidence_id`. Gunakan null dengan alasan untuk target atau bukti yang belum tersedia. Pilih `automatic` jika seluruh syarat termasuk izin dan kebijakan terpenuhi, `manual` jika kompatibilitas belum terbukti atau memerlukan prosedur pemilik, dan `blocked` jika sasaran tidak dapat dipakai atau belum ada. Pada rilis pertama, jelaskan mengapa belum ada target untuk kembali. Nilai ini mengatur pemulihan. Tahan deploy jika kebijakan mewajibkan pemulihan otomatis dan syaratnya belum terpenuhi. Penilaian tidak memberi izin eksekusi. Untuk permintaan baru, periksa ulang sebelum deploy, promosi maupun pemulihan. Bila penilaian yang ditinjau berubah, minta peninjauan ulang. Replay sah tetap mengikuti [SCP-0025](0005-rilis-dua-slot/index.md).

**Data model sketch** dan **State transitions**

Draft berversi → preview tetap → terpakai atau kedaluwarsa. previews memiliki actor_id, service_id, draft_version opsional, hasil penilaian rollback, expires_at, registry, namespace, tag opsional, digest, platform, resolved_at, diff_hash dan versi konfigurasi.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/services/{id}/preview | POST | pasangan draft_id dan draft_version atau manifest lokal lengkap | preview_id, digest, diff, kapasitas, rollback dan waktu habis | Developer sesuai proyek. Pull privat hanya baca repository diizinkan memakai referensi credential proyek yang dipisahkan per environment. | 422 platform atau bidang salah, 409 target berubah, 412 edit usang. Registry tidak tersedia menahan preview. Coba ulang tanpa mengubah service aktif. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/services/{id}/preview | preview_id, digest, diff, kapasitas, rollback dan waktu habis | Manager membentuk UUIDv7 dan tenggat UTC tambah lima menit. Digest dari registry. Diff terhadap revisi aktif. Kebutuhan dari manifest dan reservasi. Penilaian rollback dari riwayat rilis, inventaris, versi secret dan bukti ERP. |
| Verifikasi | contoh preview dan alasan peninjauan ulang | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T03, T22, T24 |

**Key invariants** · Manager menolak dua bentuk input sekaligus, layanan di luar HTTP stateless, edit usang, referensi lintas environment dan platform yang tidak sesuai.

**Security model** · Developer sesuai proyek. Pull privat hanya baca repository diizinkan memakai referensi credential proyek yang dipisahkan per environment.

**Failure modes** · 422 platform atau bidang salah, 409 target berubah, 412 edit usang. Registry tidak tersedia menahan preview. Coba ulang tanpa mengubah service aktif.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan preview_id, digest, diff, kapasitas, rollback dan waktu habis sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Bandingkan manifest lokal dan draft berversi yang identik. Hitung job serta reservasi sebelum dan setelah preview. Periksa juga rilis pertama tanpa target rollback.
- AC-2 · Kirim dua bentuk sekaligus, lalu satu layanan latar. Ulangi dengan ETag usang, referensi lintas environment dan platform berbeda. Pastikan setiap penolakan menunjukkan bidang atau konflik yang sesuai.
- AC-3 · T03, T22, T24 · Geser tag setelah dry run. Dengan preview_id asli periksa bahwa digest tetap. Biarkan preview lain kedaluwarsa sebelum dipakai. Ubah bukti skema setelah preview ketiga dan pastikan penilaian lama tidak berlaku untuk eksekusi baru.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0003-draft-dan-preview.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0015 | Migrasikan draft dan preview | versi draft per service | AC-1 | 1 |
| B02 | B01 | Hubungkan proyek hingga draft dengan ETag | struktur environment terisolasi | AC-1 | 2 |
| B03 | B02 | Resolusi registry dan validasi platform | digest serta metadata tetap | AC-1 | 2 |
| B04 | B03 | Hitung diff, kebutuhan puncak dan kelayakan rollback | target, mode dan bukti tanpa reservasi | AC-1 | 3 |
| B05 | B04 | Uji dua tab, dua input, batas HTTP dan tag berubah | konflik, penolakan dan digest tetap | AC-2 | 2 |
| B06 | B05 | Uji kedaluwarsa serta perubahan bukti dan tulis contoh | contoh preview dan alasan peninjauan ulang | AC-3 | 1 |

## Consequences

**Positive** · Persetujuan merujuk isi yang sepenuhnya ditinjau.

**Negative / tradeoffs** · Draft dan preview perlu dibersihkan terpisah.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan contoh preview dan alasan peninjauan ulang dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 08, 11, 16, 21, 24, APP-01, APP-02, BLD-01, SPEC-02, API-01, REL-05 dan [SCP-0018](../../scope/mandor-manager/scope.md#scp-0018).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
