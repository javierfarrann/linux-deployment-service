# Linux Service Deployment dengan systemd dan UFW

## Gambaran Umum

Proyek ini mendemonstrasikan cara menjalankan sebuah aplikasi Linux sebagai layanan **systemd** secara aman,
dapat diakses melalui jaringan, dan dikontrol menggunakan firewall **UFW**.

## Mengapa Proyek Ini Dibuat?

Proyek ini dibuat untuk menunjukkan praktik-praktik dasar DevOps, antara lain:

* Menjalankan aplikasi sebagai layanan Linux yang dikelola oleh systemd
* Menerapkan prinsip *least privilege* (menggunakan user non-root)
* Mengekspos layanan secara aman menggunakan aturan firewall
* Melakukan troubleshooting pada masalah umum layanan dan jaringan

Fokus utama proyek ini adalah **keandalan operasional dan kejelasan konsep**, bukan kompleksitas aplikasi.

## Apa yang BUKAN Termasuk dalam Proyek Ini

* Ini **bukan** aplikasi berbasis container
* Ini **bukan** sistem siap produksi
* Proyek ini berfokus pada fundamental layanan Linux sebelum memperkenalkan Docker atau CI/CD

## Arsitektur

Client → Firewall (UFW) → Linux Server → systemd → Aplikasi

## Tech Stack

* Ubuntu 24.04
* systemd
* Python 3
* UFW

## Fitur

* Aplikasi berjalan sebagai user non-root
* Diekspos melalui port yang dapat dikonfigurasi
* Akses diamankan dengan firewall
* Auto-restart ketika aplikasi gagal

## Cara Menjalankan

1. Buka terminal (CLI)
2. Masuk ke direktori root proyek
3. Masuk ke folder `systemd`, di dalamnya terdapat file bernama `linux-deployment.service`
4. Daftarkan service dengan menjalankan perintah berikut di terminal:

```bash
sudo cp linux-deployment.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable linux-deployment
```

5. Jalankan service dengan perintah:

```bash
sudo systemctl start linux-deployment
```

## Verifikasi & Validasi

Langkah-langkah berikut digunakan untuk memastikan service berjalan dengan benar, port terbuka, dan tidak diblokir oleh firewall.

### Cek Status Service dan Port

1. Buka terminal dan masuk ke direktori root proyek
2. Jalankan perintah berikut untuk melihat status service:

```bash
systemctl status linux-deployment
```

Pastikan service `linux-deployment` berstatus **active (running)**.

3. Jalankan perintah berikut untuk melihat port yang sedang digunakan:

```bash
ss -tulnp
```

Pastikan terdapat port `0.0.0.0:3000`.

### Cek Status Firewall

1. Jalankan perintah berikut untuk melihat status UFW:

```bash
sudo ufw status
```

2. Izinkan akses ke port 3000/TCP dengan perintah:

```bash
sudo ufw allow 3000/tcp
```

3. Lakukan pengecekan terakhir dengan menjalankan:

```bash
curl localhost:3000
```

Jika berhasil, berarti service dapat diakses dan firewall tidak memblokir koneksi.

## Masalah Umum

Silakan merujuk ke [Panduan Troubleshooting](docs/troubleshooting.md) untuk masalah umum dan langkah-langkah debugging.
