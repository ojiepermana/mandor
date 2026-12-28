# Alasan keputusan · Menyatukan tema dan aksesibilitas tiga aplikasi

[Kembali ke spesifikasi](index.md)

## Context

Tim Frontend menangani bagian ini di `brand`. Menyediakan kerangka publik dan privat yang konsisten dan terpisah.

Target M1 memerlukan bukti pada batas komponen ini. M1 menguji navigasi keyboard, fokus, kontras dan label status pada tiga kerangka di dua tema dan tiga lebar layar. Pada M3, ulangi pengujian dengan konten publik sesudah demo HTTPS.

## Options considered

### Option 1: Tema resmi dengan tabel status ringkas

**Pros**: Status dan tindakan tetap terbaca dalam dua tema. (basis: PRD 19, 20, UI-00, UI-01)

**Cons**: Perubahan token perlu diuji pada tiga target.

### Option 2: Tata letak longgar per aplikasi

**Pros**: Memberi ruang untuk uraian panjang. (basis: perbandingan terhadap PRD 19)

**Cons**: Operator harus menggulir untuk membandingkan slot.

## Rationale

Status dan tindakan tetap terbaca dalam dua tema. Pilihan ini penting pada M1 karena menyediakan kerangka publik dan privat yang konsisten dan terpisah. Tata letak longgar per aplikasi juga layak dipertimbangkan. Operator harus menggulir untuk membandingkan slot.

## References

**Project sources** · [PRD v1.2](../../../prd.md), 19, 20, UI-00, UI-01, UI-02, UI-05, WEB-02 dan [SCP-0009](../../../scope/brand/scope.md#scp-0009).

**Practices & standards** · Tracer Bullet, pengujian kontrak dan pemeriksaan hasil dari sisi pengguna.

**Links** · Tidak ada tautan luar terverifikasi tambahan untuk keputusan ini.
