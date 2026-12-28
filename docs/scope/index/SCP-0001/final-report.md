# Pemulihan container Kiri · M0 · SCP-0001

**Lulus untuk profil lab lokal dengan filter sebelum Kiri.** Tim Runtime dapat melanjutkan evaluasi integrasi menggunakan kiri-lite 0.3.4 di Linux amd64 dengan batas di bawah. Pengguna mengizinkan VM lokal terisolasi untuk eksperimen ini. Proxmox belum diuji. Hasil tidak memberikan persetujuan produksi.

## Keputusan untuk operator

1. Terapkan filter pada raw PREROUTING sebelum Kiri dapat aktif. Izinkan hanya jalur Gateway yang disetujui ke port privat aplikasi. Bind privat saja dan filter INPUT masing masing gagal membatasi klien yang memiliki rute ke alamat tersebut. [Bukti penolakan dan profil gagal](development-report.md#b04).
2. Saat boot, biarkan berkas wajib tetap absen sampai sumber sah tersedia. Pasang tmpfs khusus, periksa izin dan bind berkas hanya baca. Verifikasi inventaris dahulu, lalu jalankan satu start bila perlu. Tunggu tiga probe baru sebelum memberi trafik. Jangan menyimpan salinan persisten.
3. Siapkan jeda saat menghentikan daemon. Pada ketiga penghentian teratur, proses lama hilang dan koneksi baru ditolak sampai pemulihan. Kelangsungan proses selama daemon mati belum dapat dijamin. Jangan mengandalkan profil ini untuk layanan yang mensyaratkannya.

## Bukti

| Kriteria | Hasil |
| --- | --- |
| AC-1 | [Beban B02](development-report.md#b02) membuktikan throttling CPU, batas 512 MiB dan penolakan tugas ke 257. [Pengulangan independen](test-report.md#sembilan-putaran) memulihkan satu assignment pada tiga restart proses, tiga restart daemon dan tiga reboot guest dengan batas serta port tetap. |
| AC-2 | Akses luar ke alamat privat gagal pada profil final. Referensi digest yang tidak tersedia menahan create. [Lima crash dan stop](test-report.md#digest-crash-dan-stop) berakhir dengan PID nol dan tidak memicu restart setelah daemon kembali. |
| AC-3 | Trace kernel mengonfirmasi nol exec aplikasi sebelum mount sah pada ketiga reboot. Setelah pemulihan, satu PID per boot dan tiga respons 200 baru. [Keputusan per konfigurasi](development-report.md#b05). |

Satu percobaan independen terputus akibat kehabisan memori pembungkus. Percobaan itu dan boot pemulihan tidak dihitung. Tiga reboot lengkap lulus sesudah cache translasi TCG dibatasi 96 MiB. Untuk mengulang, gunakan parameter `-accel tcg,tb-size=96` dalam [panduan lab](../../../../tests/contract/kiri/README.md) dan ikuti [pelengkap prosedur](review-report.md#pelengkap-prosedur-untuk-mengulang-pengukuran).

Guest dipadamkan setelah penghapusan objek dan verifikasi inventaris kosong. Container pembungkus beserta disk, kunci dan sertifikat sementara sudah dihapus. Tidak ada migrasi data produk. Untuk membatalkan percobaan, hentikan dan buang hanya VM lab beserta pembungkusnya. Ulangi T02 dengan distribusi berkas resmi di M2. Uji kembali sebelum mengubah versi, kernel, jenis mount atau kebijakan jaringan.

## Riwayat

| Revisi | Hasil |
| --- | --- |
| eafb3e4 | [Fixture dan pengukuran pengembangan](development-report.md) |
| 6ea4cb4 | [Tinjauan independen](review-report.md) dengan dua penjelasan prosedur yang dikonfirmasi reviewer |
| 620c3da | [Pengujian independen](test-report.md) atas sumber yang sama |

Leader Astra memakai sesi anak dua arah. Desain yang dicentang dipertahankan. Publikasi langsung ke main tanpa PR mengikuti instruksi pengguna. Status done terbatas pada eksperimen M0 ini.
