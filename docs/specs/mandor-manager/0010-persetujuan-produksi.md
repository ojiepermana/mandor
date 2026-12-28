# 0010. Menahan perubahan produksi sampai disetujui pemeriksa kedua

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengikat persetujuan dan otomasi terbatas pada perubahan yang tepat. Permintaan persetujuan terpisah dengan satu keputusan final menjadi pendekatan yang diusulkan. Pemeriksa mengetahui isi persis yang akan dieksekusi.

[SCP-0043](../../scope/mandor-manager/scope.md#scp-0043) · M4 · P1 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 04, 11, 18, IAM-03, CLI-05, IAM-04, REL-05<br>
Prasyarat teknis · [SCP-0041](../_root/0007-pilot-internal/index.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-cli/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim Keamanan menangani bagian ini di `mandor-manager`. Mengikat persetujuan dan otomasi terbatas pada perubahan yang tepat.

Target M4 memerlukan bukti pada batas komponen ini. Perubahan bukti kompatibilitas, versi skema atau target rollback menggugurkan persetujuan lama meski digest tetap. Keputusan baru memerlukan pemeriksa berbeda dan MFA.

## Requirements

**User stories**

Sebagai pengelola akses, saya ingin menahan perubahan produksi sampai disetujui pemeriksa kedua. Tujuan saya adalah mengikat persetujuan dan otomasi terbatas pada perubahan yang tepat.

**Acceptance criteria**

- **AC-1**: Persetujuan sah dapat dipakai lewat preview baru dalam jendela yang sama bila seluruh ikatan, termasuk bukti pemulihan, tetap cocok. Satu persetujuan hanya dapat dikonsumsi sekali.
- **AC-2**: Pemilik token tidak dapat menyetujui usulan token sendiri. Token mesin, keputusan kedua, pencabutan, perubahan secret atau SHA baru meski digest tetap menahan eksekusi.
- **AC-3**: Perubahan bukti kompatibilitas, versi skema atau target rollback menggugurkan persetujuan lama meski digest tetap. Keputusan baru memerlukan pemeriksa berbeda dan MFA.

## Options considered

### Option 1: Permintaan persetujuan terpisah dengan satu keputusan final

**Pros**: Pemeriksa mengetahui isi persis yang akan dieksekusi. (basis: PRD 04, 18, IAM-03, CLI-05)

**Cons**: Pratinjau harus disegarkan saat eksekusi.

### Option 2: Persetujuan terikat ID preview saja

**Pros**: Mudah membandingkan ID. (basis: perbandingan terhadap PRD 04)

**Cons**: Masa lima menit menyulitkan pemeriksaan 24 jam.

## Decision

**Chosen option**: Option 1, Permintaan persetujuan terpisah dengan satu keputusan final. (basis: PRD 04, 18, IAM-03, CLI-05)

Pengusul menyertakan service, digest, hash diff kanonik, alasan, target, versi konfigurasi dan versi secret. Manager menyimpan juga strategi dan target pemulihan sehat yang boleh dipakai otomatis. Pemeriksa manusia berbeda dengan approve eksplisit dan MFA memberi satu keputusan dalam 24 jam. Sebelum eksekusi terbitkan preview baru lima menit, cocokkan semua nilai, hak dan target rollback, lalu konsumsi approval satu kali secara atomik bersama deployment. Perubahan target atau isi menggugurkan keputusan. Rollback manual produksi memerlukan permintaan baru. Token otomasi berumur terbatas memiliki pemilik, scope, expiry dan status revoke. CLI membaca lewat stdin atau penyimpanan aman.

## Rationale

Pembandingan dua ID akun manusia menutup kemungkinan pemilik token memeriksa usulnya sendiri. Ikatan sumber tetap berlaku setelah preview diganti, sehingga masa persetujuan yang lebih panjang tidak mengizinkan promosi commit lain.

## Feature design

Masukkan versi pemeriksaan bisnis dari SCP-0018 dan identitas bukti skema ke hash keputusan. Bila salah satu berubah saat validasi B04, hentikan konsumsi dan minta peninjauan baru. B06 menguji perubahan uji baca dengan digest aplikasi tetap.

### Identitas pengusul dan asal kandidat

Untuk sesi manusia, proposer_id berasal dari actor_id sesi. Untuk otomasi, salin owner_actor_id yang tetap dari catatan token ke proposer_id dan simpan token_id hanya sebagai referensi audit. Pergantian pemilik memerlukan token baru. Tolak token tanpa pemilik manusia aktif yang dapat diverifikasi. Saat memberi keputusan dan saat konsumsi, periksa lagi pemilik, izin, cakupan, masa berlaku dan pencabutan. Hanya sesi manusia dengan MFA dan reviewer_id berbeda dari proposer_id boleh memberi keputusan. Tolak persetujuan oleh pemilik token pengusul sekalipun ia memakai sesi lain.

Untuk asal Git, bekukan pula identitas integrasi, repository, branch, SHA, build_id dan digest dari [SCP-0042](../mandor-build/0001-build-terisolasi.md) pada permintaan. Ketika eksekusi diminta, cocokkan preview baru dengan seluruh nilai yang disetujui dan baca ulang HEAD dari penyedia sebelum transaksi. Di dalam transaksi, kunci catatan branch, permintaan, token jika ada dan target. Periksa versi observasi lokal serta keutuhan semua ikatan sebelum konsumsi. Jika observasi lokal berubah selama pembacaan, ulangi pemeriksaan ke penyedia. Tanpa jawaban yang pasti, tahan eksekusi. Perubahan SHA atau build_id menggugurkan permintaan walau digest sama. Perubahan sesudah konsumsi dicatat sebagai kandidat baru dan tidak membatalkan produksi yang berjalan.

Asal OCI langsung memakai identitas registry dan digest tervalidasi tanpa syarat HEAD. Manager menetapkan jenis asal sejak pembuatan draft. Mengganti asal memerlukan permintaan baru.

### Persetujuan rencana pemulihan

Simpan mode, target, identitas bukti pemilik ERP, environment, pasangan revisi atau digest serta versi skema dari [SCP-0018](0003-draft-dan-preview.md). Sertakan identitas ini dalam perbandingan yang ditampilkan kepada pemeriksa. Saat menyegarkan preview dan ketika mengonsumsi keputusan, cocokkan kembali bukti terkini, masa berlaku, pencabutan, izin dan kelayakan. Batalkan keputusan usang, jelaskan bidang yang berubah dan minta pengajuan baru. Otomasi hanya boleh kembali ke target yang disetujui dan masih layak ketika pemulihan benar-benar diperlukan.

**Data model sketch** dan **State transitions**

approval_id unik. Pending → Approved atau Rejected, Expired atau Invalidated. Approved → Consumed atau Invalidated. reviewer_id dan decided_at opsional sebelum keputusan. Simpan hash nilai token serta metadata pemilik dan pencabutan. Simpan asal beserta identitas kandidat pada permintaan.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/approvals/{id}/decision | POST | pilihan, alasan, versi | approval_id, status, batas waktu | POST /approvals untuk pengusul. Hanya pemeriksa berbeda dengan MFA. Otomasi tidak pernah menyetujui. --yes tidak melewati pemeriksaan. | 403 untuk konflik peran. 409 untuk stale, habis atau dikonsumsi. Revoke segera memutus akses. Kegagalan audit membatalkan keputusan. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/approvals/{id}/decision | approval_id, status, batas waktu | Jam UTC Manager, actor_id sesi, draft dan revision, hash baru dari konfigurasi tujuan |
| Periksa dua orang dan asal kandidat | Pengusul manusia, pemeriksa, status izin serta identitas build | Sesi dan bukti MFA dari Manager, pemilik dari catatan token, jenis asal dari draft, tuple Git dari build terverifikasi dan HEAD penyedia saat konsumsi. |
| Verifikasi | jejak keputusan gugur dan pemeriksa baru | Bukti B01, B02, B03, B04, B05, B06 dan bukti lokal terkait T18, T24 |

**Key invariants** · Pemilik token tidak dapat menyetujui usulan token sendiri. Token mesin, keputusan kedua, pencabutan, perubahan secret atau SHA baru meski digest tetap menahan eksekusi.

**Security model** · POST /approvals untuk pengusul. Hanya pemeriksa berbeda dengan MFA. Otomasi tidak pernah menyetujui. --yes tidak melewati pemeriksaan.

**Failure modes** · 403 untuk konflik peran. 409 untuk stale, habis atau dikonsumsi. Revoke segera memutus akses. Kegagalan audit membatalkan keputusan.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan approval_id, status, batas waktu sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Tunggu hingga preview awal habis, segarkan dengan isi identik dan jalankan dua permintaan konsumsi serentak. Pastikan hanya satu deployment tercatat dan replay sah menunjuk operasi yang sama.
- AC-2 · Ajukan dengan token A. Tolak pemilik A melalui sesi MFA berbeda dan semua pemeriksa mesin. Uji dua keputusan bersamaan. Setelah preview awal habis, ubah satu per satu versi secret, status token, build_id dan HEAD dengan digest tetap. Pastikan persetujuan gugur. Putuskan penyedia dan pastikan konsumsi tertahan.
- AC-3 · T18, T24 · Ganti bukti skema, versi skema atau revisi pemulihan satu per satu sesudah persetujuan, tanpa mengganti digest. Pastikan setiap percobaan menahan deployment dan menunjukkan alasan. Ajukan ulang dan uji pemeriksa berbeda dengan MFA.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0010-persetujuan-produksi.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0041 | Migrasikan permintaan dan token | kunci keputusan final unik | AC-1 | 1 |
| B02 | B01 | Ikat permintaan pada target, asal dan pengusul manusia | identitas build dan pemilik dapat ditelusuri | AC-1 | 2 |
| B03 | B02 | Validasi pemilik, pemeriksa, MFA dan masa berlaku | pemilik token pengusul ditolak | AC-1 | 3 |
| B04 | B03 | Segarkan preview dan periksa HEAD serta rencana rollback | satu konsumsi dengan asal dan bukti yang cocok | AC-1 | 3 |
| B05 | B04 | Batasi token CLI dan revoke | otomasi terikat scope | AC-1 | 2 |
| B06 | B05 | Uji keputusan serentak, revoke dan perubahan SHA | izin usang dan persetujuan sendiri ditolak | AC-2 | 2 |
| B07 | B06 | Uji perubahan bukti dan dokumentasikan persetujuan ulang | jejak keputusan gugur dan pemeriksa baru | AC-3 | 1 |

## Consequences

**Positive** · Pemeriksa mengetahui isi persis yang akan dieksekusi.

**Negative / tradeoffs** · Pratinjau harus disegarkan saat eksekusi.

**Neutral** · Keamanan menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan jejak keputusan gugur dan pemeriksa baru dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 04, 11, 18, IAM-03, CLI-05, IAM-04, REL-05 dan [SCP-0043](../../scope/mandor-manager/scope.md#scp-0043).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
