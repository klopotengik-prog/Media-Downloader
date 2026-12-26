# 🎬 Media Downloader Pro

<div align="center">

![Version](https://img.shields.io/badge/version-1.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-lightgrey)
![License](https://img.shields.io/badge/license-MIT-orange)

**Tool Windows untuk download semua media (gambar, video, audio) dari website manapun**

[🚀 Quick Start](#-quick-start) • [📖 Tutorial](#-tutorial-lengkap) • [✨ Fitur](#-fitur-utama) • [📥 Download](#-download)

</div>

---

## 📋 Daftar Isi

- [Tentang](#-tentang)
- [Fitur Utama](#-fitur-utama)
- [Quick Start](#-quick-start)
- [Tutorial Lengkap](#-tutorial-lengkap)
- [Download & Install](#-download--install)
- [Cara Penggunaan](#-cara-penggunaan)
- [CLI Version](#-cli-version)
- [Troubleshooting](#-troubleshooting)
- [FAQ](#-faq)
- [Kontribusi](#-kontribusi)
- [License](#-license)

---

## 🎯 Tentang

**Media Downloader Pro** adalah tool Windows yang dirancang untuk membantu Anda mendownload semua media dari sebuah website dengan mudah dan cepat. Tool ini dapat mendeteksi dan mendownload:

- 🖼️ **Gambar** (JPG, PNG, GIF, WebP, SVG, BMP, ICO, TIFF, AVIF)
- 🎥 **Video** (MP4, WebM, AVI, MKV, MOV, FLV, WMV, M4V, TS)
- 🎵 **Audio** (MP3, WAV, OGG, FLAC, AAC, WMA, M4A)
- 📄 **Dokumen** (PDF, DOC, DOCX, ZIP, RAR, 7Z, EPUB)
- 📡 **Stream** (M3U8, MPD)

Tool ini menggunakan teknik **deep scanning** untuk mendeteksi media dari berbagai sumber:
- Tag HTML (`<img>`, `<video>`, `<audio>`, `<a>`, `<iframe>`)
- Atribut dinamis (`data-src`, `data-lazy-src`, `srcset`)
- Meta tags (`og:image`, `og:video`, `twitter:image`)
- CSS background-image
- JavaScript inline URLs
- JSON-LD structured data

---

## ✨ Fitur Utama

### 🎨 GUI Version
- ✅ **Interface Modern** - Dark mode yang nyaman di mata
- ✅ **Real-time Progress** - Progress bar dan log aktivitas
- ✅ **Filter Media** - Pilih tipe media yang ingin didownload
- ✅ **Multi-threading** - Download cepat dengan 1-20 thread
- ✅ **Auto Categorize** - File tersimpan otomatis per kategori
- ✅ **Skip Duplicate** - Tidak download file yang sudah ada
- ✅ **Cancel Button** - Bisa batalkan download kapan saja

### 💻 CLI Version
- ✅ **Command Line** - Untuk pengguna advanced
- ✅ **Deep Scan** - Scan semua link internal di website
- ✅ **Customizable** - Atur output folder, tipe media, workers
- ✅ **Verbose Mode** - Detail lengkap proses download
- ✅ **Statistics** - Statistik lengkap setelah download

---

## 🚀 Quick Start

### ⚡ Cara Tercepat (1 Command)

**Untuk pengguna yang sudah punya Python:**

```powershell
# Copy-paste command ini ke PowerShell
powershell -ExecutionPolicy Bypass -Command "& {python -m pip install requests beautifulsoup4 lxml --quiet; python media_downloader.py}"
```

### 📥 Cara Lengkap

**Step 1: Install Python**
```powershell
# Via winget (Windows 10/11)
winget install Python.Python.3.11

# Atau download manual dari:
# https://www.python.org/downloads/
```

**Step 2: Download Tool**
```powershell
# Download semua file dari repository ini
# Atau klik tombol "Code" > "Download ZIP"
```

**Step 3: Jalankan**
```powershell
# Opsi 1: Double-click file ini
RUN_ME.bat

# Opsi 2: Via PowerShell
.\install_and_run.ps1

# Opsi 3: Manual
python media_downloader.py
```

---

## 📖 Tutorial Lengkap

### 📝 Tutorial 1: Download Media dari Website Drama

**Contoh: Download semua media dari https://dramakita.io/drama/barista-di-dunia-kiamat/**

1. **Buka aplikasi**
   - Double-click `RUN_ME.bat` atau jalankan `python media_downloader.py`

2. **Masukkan URL**
   ```
   https://dramakita.io/drama/barista-di-dunia-kiamat/
   ```

3. **Klik "🔍 Scan Media"**
   - Tunggu proses scanning selesai
   - Lihat hasil: berapa gambar, video, audio yang ditemukan

4. **Pilih tipe media**
   - ✅ Gambar (default: aktif)
   - ✅ Video (default: aktif)
   - ✅ Audio (default: aktif)
   - ☐ Dokumen (nonaktifkan jika tidak perlu)

5. **Atur folder output**
   - Default: `C:\Users\[YourName]\Downloads\MediaDownloader`
   - Atau klik "📁 Browse" untuk pilih folder lain

6. **Klik "⬇️ Download Semua"**
   - Lihat progress bar
   - Tunggu sampai selesai
   - File tersimpan di folder yang dipilih

7. **Selesai!**
   - Buka folder output
   - File tersusun rapi per kategori (image/, video/, audio/)

### 📝 Tutorial 2: Menggunakan CLI Version

**Untuk pengguna yang suka command line:**

```powershell
# Basic usage
python media_downloader_cli.py https://dramakita.io/drama/barista-di-dunia-kiamat/

# Dengan opsi custom
python media_downloader_cli.py https://example.com -o ./my_downloads -t image,video -w 10

# Deep scan (scan semua halaman)
python media_downloader_cli.py https://example.com --deep --verbose
```

**Penjelasan opsi:**
- `-o, --output` : Folder output (default: ./downloads)
- `-t, --type` : Tipe media (image,video,audio,document,stream,all)
- `-w, --workers` : Jumlah thread (default: 5)
- `-d, --deep` : Deep scan semua link internal
- `-v, --verbose` : Tampilkan detail lengkap

### 📝 Tutorial 3: Download dari Website dengan Banyak Halaman

**Gunakan deep scan untuk website dengan banyak episode/halaman:**

1. **GUI Version:**
   - Saat ini GUI version hanya scan 1 halaman
   - Untuk multi-page, gunakan CLI version

2. **CLI Version:**
   ```powershell
   python media_downloader_cli.py https://example.com/drama/episode-1/ --deep
   ```
   - Tool akan otomatis scan semua link internal
   - Download media dari semua halaman

### 📝 Tutorial 4: Filter Hanya Video

**Jika hanya ingin download video:**

1. **GUI Version:**
   - Uncheck semua kecuali "🎥 Video"
   - Klik Scan, lalu Download

2. **CLI Version:**
   ```powershell
   python media_downloader_cli.py https://example.com -t video
   ```

### 📝 Tutorial 5: Download Cepat dengan Banyak Thread

**Untuk koneksi internet cepat:**

1. **GUI Version:**
   - Atur thread di opsi (default: 5)
   - Bisa naikkan sampai 20 untuk koneksi sangat cepat

2. **CLI Version:**
   ```powershell
   python media_downloader_cli.py https://example.com -w 15
   ```

---

## 📥 Download & Install

### 📦 File yang Tersedia

| File | Deskripsi | Cara Pakai |
|------|-----------|------------|
| `media_downloader.py` | Versi GUI lengkap | `python media_downloader.py` |
| `media_downloader_cli.py` | Versi Command Line | `python media_downloader_cli.py <URL>` |
| `RUN_ME.bat` | Launcher otomatis | Double-click |
| `install_and_run.ps1` | PowerShell installer | `.\install_and_run.ps1` |
| `AUTO_SETUP.bat` | Self-contained setup | Double-click |
| `README.md` | Dokumentasi ini | Baca saja 😄 |

### 🔧 Prasyarat

- **Python 3.8+** - [Download di sini](https://www.python.org/downloads/)
- **Windows 10/11** - Tool ini untuk Windows
- **Koneksi Internet** - Untuk download dependencies dan media

### 📥 Install Dependencies

```powershell
# Install semua dependencies sekaligus
python -m pip install requests beautifulsoup4 lxml

# Atau install satu per satu
python -m pip install requests
python -m pip install beautifulsoup4
python -m pip install lxml
```

---

## 💡 Cara Penggunaan

### 🎨 GUI Version

1. **Jalankan aplikasi**
   ```powershell
   python media_downloader.py
   ```

2. **Interface utama:**
   - **URL Input** - Masukkan URL website target
   - **Filter Media** - Pilih tipe media (gambar/video/audio/dokumen)
   - **Folder Output** - Pilih lokasi penyimpanan
   - **Scan Button** - Scan media di halaman
   - **Download Button** - Download semua media
   - **Progress Bar** - Lihat progress download
   - **Log Area** - Lihat aktivitas real-time

3. **Workflow:**
   ```
   Input URL → Scan → Pilih Media → Download → Selesai!
   ```

### 💻 CLI Version

**Basic command:**
```powershell
python media_downloader_cli.py <URL> [OPTIONS]
```

**Contoh penggunaan:**

```powershell
# 1. Download semua media
python media_downloader_cli.py https://example.com

# 2. Download hanya gambar dan video
python media_downloader_cli.py https://example.com -t image,video

# 3. Download ke folder custom
python media_downloader_cli.py https://example.com -o C:\MyDownloads

# 4. Deep scan dengan 10 thread
python media_downloader_cli.py https://example.com --deep -w 10

# 5. Verbose mode (detail lengkap)
python media_downloader_cli.py https://example.com --verbose

# 6. Kombinasi semua opsi
python media_downloader_cli.py https://example.com -o ./downloads -t image,video,audio -w 15 --deep --verbose
```

---

## 🔍 Metode Deteksi Media

Tool ini menggunakan berbagai teknik untuk mendeteksi media:

### 1. HTML Tags
- `<img src="...">` - Gambar utama
- `<img data-src="...">` - Lazy loading images
- `<img srcset="...">` - Responsive images
- `<video src="...">` - Video element
- `<source src="...">` - Video/audio sources
- `<audio src="...">` - Audio element
- `<a href="...">` - Download links

### 2. Meta Tags
- `<meta property="og:image" content="...">`
- `<meta property="og:video" content="...">`
- `<meta name="twitter:image" content="...">`

### 3. Data Attributes
- `data-src`, `data-url`, `data-video`
- `data-image`, `data-original`
- `data-lazy-src`, `data-bg`

### 4. CSS & JavaScript
- `background-image: url(...)`
- Inline JavaScript URLs
- JSON-LD structured data

### 5. Regex Patterns
- URL patterns di seluruh HTML
- Media URLs di script tags
- Embedded media URLs

---

## 🛠️ Troubleshooting

### ❌ Python tidak ditemukan

**Solusi:**
```powershell
# Install Python via winget
winget install Python.Python.3.11

# Atau download manual
# https://www.python.org/downloads/

# PENTING: Centang "Add Python to PATH" saat install!
```

### ❌ Error: ModuleNotFoundError

**Solusi:**
```powershell
# Install dependencies
python -m pip install requests beautifulsoup4 lxml

# Jika masih error, coba dengan --user
python -m pip install --user requests beautifulsoup4 lxml
```

### ❌ PowerShell execution policy error

**Solusi:**
```powershell
# Set execution policy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Atau jalankan dengan bypass
powershell -ExecutionPolicy Bypass -File .\install_and_run.ps1
```

### ❌ Download gagal / timeout

**Solusi:**
- Kurangi jumlah thread: `-w 3`
- Cek koneksi internet
- Website mungkin memblokir download
- Coba gunakan VPN

### ❌ Tidak ada media yang terdeteksi

**Solusi:**
- Website menggunakan JavaScript rendering (butuh browser)
- Media di-load via AJAX/API
- Website menggunakan DRM/proteksi
- Coba deep scan: `--deep`

### ❌ File corrupt / tidak bisa dibuka

**Solusi:**
- Download ulang file tersebut
- Cek apakah file memang valid di website
- Beberapa website menggunakan proteksi

---

## ❓ FAQ

### Q: Apakah tool ini legal?
**A:** Tool ini legal untuk digunakan. Namun, Anda bertanggung jawab untuk menghormati hak cipta dan ketentuan penggunaan website. Gunakan untuk tujuan pribadi dan edukasi.

### Q: Apakah bisa download dari website yang butuh login?
**A:** Saat ini tool belum mendukung autentikasi. Anda perlu login manual di browser, lalu copy URL halaman yang sudah login.

### Q: Apakah bisa download dari YouTube/Netflix?
**A:** Tidak. Tool ini hanya untuk website biasa, bukan platform streaming ber-DRM.

### Q: Berapa lama proses download?
**A:** Tergantung jumlah media, ukuran file, dan kecepatan internet. Bisa dari beberapa detik sampai beberapa menit.

### Q: Apakah bisa pause/resume download?
**A:** Saat ini belum support pause/resume. Anda bisa cancel dan download ulang.

### Q: File tersimpan di mana?
**A:** Default di `C:\Users\[YourName]\Downloads\MediaDownloader\`, tersusun per folder (image/, video/, audio/).

### Q: Apakah support macOS/Linux?
**A:** Tool ini dirancang untuk Windows, tapi Python script bisa dijalankan di macOS/Linux dengan sedikit modifikasi.

### Q: Apakah ada limit jumlah file?
**A:** Tidak ada limit, tapi untuk performa optimal, disarankan tidak lebih dari 1000 file sekaligus.

---

## 🤝 Kontribusi

Kontribusi sangat diterima! Jika Anda ingin berkontribusi:

1. Fork repository ini
2. Buat branch fitur baru (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buka Pull Request

### 🐛 Report Bug

Jika menemukan bug, silakan buka issue di GitHub dengan informasi:
- Versi Python
- Versi Windows
- URL yang digunakan
- Error message lengkap
- Steps to reproduce

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

```
MIT License

Copyright (c) 2024 Media Downloader Pro

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Acknowledgments

- [Python](https://www.python.org/) - Bahasa pemrograman
- [Requests](https://requests.readthedocs.io/) - HTTP library
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - HTML parser
- [LXML](https://lxml.de/) - XML/HTML parser

---

## 📞 Contact

Jika ada pertanyaan atau saran, silakan:
- Buka issue di GitHub
- Email: [your-email@example.com]

---

## ⚠️ Disclaimer

**PENTING:** 
- Gunakan tool ini dengan bijak dan bertanggung jawab
- Hormati hak cipta dan ketentuan penggunaan website
- Tool ini disediakan untuk tujuan edukasi dan penggunaan pribadi
- Developer tidak bertanggung jawab atas penyalahgunaan tool ini
- Beberapa website mungkin memblokir download otomatis

---

<div align="center">

**Made with ❤️ for Windows Users**

⭐ Star this repo if you find it useful!

</div>
