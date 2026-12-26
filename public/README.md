# 🎬 Media Downloader Pro - Windows Tool

Tool Windows untuk download semua media (gambar, video, audio) dari website manapun.

## 📦 File yang Tersedia

| File | Deskripsi |
|------|-----------|
| `media_downloader.py` | Versi GUI (dengan tampilan window) |
| `media_downloader_cli.py` | Versi CLI (command line) |
| `RUN_ME.bat` | Launcher otomatis untuk Windows |

## 🚀 Cara Cepat (Paling Mudah)

1. Download semua file ke satu folder
2. Double-click **`RUN_ME.bat`**
3. Selesai! Tool akan otomatis install dependencies dan membuka GUI

## 📋 Cara Manual

### Prasyarat
- Python 3.8+ ([Download di sini](https://www.python.org/downloads/))
- Centang "Add Python to PATH" saat install

### Install Dependencies
```bash
pip install requests beautifulsoup4 lxml
```

### Jalankan GUI Version
```bash
python media_downloader.py
```

### Jalankan CLI Version
```bash
# Basic usage
python media_downloader_cli.py https://dramakita.io/drama/barista-di-dunia-kiamat/

# Dengan opsi
python media_downloader_cli.py https://example.com -o ./downloads -t image,video -w 10

# Deep scan (scan semua halaman)
python media_downloader_cli.py https://example.com --deep --verbose
```

## 🎯 Fitur

### GUI Version
- ✅ Interface modern dengan dark mode
- ✅ Scan dan preview media sebelum download
- ✅ Filter berdasarkan tipe (gambar/video/audio/dokumen)
- ✅ Progress bar real-time
- ✅ Log aktivitas
- ✅ Multi-threading
- ✅ Tombol batal

### CLI Version
- ✅ Command line interface
- ✅ Deep scan (scan semua link internal)
- ✅ Progress bar di terminal
- ✅ Statistik download lengkap
- ✅ Customizable workers/threads
- ✅ Filter tipe media

## 📝 CLI Options

```
positional arguments:
  url                   URL website yang akan di-scan

optional arguments:
  -o, --output          Folder output (default: ./downloads)
  -t, --type            Tipe media: image,video,audio,document,stream,all
  -w, --workers         Jumlah thread (default: 5)
  -d, --deep            Deep scan - scan semua link internal
  -v, --verbose         Tampilkan detail lengkap
  --no-color            Disable warna terminal
```

## 🖼️ Tipe Media yang Didukung

| Kategori | Format |
|----------|--------|
| 🖼️ Gambar | JPG, JPEG, PNG, GIF, WebP, SVG, BMP, ICO, TIFF, AVIF |
| 🎥 Video | MP4, WebM, AVI, MKV, MOV, FLV, WMV, M4V, TS |
| 🎵 Audio | MP3, WAV, OGG, FLAC, AAC, WMA, M4A |
| 📄 Dokumen | PDF, DOC, DOCX, ZIP, RAR, 7Z, EPUB |
| 📡 Stream | M3U8, MPD |

## 🔍 Metode Deteksi Media

Tool ini mendeteksi media dari:
- Tag `<img>` (src, data-src, data-lazy-src, srcset)
- Tag `<video>` dan `<source>`
- Tag `<audio>`
- Link `<a>` yang mengarah ke file media
- Tag `<iframe>` (embed video)
- Meta tags (og:image, og:video)
- CSS background-image
- Data attributes (data-src, data-url, dll)
- JavaScript/inline URLs (regex)
- JSON-LD structured data

## ⚠️ Disclaimer

Gunakan tool ini dengan bijak. Hormati hak cipta dan ketentuan penggunaan website. Tool ini disediakan untuk tujuan edukasi dan penggunaan pribadi.

## 📄 License

Free to use for personal and educational purposes.
