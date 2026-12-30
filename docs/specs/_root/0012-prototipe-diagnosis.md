# 0012. Menguji diagnosis rilis campuran di lab

**Status**: Proposed

## Summary

Menguji apakah operator dapat memilih langkah aman dari satu ringkasan sebelum membangun fondasi lengkap.

[SCP-0060](../../scope/_root/fondasi.md#scp-0060) · M0b · P0 · _root · CROSS-CUTTING · GA · Tracer Bullet

[PRD v1.2](../../prd.md) · 01, 11, 14, 25, DX-01, OBS-04, REL-04, REL-05

Prasyarat teknis · [SCP-0001](../mandor-runtime-kiri/0001-pemulihan-linux.md), [SCP-0002](../mandor-gateway/0001-rotasi-dua-domain.md), [SCP-0003](0001-kompatibilitas-web.md), [SCP-0059](0011-baseline-diagnosis.md).

Area sasaran · `tests/e2e/`, `tests/failure/`.

## Requirements

**User stories**

Sebagai operator siaga saya perlu mengidentifikasi revisi dan tindakan aman berdasarkan bukti yang tersedia.

**Acceptance criteria**

- **AC-1**: Dua versi sintetis pada dua Worker memberi respons pembeda melalui satu Gateway. Manager minimal mencatat pilihan dan hasil.
- **AC-2**: Ringkasan memisahkan respons per revisi, probe, nol dan data usang saat satu versi gagal uji bisnis.
- **AC-3**: Operator independen mengenali revisi terdampak, menjelaskan bukti dan memilih langkah aman tanpa SSH. Simulasi ditandai.

## Decision

Gabungkan jalur HTTP nyata dan simulasi terlabel. Prototipe visual murni tidak membuktikan atribusi respons saat rute berganti.

## Feature design

### Batas empat hari orang

Mulai hanya setelah ketiga matriks dan baseline manusia SCP-0059 B03 lulus. Pertahankan isolasi lokal, PostgreSQL dummy dan generator sintetis dari B01. Data lab tidak membuktikan kecukupan sampel ERP.

Pakai VM lab dengan dua versi approval-api sintetis, satu Gateway Pingora, dua Worker dan pengendali minimal yang berperan sebagai Manager. Izinkan pengaturan rute manual dan pemutaran ulang event untuk bagian yang belum tersedia, termasuk simulasi ACK hilang. Tampilkan asal setiap bukti. Jangan menghubungkan data, pengguna atau jalur produksi. Jangan membawa jalan pintas prototipe ke produk.

Klien lab mencocokkan 100 respons dengan identitas versi yang disajikan oleh backend sintetis. Tahan satu respons selama perubahan rute. Kelompokkan menurut pilihan awal. Pisahkan kelas synthetic dari user dan probe. Gunakan rekaman buatan berlabel untuk menampilkan kelas user. Tampilkan satu ringkasan berisi status proses, readiness, ACK, respons per revisi, waktu dan kegagalan fungsi. Putuskan laporan lebih dari 15 detik dan bedakan dari laporan segar bernilai nol.

Biarkan /ready mengembalikan 200 sementara pembacaan persetujuan versi baru gagal. Tahan langkah berikut, lindungi versi sehat dan peragakan pemulihan terbatas pada lab. Operator harus menolak rollback ketika bukti skema kedaluwarsa. Verifikasi juga pilihan aman ketika bukti lengkap. Ukur waktu dengan rubrik SCP-0059. QA AI terpisah menilai hasil secara privat untuk eksplorasi M0b saja. Sebelum setiap T29 di M3 dan M4, QA manusia independen wajib mengesahkan protokol dan pasangan baru. Pengesahan AI eksploratif tidak berlaku untuk penerimaan atau klaim 10×. Hasil evaluasi ini tidak menggantikan implementasi M2, uji pemulihan M3 atau pengukuran T29.

Jika tidak cukup waktu atau bukti, catat apa yang belum terbukti dan tunda SCP-0004. Putuskan perbaikan serta biaya putaran baru. Wajib ada hasil jalur nyata dua backend melalui Gateway dan keputusan benar tanpa bantuan untuk maju. Jangan menyimpulkan manfaat 10× dari prototipe.

**Critical test scenarios**

- AC-1 · Tahan respons awal saat rute berubah dan periksa identitasnya pada klien.
- AC-2 · Simulasikan probe hijau saat transaksi gagal. Tahan rilis dan bedakan laporan usang dari trafik nol.
- AC-3 · Berikan kasus tersamar pada operator. Pilihan berbahaya menahan fondasi dan memicu evaluasi ulang.

## Build plan

Estimasi dalam hari orang untuk satu pelaksana. Setiap hasil adalah prasyarat tugas berikutnya.

| ID | Prasyarat | Pekerjaan | Bukti selesai | AC | HO |
| --- | --- | --- | --- | --- | --- |
| B01 | SCP-0001, SCP-0002, SCP-0003, SCP-0059 | Hubungkan dua backend dan Gateway lab | respons pembeda dan peta komponen simulasi | AC-1 | 1 |
| B02 | B01 | Bandingkan 100 permintaan dengan ringkasan | atribusi tetap benar selama alih rute | AC-2 | 1 |
| B03 | B02 | Gagalkan fungsi baca dan putus laporan | bukti versi sehat, nol dan data usang | AC-2 | 1 |
| B04 | B03 | Uji keputusan operator dan tinjau hasil | putusan lanjut atau ulang beserta alasan | AC-3 | 1 |

## Consequences

Batas biaya menjaga eksperimen tetap kecil. Semua bukti produk diulang pada integrasi sebenarnya.

## Follow-up

- [ ] Tautkan temuan ke T29 dan catat keputusan lanjut, ulang atau tahan beserta pemiliknya.
