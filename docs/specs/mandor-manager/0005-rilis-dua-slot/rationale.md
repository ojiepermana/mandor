# Alasan keputusan · Menyelesaikan rilis dua slot setelah bukti trafik

[Kembali ke spesifikasi](index.md)

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Mengaitkan progres deploy dengan kesiapan dari jalur pengguna.

Target M2 memerlukan bukti pada batas komponen ini. Rilis memerlukan dua slot sehat, rute terkonfirmasi, drain selesai dan 60 detik observasi akhir tanpa gangguan. Kegagalan pada detik ke-59 mencegah sukses.

## Options considered

### Option 1: Satu slot per putaran dengan bukti ACK aktif

**Pros**: Status berhasil mengikuti trafik yang sepenuhnya dilayani. (basis: PRD 03, 11, 15, 21)

**Cons**: Satu Gateway lambat dapat menahan seluruh rilis.

### Option 2: Mengganti semua slot dalam satu gelombang

**Pros**: Lebih cepat bila kapasitas berlebih. (basis: perbandingan terhadap PRD 03)

**Cons**: Memerlukan surge lebih besar dan memperluas dampak kegagalan.

## Rationale

Saat dua revisi melayani rute yang sama, status Applied hanya membuktikan konfigurasi aktif. Penghitung di titik pemilihan tujuan dan hasil uji baca menunjukkan revisi yang benar-benar menjawab serta apakah fungsi ERP masih bekerja. Menahan slot sehat selama pengamatan menambah waktu rilis dan memberi operator jalur pemulihan saat fungsi gagal. Penerbitan terurut per grup mencegah pemulihan satu layanan menimpa perubahan layanan lain.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 01, 03, 11, 14, 15, 21, 25, US-01, REL-01, REL-02, API-01, API-02, DX-01, OBS-04, REL-04, REL-05, GW-04 dan [SCP-0025](../../../scope/mandor-manager/scope.md#scp-0025).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
