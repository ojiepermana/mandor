# 0006. Memeriksa build dan menyetujui promosi dari Console

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menghubungkan sumber, persetujuan, jaringan dan kesehatan produksi dalam satu riwayat. Riwayat promosi menyatukan build dan keputusan menjadi pendekatan yang diusulkan. Pemeriksa melihat apa yang berubah sejak pengusulan.

[SCP-0048](../../scope/mandor-console/scope.md#scp-0048) · M4 · P1 · mandor-console · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 19, 20, 25, UI-03, UI-05, BLD-03, IAM-03, OBS-01  
Prasyarat teknis · [SCP-0042](../mandor-build/0001-build-terisolasi.md), [SCP-0043](../mandor-manager/0010-persetujuan-produksi.md), [SCP-0045](../mandor-manager/0011-pembaruan-sertifikat.md), [SCP-0046](../mandor-manager/0012-operasi-terjadwal.md), [SCP-0047](../_root/0008-pemulihan-titik-waktu.md).  
Area sasaran · `apps/mandor-console/`, `packages/mandor-sdk/`.

Tambahan produksi sesudah pilot. Semua syarat P0 tetap berlaku.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Menghubungkan sumber, persetujuan, jaringan dan kesehatan produksi dalam satu riwayat.

Target M4 memerlukan bukti pada batas komponen ini. Dua aktor menelusuri commit hingga persetujuan. Pemilik token tidak dapat memeriksa usulan sendiri dan Console menjelaskan penahanan tanpa membuka kredensial.

## Requirements

**User stories**

Sebagai operator, saya ingin memeriksa build dan menyetujui promosi dari Console. Tujuan saya adalah menghubungkan sumber, persetujuan, jaringan dan kesehatan produksi dalam satu riwayat.

**Acceptance criteria**

- **AC-1**: Dua pengguna dapat menelusuri SHA, digest dan target yang sama hingga promosi serta melihat status infrastruktur dan notifikasi.
- **AC-2**: Pemilik token dan pengusul langsung tidak dapat menyetujui sendiri termasuk lewat URL langsung. Perubahan SHA walau digest sama memblokir promosi. Tidak ada kredensial tampil.
- **AC-3**: Dua aktor menelusuri commit hingga persetujuan. Pemilik token tidak dapat memeriksa usulan sendiri dan Console menjelaskan penahanan tanpa membuka kredensial.

## Options considered

### Option 1: Riwayat promosi menyatukan build dan keputusan

**Pros**: Pemeriksa melihat apa yang berubah sejak pengusulan. (basis: PRD 19, 20, 25, UI-03)

**Cons**: Beberapa sumber perlu diselaraskan setelah reconnect.

### Option 2: Notifikasi persetujuan saja

**Pros**: Sedikit tambahan layar. (basis: perbandingan terhadap PRD 19)

**Cons**: Pemeriksa tidak melihat sumber dan risiko sekaligus.

## Decision

**Chosen option**: Option 1, Riwayat promosi menyatukan build dan keputusan. (basis: PRD 19, 20, 25, UI-03)

/integrations memuat koneksi GitHub, branch, filter, hasil webhook dan notifikasi. Riwayat build menunjukkan SHA, host, tahap, log teredaksi dan digest. /deployments membandingkan target, diff, versi secret, pemulihan dan expiry persetujuan serta tombol setujui atau tolak dengan alasan. /nodes menampilkan Build dan jadwal drain. /traffic menampilkan ACME, ACK dua Gateway dan status LB. /settings menampilkan ketertinggalan WAL serta latihan restore terakhir. /overview menautkan peringatan ke sumbernya.

## Rationale

Pemeriksa melihat apa yang berubah sejak pengusulan. Pilihan ini penting pada M4 karena menghubungkan sumber, persetujuan, jaringan dan kesehatan produksi dalam satu riwayat. Notifikasi persetujuan saja juga layak dipertimbangkan. Pemeriksa tidak melihat sumber dan risiko sekaligus.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellApp, Page, tabel, tombol dan dialog dari subpath publik. Saat memuat, pertahankan judul dan target. Bedakan daftar kosong, 403 dan banner Terputus dengan waktu terakhir. Konflik 409 atau 412 memperlihatkan diff dan pilihan muat ulang. Simpan draft nonrahasia saja. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

### Bukti yang dilihat pemeriksa

Dialog persetujuan menampilkan nama pengusul manusia, penanda otomasi, asal dan target. Untuk Git, tampilkan repository, branch, SHA, build_id, digest yang diusulkan serta hasil pemeriksaan HEAD terkini dari Manager. Untuk OCI langsung, tampilkan registry dan digest. Jangan tampilkan token. Tahan tindakan bila pemeriksa adalah pengusul atau pemilik token pengusul, hak tidak memadai, sumber tidak pasti atau kandidat usang. Saat 409, umumkan perubahan dengan teks, kembalikan fokus ke ringkasan dan muat ulang sebelum keputusan baru.

Di /nodes bedakan Missed dan Paused serta tunjukkan slot yang ditahan dan kebutuhan jendela baru. Di /traffic tampilkan profil CA dan status Unknown dengan tautan prosedur rekonsiliasi. Jangan menawarkan pembuatan order baru selama hasil belum jelas.

**Data model sketch** dan **State transitions**

Draft → diusulkan → diperiksa → kedaluwarsa, ditolak atau siap eksekusi. Nomor urut event mencegah penggandaan.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/approvals/{id} | GET | approval_id dan sesi | pengusul, asal, build, status HEAD, hash, status, deadline, tindakan | Aksi persetujuan hanya bagi pemeriksa manusia berbeda dengan MFA. Akses integrasi menurut proyek. | Pembaruan commit atau secret menghapus kesiapan dan menunjukkan perbedaan. Push gagal menahan promosi. Resync memuat ulang data resmi. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/approvals/{id} | pengusul, asal, build, status HEAD, hash, status, deadline, tindakan | SDK dari approvals, builds, delivery, gateway_acks, jadwal, order ACME dan catatan restore Manager |
| Tinjau promosi | Pengusul yang bertanggung jawab dan kecocokan asal | SDK membaca proposer_id, jenis pengajuan, izin efektif, identitas build dan status pemeriksaan HEAD dari Manager. |
| Verifikasi | panduan pemeriksa produksi | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T17, T18, T19 |

**Key invariants** · Pemilik token dan pengusul langsung tidak dapat menyetujui sendiri termasuk lewat URL langsung. Perubahan SHA walau digest sama memblokir promosi. Tidak ada kredensial tampil.

**Security model** · Aksi persetujuan hanya bagi pemeriksa manusia berbeda dengan MFA. Akses integrasi menurut proyek.

**Failure modes** · Pembaruan commit atau secret menghapus kesiapan dan menunjukkan perbedaan. Push gagal menahan promosi. Resync memuat ulang data resmi.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan pengusul, asal, build, status HEAD, hash, status, deadline, tindakan sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Perluas pembacaan SDK dan integrasi. Periksa event Git terhubung dengan build.
- AC-2 · Gunakan build Git SCP-0042 dan persetujuan SCP-0043. Buka dialog sebagai pemilik token dan pemeriksa lain. Ganti SHA dengan digest tetap lalu periksa penolakan di Manager dan Console. Ulangi dengan digest berubah, token dicabut dan renewal gagal. Untuk Unknown, periksa tautan rekonsiliasi dan pastikan tidak ada tindakan membuat order pengganti. Untuk Paused, periksa slot tertahan dan syarat jendela baru.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T17, T18, T19. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0006-integrasi-produksi.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0042, SCP-0043, SCP-0045, SCP-0046, SCP-0047 | Perluas pembacaan SDK dan integrasi | event Git terhubung dengan build | AC-1 | 1 |
| B02 | B01 | Tampilkan asal, pemilik dan keputusan promosi | identitas dua manusia dan sumber terlihat | AC-1 | 2 |
| B03 | B02 | Bedakan drain tertahan dan order CA tak pasti | status trafik dan jalur pemulihan terlihat | AC-1 | 2 |
| B04 | B03 | Rangkai notifikasi dan bukti restore | operasi tertaut ke insiden | AC-1 | 2 |
| B05 | B04 | Uji izin dan pergantian SHA pada build nyata | konflik terlihat di tiga lebar dan ditolak Manager | AC-2 | 1 |
| B06 | B05 | Rekam alur pemulihan | panduan pemeriksa produksi | AC-3 | 1 |

## Consequences

**Positive** · Pemeriksa melihat apa yang berubah sejak pengusulan.

**Negative / tradeoffs** · Beberapa sumber perlu diselaraskan setelah reconnect.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan pemeriksa produksi dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 19, 20, 25, UI-03, UI-05, BLD-03, IAM-03, OBS-01 dan [SCP-0048](../../scope/mandor-console/scope.md#scp-0048).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
