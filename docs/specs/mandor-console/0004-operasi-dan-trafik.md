# 0004. Mendiagnosis rilis dan menjalankan perawatan melalui Console

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Menyatukan bukti gangguan, tindakan rilis, host dan trafik. Panel diagnosis terhubung ke tindakan berizin menjadi pendekatan yang diusulkan. Operator dapat menjelaskan keputusan dari bukti slot.

[SCP-0034](../../scope/mandor-console/scope.md#scp-0034) · M3 · P0 · mandor-console · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../prd.md) · 03, 20, 25, US-02, US-03, UI-03, UI-05, OBS-02, DX-01, OBS-04, REL-04, REL-05<br>
Prasyarat teknis · [SCP-0032](../mandor-manager/0008-drain-worker.md), [SCP-0033](../mandor-manager/0009-telemetri-pilot.md).<br>
Area sasaran · `apps/mandor-console/`, `packages/mandor-sdk/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Context

Tim Frontend menangani bagian ini di `mandor-console`. Menyatukan bukti gangguan, tindakan rilis, host dan trafik.

Target M3 memerlukan bukti pada batas komponen ini. Operator mengenali revisi, menjelaskan bukti dan memilih tindakan aman tanpa SSH. T29 menguji enam KPI operator pada kedua klien. Log tersaring dan pratinjau drain tetap tersedia.

## Requirements

**User stories**

Sebagai operator siaga, saya perlu menjelaskan dampak rilis yang sedang berjalan dan memilih langkah aman tanpa bantuan pembuat fitur.

**Acceptance criteria**

- **AC-1**: Dalam satu tampilan operator menemukan revisi yang menjawab, slot dan tahap gagal, bukti atau batas informasi serta tindakan aman yang diizinkan. Tersedia log tersaring, rollback dan pratinjau drain.
- **AC-2**: Tindakan berisiko menyebut target dan alasan. Bukti berubah menahan pemulihan yang tidak aman. Log terlewat dan laporan usang diberi penanda.
- **AC-3**: Operator mengenali revisi, menjelaskan bukti dan memilih tindakan aman tanpa SSH. T29 menguji enam KPI operator pada kedua klien. Log tersaring dan pratinjau drain tetap tersedia.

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

### Diagnosis dari satu tampilan

Gunakan [linimasa M2](0003-linimasa-https.md) dan hasil Manager yang sama dengan CLI. Tampilkan layanan dan environment, revisi yang menjawab pengguna, gejala dan bukti bertanda waktu, lalu langkah aman. Jangan menyimpulkan revisi aktif dari ACK saja. Tunjukkan bila laporan hilang atau hanya berisi probe. Tandai kegagalan uji baca secara terpisah. Arahkan operator ke panduan yang sesuai bila bukti belum cukup atau pemulihan memerlukan intervensi.

Tampilkan ulang keputusan rollback saat konfirmasi, termasuk mode, target, alasan, referensi bukti, ketersediaan digest, versi secret dan kapasitas. Manager memeriksa bukti dan izin saat eksekusi. Perubahan yang membatalkan keputusan menutup jalur otomatis dan memerlukan tinjauan baru. Tunjukkan waktu sejak gejala, waktu diagnosis, tunggu persetujuan dan durasi eksekusi secara terpisah.

### Pengukuran T29

QA menyiapkan rubrik DX-01 sebelum prototipe. Untuk latihan M3, gunakan kasus setara dengan identitas berbeda dan tukar urutan penggunaan alat. Penguji tidak membangun fitur. Rekam kapan gejala terlihat, halaman dibuka atau perintah dimulai, revisi dikenali dan tindakan aman dijelaskan. Catat percobaan salah atau terhenti secara utuh. Terapkan definisi, penyebut dan ambang keenam indikator operator di §01, termasuk kelengkapan alasan kegagalan dan status rollback tiap preview berhasil serta deployment yang diterima. Sertakan putaran kedua klien pada kandidat M3 dan M4. Pisahkan latihan dari hasil penerimaan.

**Data model sketch** dan **State transitions**

Signal berdasarkan project_id dan environment_id. Dialog pratinjau → konfirmasi → job → hasil. Muat ulang setelah perubahan scope.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/deployments/{id} | GET | deployment_id, scope | status slot, traffic, diagnosis, rollback dan aksi | Operator sesuai matriks. Hanya log tersanitasi dan izin infrastruktur eksplisit untuk drain lintas proyek. | Jika aksi berubah saat dialog terbuka, tampilkan diff dan minta ulang. Gangguan stream tidak menghalangi inspeksi REST. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| GET /api/v1/deployments/{id} | status slot, traffic, diagnosis, rollback dan aksi | SDK atas langkah rilis, ACK, inventaris, trafik per revisi, uji baca, bukti ERP dan alert. Aksi dari allowed_actions Manager |
| Verifikasi | panduan operator dan formulir enam KPI | Bukti B01–B06 untuk T06, T13, T14, T24, T29. Saat penerimaan, sertakan candidate_id, kasus, putaran dan hasil klien serta inventaris sebelum dan sesudah yang telah disaring. |

**Key invariants** · Tindakan berisiko menyebut target dan alasan. Bukti berubah menahan pemulihan yang tidak aman. Log terlewat dan laporan usang diberi penanda.

**Security model** · Operator sesuai matriks. Hanya log tersanitasi dan izin infrastruktur eksplisit untuk drain lintas proyek.

**Failure modes** · Jika aksi berubah saat dialog terbuka, tampilkan diff dan minta ulang. Gangguan stream tidak menghalangi inspeksi REST.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan status slot, penyebab, aksi dan versi aktif sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Simulasikan dua layanan berbagi Gateway. Saat pemulihan A, pastikan revisi aktif B tetap terlihat. Cari kegagalan fungsi bisnis A meski readiness 200 dan periksa alasan slot berikutnya tertahan.
- AC-2 · Ubah bukti skema atau cabut secret setelah dialog terbuka. Verifikasi penolakan, penjelasan baru dan fokus keyboard. Putuskan laporan saat log padat lalu pulihkan drain.
- AC-3 · T29 · Sajikan kepada operator independen kasus berpasangan dengan dua revisi Ready, uji baca gagal dan laporan usang. Bandingkan waktu serta ketepatan diagnosis pada dua klien terhadap proses awal. Sertakan kegagalan, bantuan, timeout dan pilihan berbahaya yang ditolak dalam laporan §01.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-console/0004-operasi-dan-trafik.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0032, SCP-0033 | Hubungkan insiden dengan bukti per revisi | diagnosis, waktu dan langkah aman dalam satu tampilan | AC-1 | 2 |
| B02 | B01 | Sajikan alasan rollback dan uji ulang kelayakan | aksi aman dari bukti tiap slot | AC-1 | 2 |
| B03 | B02 | Hubungkan node, drain dan trafik | simulasi perawatan di layar | AC-1 | 2 |
| B04 | B03 | Lengkapi kendali log | pause, pencarian dan unduhan tersaring | AC-1 | 2 |
| B05 | B04 | Uji aksesibilitas, data usang dan bukti berubah | hasil konflik, fokus dan penolakan | AC-2 | 1 |
| B06 | B05 | Latih diagnosis berpasangan dan siapkan rubrik T29 | panduan operator dan formulir enam KPI | AC-3 | 2 |

## Consequences

**Positive** · Operator dapat menjelaskan keputusan dari bukti slot.

**Negative / tradeoffs** · Banyak state perlu dihapus saat berpindah proyek.

**Neutral** · Frontend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan panduan operator dan formulir enam KPI dalam tinjauan GA dan catatan rilis.

## References

**Project sources** · [PRD v1.2](../../prd.md), 03, 20, 25, US-02, US-03, UI-03, UI-05, OBS-02, DX-01, OBS-04, REL-04, REL-05 dan [SCP-0034](../../scope/mandor-console/scope.md#scp-0034).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
