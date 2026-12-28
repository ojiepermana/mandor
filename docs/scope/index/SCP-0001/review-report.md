# Tinjauan independen SCP-0001

Reviewer review01 pada gpt-6.2-sol high membaca tujuh berkas dalam diff 0250b36..eafb3e4. Penulis sumber gpt-6.3-astra medium. Metadata sesi Codex mengonfirmasi kedua model. Tinjauan statis tanpa perubahan sumber dan tanpa eksekusi runtime.

**Approve with nits.** Tidak ada temuan yang menghalangi. B01 sampai B05 mendukung ketiga AC untuk profil lokal. Bind privat dan INPUT gagal pada jalur yang memiliki rute. Filter profil final mendahului Kiri. Kesimpulan tidak menjamin kontinuitas saat daemon berhenti atau penerimaan di Proxmox.

## Pelengkap prosedur untuk mengulang pengukuran

Dua catatan minor pada [prosedur lab](../../../../tests/contract/kiri/README.md) diselesaikan dengan langkah berikut. Gunakan langkah ini saat mengulang tes.

1. Baris 84 sampai 96. Shell read gagal jika berkas tidak diakhiri LF. Setelah setiap mount baru buat satu baris nonkosong dengan `printf 'synthetic\n' > /run/one/required`, jalankan `chmod 0400 /run/one/required`, remount read only, periksa findmnt dan stat, lalu tulis penanda MOUNT_READY sebelum start.
2. Baris 96 sampai 100. Aktifkan unit lab-watch.service pada setiap boot dengan Requires dan After untuk lab-net.service serta Before untuk kiri.service. Jalankan probe melalui ip netns exec gw setiap 250 ms, simpan waktu monoton dan hasil koneksi di /run/probes. Verifikasi nol koneksi berhasil sebelum pemulihan. Sesudah lima crash, cek exited, PID nol, penghitung lima dan penolakan probe dua kali setelah stop. Jalankan systemctl restart kiri, tunggu lima detik dan ulangi inspect. Exited, PID nol dan penghitung yang sama wajib bertahan.
