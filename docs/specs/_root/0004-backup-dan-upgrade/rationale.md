# Alasan keputusan · Memulihkan backup harian dan meningkatkan versi bertahap

[Kembali ke spesifikasi](index.md)

## Context

Tim Operasi menangani bagian ini di `_root`. Melindungi data kendali serta aplikasi yang lebih baru dari backup.

Target M3 memerlukan bukti pada batas komponen ini. Restore memakai epoch lebih tinggi meski satu node absen. Node lama wajib sinkron penuh dan upgrade menjaga kompatibilitas dua versi.

## Options considered

### Option 1: Restore terisolasi sebelum membuka penulis

**Pros**: Workload setelah backup dapat dipertahankan. (basis: PRD 22, 26, 27, DR-01)

**Cons**: Konflik memerlukan keputusan manusia.

### Option 2: Mengembalikan langsung database pada host lama

**Pros**: Waktu persiapan singkat. (basis: perbandingan terhadap PRD 22)

**Cons**: State usang dapat segera memicu penimpaan.

## Rationale

Setelah restore, agregat historis tidak menunjukkan trafik saat ini. Menunggu laporan baru dan memeriksa ulang bukti pemulihan mencegah keputusan dari data lama.

Backup bisa lebih tua daripada masa kendali yang terakhir dilihat node. Penghitung terpisah membuat urutan tetap dapat dibuktikan ketika satu node hilang. Biayanya adalah pengelolaan satu catatan pemulihan tambahan. Tanpa catatan tepercaya, keselamatan penulis lebih penting daripada memenuhi target waktu.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 22, 26, 27, DR-01, DR-02, UPG-01, RPC-03 dan [SCP-0035](../../../scope/_root/operasi.md#scp-0035).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
