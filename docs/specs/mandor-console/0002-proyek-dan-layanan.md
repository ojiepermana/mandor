# 0002. Membuat layanan sampai pratinjau dampak

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengarahkan operator dari pilihan proyek hingga ringkasan risiko dan kuota. Wizard bertahap dengan draft berversi menjadi pendekatan yang diusulkan. Operator dapat kembali ke bagian bermasalah.

[SCP-0027](../../scope/mandor-console/scope.md#scp-0027) · M2 · P0 · mandor-console · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 08, 20, UI-03, UI-04, UI-05, APP-02, REL-05<br>
Prasyarat teknis · [SCP-0019](../mandor-manager/0004-versi-secret.md), [SCP-0021](../mandor-scheduler/0001-kapasitas-dan-port.md).<br>
Area sasaran · `apps/mandor-console/`, `packages/mandor-sdk/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Mengarahkan operator dari pilihan proyek hingga ringkasan risiko dan kuota.

Target M2 memerlukan bukti pada batas komponen ini. Setiap preview menampilkan kelayakan rollback, alasan dan target. Konflik mempertahankan draft aman dan perubahan membatalkan preview lama.

## Requirements

**User stories**

Sebagai operator, saya perlu tahu sebelum konfirmasi ke versi mana layanan dapat kembali dan mengapa pemulihan mungkin tertahan.

**Acceptance criteria**

- **AC-1**: Preview HTTP stateless menampilkan digest, kapasitas tambahan, risiko downtime dan status rollback. Deploy hanya aktif bila izin serta pemeriksaan Manager sah.
- **AC-2**: Konflik, validasi gagal dan preview kedaluwarsa tidak menghilangkan isian aman atau menyimpan nilai secret di cache, URL maupun draft.
- **AC-3**: Setiap preview menampilkan kelayakan rollback, alasan dan target. Konflik mempertahankan draft aman dan perubahan membatalkan preview lama.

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

### Mengatur pemeriksaan layanan

Pada B03, pemilik ERP yang berizin melihat versi uji baca dan dapat memperbarui path relatif, batas waktu, kriteria hasil serta referensi bukti skema lewat GET dan PUT `/api/v1/services/{id}/release-checks`. Tampilkan ringkasan tersaring untuk pengguna lain sesuai izin. Gunakan ETag, jelaskan konflik dan minta preview baru setelah perubahan. Uji pencabutan bukti di tab lain saat B04.

### Menilai pilihan pemulihan sebelum deploy

Batasi pilot pada layanan HTTP stateless. Tampilkan penolakan untuk proses latar dan layanan stateful sebelum submit. Pemilik membuat proyek, environment, aplikasi dan layanan sebelum developer memilih manifest. Gunakan data [preview Manager](../mandor-manager/0003-draft-dan-preview.md) untuk menampilkan `rollback.mode` sebagai otomatis (`automatic`), manual (`manual`) atau terblokir (`blocked`). Sertakan `target_revision_id`, `reasons`, `evidence_id`, ketersediaan digest lokal atau kebutuhan pull, versi secret, kapasitas dan status skema. Pada rilis pertama jelaskan ketiadaan target pemulihan. Status rollback dan hak deploy ditentukan terpisah oleh Manager.

Bukti dari pemilik ERP di Manager mengikat environment, pasangan revisi atau digest dan versi skema serta batas berlaku. Jangan menerima pernyataan kompatibilitas dari YAML. Perubahan lingkup, bukti atau draft membatalkan tampilan kelayakan lama. Jika Manager menolak konfirmasi, muat alasan terbaru, jaga isian nonrahasia dan minta preview baru. Periksa ulang kelayakan saat menjalankan pemulihan.

**Data model sketch** dan **State transitions**

Draft server dan ETag → validasi → preview → siap atau terblokir. Dialog mengulang nama proyek, environment dan slug.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/services/{id}/preview | POST | draft_id dan draft_version | digest, selisih, surge, endpoint terdampak, downtime, rollback | Developer hanya pada tujuan berizin. Pengaturan registry dan secret oleh pemilik proyek. | 409 atau 412 membuka perbedaan dan muat ulang. 422 memfokuskan bidang salah. Preview habis menonaktifkan Deploy. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/services/{id}/preview | digest, selisih, surge, endpoint terdampak, downtime, rollback | SDK membaca preview Manager, layanan aktif, strategi rollout dan waktu kedaluwarsa |
| Verifikasi | panduan untuk tiga mode pemulihan | Bukti B01–B05 untuk T03, T12, T13, T24. Saat penerimaan, sertakan candidate_id, kasus, putaran dan hasil klien serta inventaris sebelum dan sesudah yang telah disaring. |

**Key invariants** · Konflik, validasi gagal dan preview kedaluwarsa tidak menghilangkan isian aman atau menyimpan nilai secret di cache, URL maupun draft.

**Security model** · Developer hanya pada tujuan berizin. Pengaturan registry dan secret oleh pemilik proyek.

**Failure modes** · 409 atau 412 membuka perbedaan dan muat ulang. 422 memfokuskan bidang salah. Preview habis menonaktifkan Deploy.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan digest, selisih, surge, endpoint terdampak, downtime sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Buat proyek sebagai pemilik lalu layanan HTTP stateless. Uji target di luar cakupan pilot dan izin kurang. Cocokkan digest, lonjakan kebutuhan sumber daya dan status rollback dengan preview Manager.
- AC-2 · Ubah versi di tab lain lalu kirim setelah kedaluwarsa memakai keyboard. Periksa fokus, isian yang dipertahankan dan ketiadaan nilai secret.
- AC-3 · T03, T12, T13, T24 · Periksa rilis pertama, pasangan revisi kompatibel dan perubahan skema yang perlu intervensi. Ubah versi skema atau cabut secret pemulihan setelah preview. Cocokkan alasan terbaru dengan CLI. Setelah fitur pemulihan M3 tersedia, buktikan bahwa otomasi tertahan.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0002-proyek-dan-layanan.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0019, SCP-0021 | Hubungkan pembuatan proyek, environment dan layanan | konteks dan izin pemilik terlihat | AC-1 | 1 |
| B02 | B01 | Batasi wizard ke HTTP stateless dan referensi versi | draft aman berversi | AC-1 | 2 |
| B03 | B02 | Tampilkan dampak dan bukti kelayakan rollback | status pemulihan dan alasan untuk tiap preview | AC-1 | 3 |
| B04 | B03 | Uji dua tab, expiry dan bukti yang berubah | draft aman pulih tanpa memakai preview lama | AC-2 | 1 |
| B05 | B04 | Uji panduan pembuatan layanan dan status rollback | panduan untuk tiga mode pemulihan | AC-3 | 1 |

## Consequences

**Positive** · Operator dapat kembali ke bagian bermasalah.

**Negative / tradeoffs** · Formulir harus menjaga versi saat berpindah layar.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan untuk tiga mode pemulihan dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 08, 20, UI-03, UI-04, UI-05, APP-02, REL-05 dan [SCP-0027](../../scope/mandor-console/scope.md#scp-0027).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
