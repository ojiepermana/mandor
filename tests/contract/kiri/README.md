# Lab Kiri M0

Jalankan hanya dalam VM Linux x86_64 sementara yang boleh direboot. Semua jalur di bawah milik guest. Jangan memasang direktori, socket atau kredensial host ke guest. Gunakan data sintetis. Lihat [hasil pengukuran](../../../docs/scope/index/SCP-0001/development-report.md).

## Menyiapkan guest

1. Gunakan Debian 12 genericcloud amd64, systemd, 2 vCPU, RAM 1536 MiB dan disk overlay 6 GiB. Pada arm64, jalankan QEMU TCG dalam container sementara tanpa privileged. Contoh parameter QEMU berikut mengasumsikan seed NoCloud dengan kunci publik sementara. Hanya container pembungkus yang dapat mengakses port SSH loopback. Jangan menerbitkan port.
2. Cocokkan SHA512 image dengan daftar Debian dan SHA256 paket kiri-lite_0.3.4_amd64.deb dengan SHA256SUMS-linux dari download.runkiri.com sebelum instalasi. Gunakan seed untuk memindahkan paket ke guest. Periksa arsitektur, versi, cgroup v2, veth, overlay, bridge dan tracefs.
3. Buat /etc/kiri/no-docker-sock sebelum memasang paket. Beri akses grup kiri hanya kepada pengguna uji agent. Aktifkan kiri.service. Periksa izin socket 0660 root:kiri. Semua panggilan API memakai akun agent dan socket eksplisit. Jangan baca basis data engine.

```sh
qemu-img create -f qcow2 -F qcow2 -b ./debian-12-genericcloud-amd64.qcow2 disk.qcow2 6G
qemu-system-x86_64 -accel tcg -cpu max -smp 2 -m 1536 \
  -drive file=disk.qcow2,if=virtio,format=qcow2 \
  -drive file=seed.iso,if=virtio,format=raw,readonly=on \
  -nic user,model=virtio-net-pci,restrict=on,hostfwd=tcp:127.0.0.1:2222-:22 \
  -display none -serial file:console -monitor none -daemonize
```

## B01 dan B02

Buat namespace gw dan outside dengan veth ke guest. Gunakan pasangan alamat 10.7.41.2/24 dan 10.7.41.1/24 untuk gw, 10.7.42.2/24 dan 10.7.42.1/24 untuk outside. Pulihkan otomatis saat boot sebelum unit kiri. Gunakan loopback guest sebagai registry TLS.

Salin registry.py dan biner busybox-static Debian amd64 (SHA256 3d9f2889d6782537624a4e1a10e68a2ddd53e0ee8bac02676f27308f42ec6bf6) ke /opt/lab sebagai registry.py dan busybox. Buat sertifikat lab lokal untuk IP 127.0.0.1 dan localhost, dengan berkas crt dan key mode 0600. Percayai sertifikat hanya dalam guest lalu restart unit Kiri. Jalankan dari /opt/lab.

```sh
systemd-run --unit=lab-reg -p WorkingDirectory=/opt/lab /usr/bin/python3 registry.py
api() {
  endpoint=$1
  shift
  runuser -u agent -- curl --max-time 25 -sS --fail-with-body \
    --unix-socket /run/kiri/docker.sock "http://localhost/v1.48/$endpoint" "$@"
}
api version
api 'containers/json?all=1'
api "images/create?fromImage=127.0.0.1:5443/mandor/probe&tag=$(cat digest)&platform=linux%2Famd64" -XPOST
api "images/127.0.0.1:5443/mandor/probe@$(cat digest)/json"
```

Pastikan inventaris kosong, tidak ada error pada aliran pull, RepoDigests cocok dan platform linux/amd64 sebelum create. Gunakan JSON berikut dengan mengganti DIGEST memakai isi berkas digest, termasuk awalan sha256.

```json
{
  "Image": "127.0.0.1:5443/mandor/probe@DIGEST",
  "Labels": {"mandor.install":"lab","mandor.assignment":"one"},
  "ExposedPorts": {"8080/tcp":{}},
  "HostConfig": {
    "CpuPeriod":100000, "CpuQuota":50000, "Memory":536870912, "PidsLimit":256,
    "PortBindings":{"8080/tcp":[{"HostIp":"10.7.41.1","HostPort":"18080"}]},
    "RestartPolicy":{"Name":"unless-stopped"}
  }
}
```

Simpan sebagai spec. Periksa ID dan label lab sebelum operasi yang mengubah container. Hentikan bila inventaris berbeda.

```sh
api 'containers/create?name=one' -XPOST -H 'Content-Type: application/json' -d @spec
api containers/one/start -XPOST
api containers/one/json
api 'containers/json?all=1&filters=%7B%22label%22%3A%5B%22mandor.assignment%3Done%22%5D%7D'
ip netns exec gw curl -fsS -m 3 http://10.7.41.1:18080/health
api 'containers/one/logs?stdout=1&stderr=1'
api 'containers/one/stats?stream=false'
api "events?since=$(($(date +%s)-120))&until=$(date +%s)" --max-time 5
api 'containers/one/stop?t=2' -XPOST
api containers/one -XDELETE
api 'containers/json?all=1'
```

Ulangi create dan start untuk B02. Ambil path cgroup v2 dari /proc/PID/cgroup milik State.Pid. Cocokkan ID lengkap dengan basename direktori. Periksa cpu.max, memory.max, pids.max dan listener ss. Jalankan helper beban hanya di cgroup tersebut, satu per satu. Verifikasi penghitung seperti pada [bukti B02](../../../docs/scope/index/SCP-0001/development-report.md#b02). Setelah pengukuran, hentikan dan hapus objek B02.

## B03 dan B04

Profil final memakai aturan berikut dalam guest khusus. Pasang saat boot melalui lab-net.service bertipe oneshot dengan RemainAfterExit=yes, sebelum kiri.service. Aktifkan tracefs sched_process_exec dan siapkan veth terlebih dahulu. Tandai LAB_NETWORK_READY di trace_marker hanya setelah perintah terakhir berhasil. Hentikan unit jika salah satu perintah gagal. Pada kiri.service gunakan Requires=lab-net.service dan After=lab-net.service. Di ExecStartPre periksa kedua aturan PREROUTING dan DROP dengan iptables -t raw -C. Jangan memakai INPUT sebagai pengganti.

```sh
iptables -t raw -N LAB_GUARD
iptables -t raw -A LAB_GUARD -i vgw -s 10.7.41.2 -j RETURN
iptables -t raw -A LAB_GUARD -j DROP
iptables -t raw -I PREROUTING 1 -d 10.7.41.1 -p tcp --dport 18080 -j LAB_GUARD
```

Pasang tmpfs khusus /run/one sebesar 1 MiB, nosuid,nodev,noexec. Buat berkas sintetis required mode 0400, lalu remount read only. Tambah HostConfig.Binds berupa ["/run/one/required:/required:ro"] dan gunakan Cmd berikut saat create.

```json
["/bin/busybox","sh","-c","read -r value < /required && test -n \"$value\" || exit 42; exec /bin/busybox httpd -f -p 8080 -h /www"]
```

Jalankan tiga putaran per baris. Periksa inventaris, batas dan bind setiap kali. Gunakan waktu UTC untuk hasil dan jam monoton guest untuk urutan boot.

| Gangguan | Cara mengukur |
| --- | --- |
| Proses | Verifikasi PID dari inspect milik ID dan cgroup lab, kirim SIGKILL hanya pada PID itu. Tunggu PID baru. |
| Daemon | Awali permintaan Gateway, hentikan kiri.service, cek PID, koneksi dan probe saat inactive. Hidupkan kembali. Catat jeda tanpa menganggap koneksi bertahan. |
| Host | Tanpa pemulihan otomatis berkas, reboot guest dengan systemctl reboot. Cocokkan perubahan boot_id. Jalankan probe tiap 250 ms dari gw sejak sebelum Kiri. Pastikan tidak ada exec aplikasi maupun koneksi sukses. Ulangi pemeriksaan setelah mount tmpfs dengan size invalid ditolak. Pulihkan tmpfs dan mode, tulis MOUNT_READY ke trace_marker. Hentikan probe negatif. Kirim POST start hanya bila belum berjalan. Pastikan satu PID unik untuk kedua exec BusyBox setelah penanda dan tiada sebelumnya. |

Setiap kali, tuntut satu assignment berlabel sama dan tiga probe /health berurutan 200 sebelum menganggap Ready. Tambahkan rute dengan ip -n outside route replace 10.7.41.1/32 via 10.7.42.1. Ulangi akses dari gw dan outside ke 10.7.41.1:18080. Hanya gw boleh sukses. Pastikan penghitung DROP naik dan akses outside ke 10.7.42.1:18080 juga gagal.

Untuk digest yang tidak ada, ulangi pull dengan 64 angka nol. Bila aliran mengandung error atau inspect gagal, jangan kirim create. Pastikan inventaris tidak bertambah. Simulasikan lima crash proses dalam sepuluh menit, verifikasi pemulihan setiap kali lalu stop eksplisit. Periksa PID nol, tidak ada trafik dan tidak ada restart. Hapus hanya objek lab yang identitasnya cocok.

## B05

Catat versi dan konfigurasi lengkap, termasuk penolakan pada kombinasi yang gagal. Simpan hasil tersanitasi di luar guest. Matikan guest lalu buang container pembungkus beserta disk, kunci dan sertifikat sementara. Jangan mengubah runtime bersama.

## Pemeriksaan ulang

Gunakan hostname kiri01 dan jalankan `python3 check.py ID_LENGKAP` sebagai administrator di guest setelah pemulihan. Ambil ID dari create pada awal putaran. Skrip mengakses API hanya sebagai agent, memeriksa cgroup, bind, tiga probe dan penolakan dari outside. Selesaikan rute uji terlebih dahulu. Skrip keluar dengan kode selain nol jika bukti tidak cocok. Urutan exec, kegagalan mount, beban resource, digest salah, crash dan stop tetap memerlukan pengukuran terpisah di atas.
