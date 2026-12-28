# 0005. Menyelesaikan rilis dua slot setelah bukti trafik

**Date**: 2026-12-27  
**Status**: Proposed

## Summary

Mengaitkan progres deploy dengan kesiapan dari jalur pengguna. Satu slot per putaran dengan bukti ACK aktif menjadi pendekatan yang diusulkan. Operator dapat membedakan rute aktif dari respons yang benar-benar diterima pengguna.

[SCP-0025](../../../scope/mandor-manager/scope.md#scp-0025) · M2 · P0 · mandor-manager · FEATURE · GA · Tracer Bullet<br>
[PRD v1.2](../../../prd.md) · 01, 03, 11, 14, 15, 21, 25, US-01, REL-01, REL-02, API-01, API-02, DX-01, OBS-04, REL-04, REL-05, GW-04<br>
Prasyarat teknis · [SCP-0022](../../mandor-agent/0002-endpoint-privat.md), [SCP-0024](../../mandor-gateway/0003-domain-dan-tls.md).<br>
Area sasaran · `crates/mandor-manager/`, `crates/mandor-jobs/`.

Batas pekerjaan mengikuti hasil di atas. Integrasi nyata mensyaratkan matriks M0 yang lulus.

## Requirements

**User stories**

Sebagai operator, saya ingin menyelesaikan rilis dua slot setelah bukti trafik. Tujuan saya adalah mengaitkan progres deploy dengan kesiapan dari jalur pengguna.

**Acceptance criteria**

- **AC-1**: Satu ID rilis menghubungkan kedua slot dengan probe lokal, Applied, respons HTTPS uji dan penghitung per revisi. CLI dan Console membedakan trafik pengguna, uji sintetis dan probe.
- **AC-2**: Tiga probe sukses dan seluruh Applied yang cocok wajib tersedia. Kegagalan uji baca ERP menahan pergantian berikutnya dan melindungi versi sehat meski /ready menjawab 200.
- **AC-3**: Rilis memerlukan dua slot sehat, rute terkonfirmasi, drain selesai dan 60 detik observasi akhir tanpa gangguan. Kegagalan pada detik ke-59 mencegah sukses.

## Decision

**Chosen option**: Option 1, Satu slot per putaran dengan bukti ACK aktif. (basis: PRD 03, 11, 15, 21)

Manager mengotorisasi aktor, mengecek replay dan versi, mengikat preview belum habis pada aktor serta target, memeriksa ulang kapasitas, digest, versi secret dan bukti kelayakan rollback. Gunakan digest yang telah ditinjau walau tag berpindah. Dalam transaksi service buat revisi tetap, naikkan generation dan tulis deployment, job, outbox dan audit. Kirim setelah commit. Untuk slot berikutnya tunggu bukti slot sebelumnya. Penggantian rolling default maxSurge 1 dan maxUnavailable 0. Recreate hanya setelah konfirmasi downtime. Akhiri jika jumlah Ready sesuai target dan endpoint lama hilang setelah observasi akhir.

## Rationale

[Konteks, opsi dan dasar keputusan](rationale.md).

## Feature design

**Kontrak per slot.** Agent dan Gateway memeriksa kesiapan secara terpisah. Probe setiap 5 detik, timeout 2 detik, tiga respons 200 berurutan dalam 90 detik dan tiga gagal mengeluarkan endpoint. Kandidat dipanaskan lewat snapshot persiapan tanpa masuk rotasi. Setelah seluruh Gateway melaporkan kandidat sehat, snapshot pemindahan menghentikan permintaan baru ke versi lama. Batas 15 detik dihitung per publikasi untuk ACK aktivasi. Proses menunggu kesiapan kandidat terpisah dari ACK penerimaan konfigurasi.

ACK sah memerlukan node wajib, epoch, grup, versi, checksum, sertifikat dan tujuan yang cocok. Sesudah alih trafik, tahan replica lama hangat selama 30 detik dan tunggu koneksi lama habis hingga 60 detik. Catat pemutusan paksa. Hentikan, verifikasi, lalu bebaskan reservasi dan port hanya setelah tidak mungkin ada rute lama aktif. Sesudah semua slot, amati selama 60 detik. Sebelum menyatakan sukses, tunggu hasil seluruh pemeriksaan wajib yang dimulai dalam jendela itu dan konfirmasi kesehatan pada akhir jendela. Gangguan baru atau hasil yang belum pasti menahan kelulusan.

**Aktivasi bersama.** Kandidat snapshot dan material sertifikat boleh tiba dalam urutan apa pun. Validasi dan simpan pasangan lengkap, tulis penanda aktivasi tahan gagal untuk pasangan yang cocok menurut SCP-0002, tukar referensi memori secara atomik, lalu kirim Applied atas pasangan aktif. Saat restart, pulihkan hanya pasangan aktif yang sah. Jika salah satu belum tersedia, tahan kandidat, laporkan penyebab sebelum tenggat ACK dan pertahankan pasangan sah lama. Uji kedua urutan, termasuk restart sebelum dan sesudah penanda, pertukaran memori serta pengiriman Applied. Cocokkan respons HTTPS dengan pasangan yang dipulihkan.

**Replay dan pengujian kehilangan respons pada B05.** Sebelum submit, klien menyimpan rekaman lokal terlindung per aktor dan instalasi berisi target, preview_id, If-Match, alasan tersanitasi yang sama dengan kiriman dan Idempotency-Key. Tanpa nilai secret atau token akses. Setelah restart CLI atau muat ulang browser, pastikan aktor sama dan kirim ulang permintaan identik tanpa preview baru. Manager memeriksa hak saat ini lalu hasil idempotensi sebelum expiry preview dan versi. Selama 24 jam hasil commit lama tetap berlaku. Jika tidak ada bukti dan preview habis, minta preview serta konfirmasi baru. Hapus rekaman setelah ID tersimpan atau batas replay berlalu.

### Batas transaksi perubahan rute

Setiap langkah yang dapat menggeser trafik mencatat deployment_id, generation, slot, grup, epoch, version, checksum, versi sertifikat serta anggota wajib sekaligus dengan outbox snapshot [SCP-0023](../../mandor-gateway/0002-snapshot-dan-rute.md). Kirim hanya sesudah commit. Simpan bukti Applied per anggota. Saat hasil belum pasti, lindungi kedua slot dan lease. Untuk pembatalan atau kompensasi ikuti [SCP-0029](../0006-pemulihan-rilis.md). Sebelum melepas slot lama, buktikan aktivasi rute aman, drain dan penghentian proses.

Pada P1, konsumsi keputusan [SCP-0043](../0010-persetujuan-produksi.md) dalam transaksi pembuatan deployment. Periksa kembali sumber Git dan pemilik token sebelum konsumsi. Replay yang sah mengembalikan operasi pertama tanpa mengonsumsi izin kedua kali.

### Satu penerbit per grup dan epoch

Dua layanan boleh maju bersamaan. Urutkan penerbitan snapshot penuh menurut grup dan epoch. Di dalam transaksi penerbitan, kunci posisi terakhir grup dan periksa versi dasar. Jika sudah berubah, baca ulang keadaan terbaru, susun ulang perubahan milik layanan itu saja dan validasi kembali. Simpan nomor berikutnya, isi snapshot, anggota wajib, bukti langkah dan outbox sekaligus. Lepaskan lock sebelum pengiriman jaringan. Pemulihan satu layanan mengikuti aturan yang sama.

Jika versi berikutnya sudah aktif ketika ACK sebelumnya terlambat, periksa keadaan aktif setiap anggota. Nomor lebih tinggi saja tidak membuktikan rute yang diminta. Cocokkan tujuan dan sertifikat dalam snapshot yang diakui dengan langkah terkait. Saat bukti kurang, terbitkan ulang keadaan yang diperlukan di atas versi terbaru dan tunggu Applied yang cocok. Tahan kedua slot beserta port sampai syarat pelepasan terpenuhi. Di M2 buktikan penerbitan dan penahanan ini. Di M3 uji pula kompensasi lengkap [SCP-0029](../0006-pemulihan-rilis.md).

### Bukti dari jalur pengguna

Saat memilih tujuan, Gateway mengaitkan snapshot aktif, `assignment_id`, `revision_id` dan slot dengan permintaan sampai selesai. Sediakan penghitung OBS-04 dari [SCP-0023](../../mandor-gateway/0002-snapshot-dan-rute.md) sejak M2. Tampilan lima menit memisahkan `user`, `synthetic` dan `probe`. Laporan setiap lima detik. Jika laporan hilang atau berumur lebih dari 15 detik, tandai usang dan tampilkan waktu bukti terakhir. Jika hitungan pengguna segar dan nol, tampilkan “Rute aktif, belum ada trafik pengguna”. Rilis teknis dapat selesai tanpa pengguna pertama.

Pemilik ERP mendaftarkan uji baca tanpa efek samping per layanan dan environment. Simpan versi uji, jalur, tenggat dan hasil yang diharapkan. Batasi tujuan pada layanan terkait. Uji wajib saat pilot atau sesuai kebijakan. Selama observasi 30 detik per slot dan 60 detik terakhir, jalankan melalui Gateway dengan identitas tepercaya. Cocokkan hasil serta revisi yang menjawab dan simpan waktu, versi uji dan hasil tanpa isi transaksi. Hasil dari revisi lain tidak meluluskan kandidat. Bila uji wajib gagal atau hasilnya belum dapat dibuktikan, tahan langkah berikutnya, lindungi versi sehat dan tampilkan alasannya. Satu respons pengguna yang gagal tidak memerintahkan rollback otomatis.

### Diagnosis yang sama untuk CLI dan Console

`GET /api/v1/deployments/{id}` dan `GET /api/v1/services/{id}` menyajikan `traffic`, `diagnosis` dan `rollback` sesuai izin. Bentuk `diagnosis` dari aturan deterministik dengan `code`, `evidence`, `next_action` dan `observed_at`. Tunjukkan tahap, revisi, slot, bukti yang gagal atau belum ada serta waktu pengamatan. Bedakan kegagalan fungsi, probe, rute yang belum diakui dan data usang. Bila bukti tidak cukup, sarankan verifikasi, tanpa menyimpulkan layanan pulih. Rekomendasi tidak mengubah keadaan. Setiap rilis yang diterima menyertakan `rollback` sesuai [SCP-0018](../0003-draft-dan-preview.md), termasuk ketika belum ada target.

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
| Inspeksi rilis dan layanan | traffic, diagnosis, rollback | Penghitung Gateway per revisi, hasil uji baca, waktu pengamatan, bukti probe, status drain dan penilaian REL-05 |
| Verifikasi | jejak gagal dan sukses tanpa trafik pengguna | Bukti B01, B02, B03, B04, B05 dan bukti lokal terkait T06, T09, T10, T22, T23, T29 |

**Key invariants** · Tiga probe sukses dan seluruh Applied yang cocok wajib tersedia. Kegagalan uji baca ERP menahan pergantian berikutnya dan melindungi versi sehat meski /ready menjawab 200.

**Security model** · Developer nonproduksi atau operator sesuai scope. Produksi memerlukan MFA serta approval pada P1.

**Failure modes** · ACK tidak lengkap sesudah 15 detik atau NACK membekukan drain. Terbitkan snapshot pemulihan bernomor lebih tinggi, laporkan selisih dan karantina port yang meragukan.

**Observability** · Catat waktu UTC, hasil dan alasan. Gunakan 202 deployment_id dan status_url, generation, langkah dan ACK sebagai bukti setelah penyaringan. Hilangkan token, nilai secret dan isi permintaan.

**Critical test scenarios**

Simpan candidate_id, kasus, putaran, hasil klien tersanitasi dan inventaris awal serta akhir. Pisahkan rekaman simulasi dari hasil integrasi. Cocokkan CLI dan Console pada penerimaan M2 setelah kedua klien tersedia.

- AC-1 · Kirim 100 permintaan lab pada dua revisi. Selesaikan sebagian sesudah rute berganti. Cocokkan jejak klien dengan penghitung tiap revisi dan slot. Ulangi saat hanya ada probe dan saat laporan terputus.
- AC-2 · Di grup bersama, tunda ACK A, selesaikan B dan mulai ulang Manager. Pastikan B tetap baru dan lease A terlindungi. Ulangi dengan checksum salah, lalu dengan /ready 200 di dua revisi tetapi uji baca revisi baru gagal selama observasi slot pertama.
- AC-3 · T06, T09, T10, T22, T23, T29 · Ganggu endpoint pada detik ke-59 observasi akhir. Mulai uji baca wajib pada detik itu dan tunda laporannya hingga lewat detik ke-60. Pastikan tidak ada Succeeded, penyebab terlihat di kedua klien dan bukti menyebut waktu serta revisi. Ulangi tanpa gangguan dan tanpa pengguna, dengan probe dan uji wajib lulus.

## Build plan

ID tugas bersifat lokal. Rujukan lengkap memakai `docs/specs/mandor-manager/0005-rilis-dua-slot/index.md#B01` dan seterusnya. Estimasi dalam hari orang (HO) untuk satu pelaksana. Tugas setelah B01 memerlukan hasil sebelumnya. HO mencakup uji lokal dan tinjauan GA. Dokumentasi khusus tercatat terpisah bila diperlukan.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0022, SCP-0024 | Hubungkan transaksi preview ke status 202 | satu ID rilis dan riwayat langkah | AC-1 | 1 |
| B02 | B01 | Hubungkan slot pertama dan identitas trafik | slot siap lokal dan atribusi per revisi | AC-1 | 3 |
| B03 | B02 | Urutkan publikasi grup dan cocokkan Applied | snapshot terbaru dan ACK per anggota | AC-1 | 3 |
| B04 | B03 | Uji baca per revisi, lanjutkan slot kedua dan drain | respons klien dan penghitung kedua slot | AC-1 | 3 |
| B05 | B04 | Uji dua layanan, NACK, replay dan kegagalan baca | rute B terjaga, slot A terlindungi dan replay tunggal | AC-2 | 3 |
| B06 | B05 | Uji detik ke-59 dan dokumentasikan diagnosis | jejak gagal dan sukses tanpa trafik pengguna | AC-3 | 1 |

## Consequences

**Positive** · Operator dapat membedakan rute aktif dari respons yang benar-benar diterima pengguna.

**Negative / tradeoffs** · Satu Gateway lambat dapat menahan seluruh rilis.

**Neutral** · Backend menyimpan bukti sesuai versi yang diuji.

## Follow-up

- [ ] Sertakan jejak gagal dan sukses tanpa trafik pengguna dalam tinjauan GA dan catatan rilis.
