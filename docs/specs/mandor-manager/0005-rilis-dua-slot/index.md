# 0005. Menyelesaikan rilis dua slot setelah bukti trafik

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengaitkan progres deploy dengan kesiapan dari jalur pengguna. Satu slot per putaran dengan bukti ACK aktif menjadi pendekatan yang diusulkan. Status berhasil mengikuti trafik yang sepenuhnya dilayani.

[SCP-0025](../../../scope/mandor-manager/scope.md#scp-0025) · M2 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet  
[PRD v1.1](../../../prd.md) · 03, 11, 15, 21, US-01, REL-01, REL-02, API-01, API-02  
Prasyarat teknis · [SCP-0022](../../mandor-agent/0002-endpoint-privat.md), [SCP-0024](../../mandor-gateway/0003-domain-dan-tls.md).  
Area sasaran · `crates/mandor-manager/`, `crates/mandor-jobs/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai operator, saya ingin menyelesaikan rilis dua slot setelah bukti trafik. Tujuan saya adalah mengaitkan progres deploy dengan kesiapan dari jalur pengguna.

**Acceptance criteria**

- **AC-1**: Rilis dua slot menghasilkan satu ID yang dapat dibaca ulang, dengan bukti lokal, Gateway dan respons klien untuk setiap slot.
- **AC-2**: Tanpa tiga sukses probe atau seluruh ACK yang tepat, versi lama tidak dilepas dan sukses tidak diumumkan.
- **AC-3**: Status berhasil menunggu kedua slot sehat, konfirmasi rute, akhir drain dan observasi akhir 60 detik.

## Decision

**Chosen option**: Option 1, Satu slot per putaran dengan bukti ACK aktif. (basis: PRD 03, 11, 15, 21)

Manager mengotorisasi aktor, mengecek replay dan versi, mengikat preview belum habis pada aktor serta target, memeriksa ulang kapasitas, digest dan versi secret. Dalam transaksi service buat revisi tetap, naikkan generation dan tulis deployment, job, outbox dan audit. Kirim setelah commit. Untuk slot berikutnya tunggu bukti slot sebelumnya. Penggantian rolling default maxSurge 1 dan maxUnavailable 0. Recreate hanya setelah konfirmasi downtime. Akhiri jika jumlah Ready sesuai target dan endpoint lama hilang setelah observasi akhir.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Feature design

**Kontrak per slot.** Agent dan Gateway memeriksa kesiapan secara terpisah. Probe setiap 5 detik, timeout 2 detik, tiga respons 200 berurutan dalam 90 detik dan tiga gagal mengeluarkan endpoint. Kandidat dipanaskan lewat snapshot persiapan tanpa masuk rotasi. Setelah seluruh Gateway melaporkan kandidat sehat, snapshot pemindahan menghentikan permintaan baru ke versi lama. Batas 15 detik dihitung per publikasi untuk ACK aktivasi. Proses menunggu kesiapan kandidat terpisah dari ACK penerimaan konfigurasi.

ACK sah memerlukan node wajib, epoch, grup, versi, checksum, sertifikat dan tujuan yang cocok. Sesudah alih trafik, tahan replica lama hangat selama 30 detik dan tunggu koneksi lama habis hingga 60 detik. Catat pemutusan paksa. Hentikan, verifikasi, lalu bebaskan reservasi dan port hanya setelah tidak mungkin ada rute lama aktif. Sesudah semua slot, observasi akhir 60 detik. Gangguan baru menggagalkan kelulusan.

**Aktivasi bersama.** Kandidat snapshot dan material sertifikat boleh tiba dalam urutan apa pun. Validasi keduanya dan simpan referensi pasangan yang cocok dengan penanda aktivasi tahan gagal SCP-0002 sebelum mengirim Applied. Saat restart, pulihkan hanya pasangan aktif yang sah. Jika salah satu belum tersedia, tahan kandidat, laporkan penyebab sebelum tenggat ACK dan pertahankan pasangan sah lama. Uji kedua urutan dan restart di antaranya.

**Replay B02 dan pengujian kehilangan respons.** Sebelum submit, klien menyimpan rekaman lokal terlindung per aktor dan instalasi berisi target, preview_id, If-Match, alasan tersanitasi yang sama dengan kiriman dan Idempotency-Key. Tanpa nilai secret atau token akses. Setelah restart CLI atau muat ulang browser, pastikan aktor sama dan kirim ulang permintaan identik tanpa preview baru. Manager memeriksa hak saat ini lalu hasil idempotensi sebelum expiry preview dan versi. Selama 24 jam hasil commit lama tetap berlaku. Jika tidak ada bukti dan preview habis, minta preview serta konfirmasi baru. Hapus rekaman setelah ID tersimpan atau batas replay berlalu.

### Batas transaksi perubahan rute

Setiap langkah yang dapat menggeser trafik mencatat deployment_id, generation, slot, grup, epoch, version, checksum, versi sertifikat serta anggota wajib sekaligus dengan outbox snapshot [SCP-0023](../../mandor-gateway/0002-snapshot-dan-rute.md). Kirim hanya sesudah commit. Simpan bukti Applied per anggota. Saat hasil belum pasti, lindungi kedua slot dan lease. Untuk pembatalan atau kompensasi ikuti [SCP-0029](../0006-pemulihan-rilis.md). Sebelum melepas slot lama, buktikan aktivasi rute aman, drain dan penghentian proses.

Pada P1, konsumsi keputusan [SCP-0043](../0010-persetujuan-produksi.md) dalam transaksi pembuatan deployment. Periksa kembali sumber Git dan pemilik token sebelum konsumsi. Replay yang sah mengembalikan operasi pertama tanpa mengonsumsi izin kedua kali.

**Data model sketch** dan **State transitions**

Queued → Planning → Preparing → Starting → Verifying → Routing → Draining → Succeeded. Satu rollout aktif per service. PendingCapacity menunggu evaluasi. Sebelum rollback lengkap tersedia, kegagalan sebagian menahan versi sehat untuk intervensi.

**API surface**

| Endpoint atau tindakan | Method | Key inputs | Key outputs | Auth | Key errors |
| --- | --- | --- | --- | --- | --- |
| /api/v1/services/{id}/deployments | POST | preview_id, alasan, Idempotency-Key, If-Match | 202 deployment_id dan status_url, generation, langkah dan ACK | Developer nonproduksi atau operator sesuai scope. Produksi memerlukan MFA serta approval pada P1. | ACK tidak lengkap sesudah 15 detik atau NACK membekukan drain. Terbitkan snapshot pemulihan bernomor lebih tinggi, laporkan selisih dan karantina port yang meragukan. |

**Value sourcing**

| Action | Value produced / displayed | Source |
| --- | --- | --- |
| POST /api/v1/services/{id}/deployments | 202 deployment_id dan status_url, generation, langkah dan ACK | Deployment hasil commit Manager, langkah Agent, Applied untuk anggota snapshot wajib dan observasi dari jam Manager |
| Verifikasi | jejak rilis dua slot | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T06, T22, T23 |

**Key invariants** · Tanpa tiga sukses probe atau seluruh ACK yang tepat, versi lama tidak dilepas dan sukses tidak diumumkan.

**Security model** · Developer nonproduksi atau operator sesuai scope. Produksi memerlukan MFA serta approval pada P1.

**Failure modes** · ACK tidak lengkap sesudah 15 detik atau NACK membekukan drain. Terbitkan snapshot pemulihan bernomor lebih tinggi, laporkan selisih dan karantina port yang meragukan.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan 202 deployment_id dan status_url, generation, langkah dan ACK sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

- AC-1 · Hubungkan transaksi preview ke status 202. Periksa satu ID rilis dan riwayat langkah.
- AC-2 · Tahan satu ACK, kirim checksum yang salah dan periksa bahwa pelepasan lease tidak terjadi.
- AC-3 · Pada sesi implementasi, uji bagian lokal. Saat penerimaan, cocokkan hasil terpadu dengan T06, T22, T23. Akses di luar izin tidak boleh membuka data privat.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0005-rilis-dua-slot/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0022, SCP-0024 | Hubungkan transaksi preview ke status 202 | satu ID rilis dan riwayat langkah | AC-1 | 1 |
| B02 | B01 | Jalankan satu slot melalui Agent | slot pertama siap lokal | AC-1 | 2 |
| B03 | B02 | Tunggu probe Gateway dan Applied | versi rute aktif terkonfirmasi | AC-1 | 2 |
| B04 | B03 | Ulangi slot kedua dan drain | dua replica sehat tanpa rute lama | AC-1 | 2 |
| B05 | B04 | Uji NACK, kehilangan respons dan observasi | bukti penahanan lease dan replay | AC-2 | 2 |
| B06 | B05 | Dokumentasikan status serta intervensi | jejak rilis dua slot | AC-3 | 1 |

## Consequences

**Positive** · Status berhasil mengikuti trafik yang sepenuhnya dilayani.

**Negative / tradeoffs** · Satu Gateway lambat dapat menahan seluruh rilis.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan jejak rilis dua slot dalam tinjauan GA dan catatan rilis.
