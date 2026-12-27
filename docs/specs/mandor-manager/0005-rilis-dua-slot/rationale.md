# Alasan keputusan · Menyelesaikan rilis dua slot setelah bukti trafik

[Kembali ke spesifikasi](index.md)

## Context

Tim Backend menangani bagian ini di `mandor-manager`. Mengaitkan progres deploy dengan kesiapan dari jalur pengguna.

Target M2 memerlukan bukti pada batas komponen ini. Status berhasil menunggu kedua slot sehat, konfirmasi rute, akhir drain dan observasi akhir 60 detik.

## Options considered

### Option 1: Satu slot per putaran dengan bukti ACK aktif

**Pros**: Status berhasil mengikuti trafik yang sepenuhnya dilayani. (basis: PRD 03, 11, 15, 21)

**Cons**: Satu Gateway lambat dapat menahan seluruh rilis.

### Option 2: Mengganti semua slot dalam satu gelombang

**Pros**: Lebih cepat bila kapasitas berlebih. (basis: perbandingan terhadap PRD 03)

**Cons**: Memerlukan surge lebih besar dan memperluas dampak kegagalan.

## Rationale

Status berhasil mengikuti trafik yang sepenuhnya dilayani. Pilihan ini penting pada M2 karena mengaitkan progres deploy dengan kesiapan dari jalur pengguna. Mengganti semua slot dalam satu gelombang juga layak dipertimbangkan. Memerlukan surge lebih besar dan memperluas dampak kegagalan.

## References

**Project sources** · [PRD v1.1](../../../prd.md), 03, 11, 15, 21, US-01, REL-01, REL-02, API-01, API-02 dan [SCP-0025](../../../scope/mandor-manager/scope.md#scp-0025).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
