# 0002. Membuat layanan sampai pratinjau dampak

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengarahkan operator dari pilihan proyek hingga ringkasan risiko dan kuota. Wizard bertahap dengan draft berversi menjadi pendekatan yang diusulkan. Operator dapat kembali ke bagian bermasalah.

[SCP-0027](../../scope/mandor-console/scope.md#scp-0027) · M2 · P0 · mandor-console · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../prd.md) · 08, 20, UI-03, UI-04, UI-05, APP-02  
Prasyarat teknis · [SCP-0019](../mandor-manager/0004-versi-secret.md), [SCP-0021](../mandor-scheduler/0001-kapasitas-dan-port.md).  
Area sasaran · `apps/mandor-console/`, `packages/mandor-sdk/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Mengarahkan operator dari pilihan proyek hingga ringkasan risiko dan kuota.

Target M2 memerlukan bukti pada batas komponen ini. Deploy terkunci saat prasyarat gagal dan draft aman bertahan ketika versi bertabrakan.

## Requirements

**User stories**

Sebagai operator, saya ingin membuat layanan sampai pratinjau dampak. Tujuan saya adalah mengarahkan operator dari pilihan proyek hingga ringkasan risiko dan kuota.

**Acceptance criteria**

- **AC-1**: Preview menampilkan kapasitas tambahan, digest dan risiko downtime serta hanya mengaktifkan Deploy bila izin dan preflight sah.
- **AC-2**: Kegagalan validasi mempertahankan data aman. Tidak ada nilai secret di cache, URL atau draft tersimpan.
- **AC-3**: Deploy terkunci saat prasyarat gagal dan draft aman bertahan ketika versi bertabrakan.

## Options considered

### Option 1: Wizard bertahap dengan draft berversi

**Pros**: Operator dapat kembali ke bagian bermasalah. (basis: PRD 08, 20, UI-03, UI-04)

**Cons**: Formulir harus menjaga versi saat berpindah layar.

### Option 2: Formulir tunggal panjang

**Pros**: Mudah membandingkan semua input. (basis: perbandingan terhadap PRD 08)

**Cons**: Dampak dan kesalahan sulit dilihat pada layar kecil.

## Decision

**Chosen option**: Option 1, Wizard bertahap dengan draft berversi. (basis: PRD 08, 20, UI-03, UI-04)

/projects menampilkan daftar aplikasi dan environment. Buat layanan dari proyek lalu environment, sumber registry, port dan probe, resource dan placement, domain serta TLS, kemudian ringkasan. /integrations menguji koneksi registry dengan kredensial yang tidak dibaca ulang. Tabs Overview, Revisions, Variables, Replicas, Routes dan Logs memakai data sesuai izin. Setiap perubahan membatalkan preview lokal. Gunakan referensi versi untuk secret dan hapus nilai dari memori form setelah submit.

## Rationale

Operator dapat kembali ke bagian bermasalah. Pilihan ini penting pada M2 karena mengarahkan operator dari pilihan proyek hingga ringkasan risiko dan kuota. Formulir tunggal panjang juga layak dipertimbangkan. Dampak dan kesalahan sulit dilihat pada layar kecil.

## Feature design

### Interaksi dan aksesibilitas

Acuan [desain bersama SCP-0009](../brand/0001-bahasa-tampilan/index.md). ShellApp, Page, tabel, tombol dan dialog dari subpath publik. Saat memuat, pertahankan judul dan target. Bedakan daftar kosong, 403 dan banner Terputus dengan waktu terakhir. Konflik 409 atau 412 memperlihatkan diff dan pilihan muat ulang. Simpan draft nonrahasia saja. Uji keyboard, fokus kembali, label pembaca layar, kontras AA, teks status dan tabel bergulir pada 390, 768 serta 1440 px di kedua tema.

**Sumber preview.** POST /api/v1/services/{id}/drafts dengan manifest dan izin draft mengembalikan 201, draft_id, draft_version dan ETag. Preview menerima tepat satu bentuk, yaitu pasangan draft_id dan draft_version atau manifest lokal lengkap. Bentuk kedua memvalidasi dengan Core lalu menyimpan preview tetap tanpa menulis draft pengguna. Uji kesetaraan kedua jalur dan penolakan bila bentuk bercampur.

**Data model sketch** dan **State transitions**

Draft server dan ETag → validasi → preview → siap atau terblokir. Dialog mengulang nama proyek, environment dan slug.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/services/{id}/preview | POST | draft_id dan draft_version | digest, selisih, surge, endpoint terdampak, downtime | Developer hanya pada tujuan berizin. Pengaturan registry dan secret oleh pemilik proyek. | 409 atau 412 membuka perbedaan dan muat ulang. 422 memfokuskan bidang salah. Preview habis menonaktifkan Deploy. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/services/{id}/preview | digest, selisih, surge, endpoint terdampak, downtime | SDK membaca preview Manager, layanan aktif, strategi rollout dan waktu kedaluwarsa |
| Verifikasi | panduan pembuatan layanan | Bukti B01, B02, B03, B04 dan bukti lokal terkait T03, T12, T13 |

**Key invariants** · Kegagalan validasi mempertahankan data aman. Tidak ada nilai secret di cache, URL atau draft tersimpan.

**Security model** · Developer hanya pada tujuan berizin. Pengaturan registry dan secret oleh pemilik proyek.

**Failure modes** · 409 atau 412 membuka perbedaan dan muat ulang. 422 memfokuskan bidang salah. Preview habis menonaktifkan Deploy.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan digest, selisih, surge, endpoint terdampak, downtime sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Hubungkan daftar, tab dan pemilih environment. Periksa konteks proyek terlihat.
- AC-2 · Ubah versi di tab lain dan coba kirim setelah expiry memakai keyboard.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T03, T12, T13. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0002-proyek-dan-layanan.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0019, SCP-0021 | Hubungkan daftar, tab dan pemilih environment | konteks proyek terlihat | AC-1 | 1 |
| B02 | B01 | Rangkai input sumber, registry dan resource | draft aman berversi | AC-1 | 2 |
| B03 | B02 | Hubungkan ringkasan dengan hasil preview | preflight dan dampak terlihat | AC-1 | 2 |
| B04 | B03 | Uji dialog serta dua tab | konflik dapat dipulihkan | AC-2 | 1 |
| B05 | B04 | Tulis bantuan kontekstual | panduan pembuatan layanan | AC-3 | 1 |

## Consequences

**Positive** · Operator dapat kembali ke bagian bermasalah.

**Negative / tradeoffs** · Formulir harus menjaga versi saat berpindah layar.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan pembuatan layanan dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.1](../../prd.md), 08, 20, UI-03, UI-04, UI-05, APP-02 dan [SCP-0027](../../scope/mandor-console/scope.md#scp-0027).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
