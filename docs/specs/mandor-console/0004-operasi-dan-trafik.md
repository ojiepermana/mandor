# 0004. Mendiagnosis rilis dan menjalankan perawatan melalui Console

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menyatukan bukti gangguan, tindakan rilis, host dan trafik. Panel diagnosis terhubung ke tindakan berizin menjadi pendekatan yang diusulkan. Operator dapat menjelaskan keputusan dari bukti slot.

[SCP-0034](../../scope/mandor-console/scope.md#scp-0034) · M3 · P0 · mandor-console · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 03, 20, 25, US-02, US-03, UI-03, UI-05, OBS-02  
Prasyarat teknis · [SCP-0032](../mandor-manager/0008-drain-worker.md), [SCP-0033](../mandor-manager/0009-telemetri-pilot.md).  
Area sasaran · `apps/mandor-console/`, `packages/mandor-sdk/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Menyatukan bukti gangguan, tindakan rilis, host dan trafik.

Target M3 memerlukan bukti pada batas komponen ini. Operator dapat memilih rollback, membaca log tersaring dan meninjau drain tanpa akses shell.

## Requirements

**User stories**

Sebagai operator, saya ingin mendiagnosis rilis dan menjalankan perawatan melalui Console. Tujuan saya adalah menyatukan bukti gangguan, tindakan rilis, host dan trafik.

**Acceptance criteria**

- **AC-1**: Operator dapat menemukan slot gagal, versi yang melayani pengguna dan jalur pemulihan tanpa SSH.
- **AC-2**: Tindakan berbahaya menyebut target, kehilangan baris bertanda dan nilai stale tidak menjadi nol.
- **AC-3**: Operator dapat memilih rollback, membaca log tersaring dan meninjau drain tanpa akses shell.

## Options considered

### Option 1: Panel diagnosis terhubung ke tindakan berizin

**Pros**: Operator dapat menjelaskan keputusan dari bukti slot. (basis: PRD 03, 20, 25, US-02)

**Cons**: Banyak state perlu dihapus saat berpindah proyek.

### Option 2: Tautan ke log eksternal

**Pros**: Layar utama lebih sederhana. (basis: perbandingan terhadap PRD 03)

**Cons**: Operator harus menyandingkan konteks sendiri.

## Decision

**Chosen option**: Option 1, Panel diagnosis terhubung ke tindakan berizin. (basis: PRD 03, 20, 25, US-02)

/overview mengurutkan insiden, deployment aktif, node offline dan TLS dekat habis. /deployments membuka alasan gagal, probe, diff, aksi cancel, retry manual, rollback dan konfirmasi risiko Recreate. /projects memuat scale dan hapus dengan slug. /nodes menampilkan aktual dibanding reservasi, label, versi, heartbeat dan pratinjau drain. /traffic membandingkan snapshot per Gateway. Logs menyediakan pause, cari dan unduh teredaksi. Grafik kapasitas, durasi dan error memakai bar serta line dengan tabel pendamping.

## Rationale

Operator dapat menjelaskan keputusan dari bukti slot. Pilihan ini penting pada M3 karena menyatukan bukti gangguan, tindakan rilis, host dan trafik. Tautan ke log eksternal juga layak dipertimbangkan. Operator harus menyandingkan konteks sendiri.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellApp, Page, tabel, tombol dan dialog dari subpath publik. Saat memuat, pertahankan judul dan target. Bedakan daftar kosong, 403 dan banner Terputus dengan waktu terakhir. Konflik 409 atau 412 memperlihatkan diff dan pilihan muat ulang. Simpan draft nonrahasia saja. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

### Menjelaskan tindakan yang tertahan

Jika ACK hilang, tampilkan versi yang dituju dan yang terbukti aktif per Gateway, jumlah slot yang dilindungi dan alasan pembatalan belum selesai menurut [SCP-0029](../mandor-manager/0006-pemulihan-rilis.md). Pada drain [SCP-0032](../mandor-manager/0008-drain-worker.md) tampilkan reservasi tertunda dan perubahan dampak. Respons 409 membersihkan persetujuan lama dan membuka kembali pratinjau. Tahan izin perawatan hingga semua syarat terpenuhi.

**Data model sketch** dan **State transitions**

Signal berdasarkan project_id dan environment_id. Dialog pratinjau → konfirmasi → job → hasil. Muat ulang setelah perubahan scope.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/deployments/{id} | GET | deployment_id, scope | status slot, penyebab, aksi dan versi aktif | Operator sesuai matriks. Hanya log tersanitasi dan izin infrastruktur eksplisit untuk drain lintas proyek. | Jika aksi berubah saat dialog terbuka, tampilkan diff dan minta ulang. Gangguan stream tidak menghalangi inspeksi REST. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/deployments/{id} | status slot, penyebab, aksi dan versi aktif | SDK atas langkah rilis, ACK, inventaris dan alert. Aksi dari allowed_actions Manager |
| Verifikasi | panduan operator Console | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T06, T13, T14 |

**Key invariants** · Tindakan berbahaya menyebut target, kehilangan baris bertanda dan nilai stale tidak menjadi nol.

**Security model** · Operator sesuai matriks. Hanya log tersanitasi dan izin infrastruktur eksplisit untuk drain lintas proyek.

**Failure modes** · Jika aksi berubah saat dialog terbuka, tampilkan diff dan minta ulang. Gangguan stream tidak menghalangi inspeksi REST.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan status slot, penyebab, aksi dan versi aktif sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Hubungkan ringkasan dan grafik. Periksa insiden terurut dengan tabel pembanding.
- AC-2 · Gunakan keyboard untuk membatalkan dialog dan pulihkan gangguan log saat drain.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T06, T13, T14. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0004-operasi-dan-trafik.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0032, SCP-0033 | Hubungkan ringkasan dan grafik | insiden terurut dengan tabel pembanding | AC-1 | 1 |
| B02 | B01 | Lengkapi dialog rilis dan layanan | aksi aman dari bukti tiap slot | AC-1 | 2 |
| B03 | B02 | Hubungkan node, drain dan trafik | simulasi perawatan di layar | AC-1 | 2 |
| B04 | B03 | Lengkapi kendali log | pause, pencarian dan unduhan tersaring | AC-1 | 2 |
| B05 | B04 | Uji gangguan dan aksesibilitas | fokus dan data stale benar | AC-2 | 1 |
| B06 | B05 | Catat jalur diagnosis | panduan operator Console | AC-3 | 1 |

## Consequences

**Positive** · Operator dapat menjelaskan keputusan dari bukti slot.

**Negative / tradeoffs** · Banyak state perlu dihapus saat berpindah proyek.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan operator Console dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 03, 20, 25, US-02, US-03, UI-03, UI-05, OBS-02 dan [SCP-0034](../../scope/mandor-console/scope.md#scp-0034).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
