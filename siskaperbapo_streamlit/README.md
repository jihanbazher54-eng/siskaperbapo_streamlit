# SISKAPERBAPO Scraper + Streamlit Dashboard

Project ini melakukan scraping tabel harga kabupaten/kota dari SISKAPERBAPO Jawa Timur, menyimpan data secara incremental ke SQLite, dan menampilkannya dengan Streamlit.

## 1. Instalasi (Windows PowerShell)

```powershell
cd siskaperbapo_streamlit
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Pastikan Google Chrome sudah terpasang. Selenium modern memakai Selenium Manager sehingga biasanya tidak perlu mengunduh `chromedriver.exe` secara manual.

## 2. Uji scraper dahulu

Karena website dapat berubah selector/struktur DOM, uji satu komoditas dan satu hari dalam mode browser terlihat:

```powershell
python scraper.py --start 2026-09-05 --end 2026-09-05 --commodity "Bawang Merah" --headed
```

Jika berhasil, data masuk ke `data/siskaperbapo.db`.

## 3. Scraping historis 1 Jan 2024 - 5 Sep 2026

Semua komoditas:

```powershell
python scraper.py --start 2024-01-01 --end 2026-09-05
```

Satu komoditas saja:

```powershell
python scraper.py --start 2024-01-01 --end 2026-09-05 --commodity "Bawang Merah"
```

Scraper mempunyai mode resume. Kombinasi tanggal+komoditas yang sudah `ok` di `scrape_log` akan dilewati. Jadi proses aman dihentikan dan dilanjutkan.

## 4. Jalankan dashboard localhost

```powershell
streamlit run dashboard.py
```

Buka alamat yang diberikan Streamlit, biasanya `http://localhost:8501`.

## 5. Data terbaru / near-real-time

Pada sidebar dashboard ada tombol **Ambil data terbaru sekarang**. Tombol tersebut menjalankan scraper untuk tanggal hari ini lalu dashboard membaca ulang SQLite.

Untuk pembaruan otomatis tanpa menunggu tombol, cara paling stabil di Windows adalah Task Scheduler menjalankan command berikut tiap 15/30/60 menit:

```powershell
cd C:\path\ke\siskaperbapo_streamlit
.\.venv\Scripts\python.exe scraper.py --start 2026-09-05 --end 2026-09-05 --no-resume
```

Catatan: untuk tanggal yang selalu mengikuti hari ini, buat file `update_today.py` atau gunakan command PowerShell yang menghasilkan tanggal saat ini. Dashboard sendiri tidak perlu direstart karena pembacaan data menggunakan cache 60 detik.

## 6. Catatan penting

- Ini scraping UI/DOM karena endpoint internal resmi situs belum dapat diverifikasi dari lingkungan ini. Untuk performa jauh lebih cepat, buka Chrome DevTools > Network > Fetch/XHR, klik Refresh di SISKAPERBAPO, lalu identifikasi request JSON yang membawa tanggal, komoditas, dan tabel harga. Jika endpoint itu tersedia, scraper sebaiknya diganti ke `requests.Session()` agar puluhan kali lebih cepat.
- Jangan membuat interval terlalu agresif. Untuk dashboard harga harian, 15-60 menit umumnya sudah memadai.
- Historical all-commodity dapat menghasilkan puluhan ribu kombinasi tanggal × komoditas, jadi jalankan sekali sebagai backfill, lalu setelah itu hanya incremental hari terbaru.
