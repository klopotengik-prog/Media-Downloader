# 🚀 Media Downloader Pro - Quick Install

## ⚡ SATU COMMAND UNTUK INSTALL & JALANKAN

### Cara Paling Cepat (Copy-Paste ke PowerShell):

```powershell
irm https://raw.githubusercontent.com/yourusername/media-downloader/main/install_and_run.ps1 | iex
```

**ATAU** jika sudah download file `install_and_run.ps1`:

```powershell
powershell -ExecutionPolicy Bypass -File .\install_and_run.ps1
```

---

## 📋 Cara Alternatif (Manual)

### 1. Download semua file dulu, lalu jalankan:

```powershell
# Download script
Invoke-WebRequest -Uri "URL_TO_MEDIA_DOWNLOADER.py" -OutFile "$env:TEMP\media_downloader.py"

# Install dependencies
python -m pip install requests beautifulsoup4 lxml

# Jalankan
python "$env:TEMP\media_downloader.py"
```

### 2. Atau gunakan BAT file (double-click):

```
RUN_ME.bat
```

---

## 🎯 Fitur yang Didukung

✅ Download Gambar (JPG, PNG, GIF, WebP, SVG, dll)  
✅ Download Video (MP4, WebM, MKV, dll)  
✅ Download Audio (MP3, WAV, OGG, dll)  
✅ Download Dokumen (PDF, ZIP, DOC, dll)  
✅ Multi-threading (cepat!)  
✅ GUI Modern dengan Dark Mode  
✅ Deep Scan (scan semua link di halaman)  
✅ Filter berdasarkan tipe media  

---

## 📝 Contoh Penggunaan

Setelah aplikasi terbuka:

1. Masukkan URL: `https://dramakita.io/drama/barista-di-dunia-kiamat/`
2. Klik **🔍 Scan Media**
3. Pilih tipe media yang ingin didownload
4. Klik **⬇️ Download Semua**
5. Tunggu proses selesai!

---

## 🔧 Troubleshooting

### Python tidak ditemukan?
```powershell
# Install Python via winget
winget install Python.Python.3.11

# Atau download manual dari:
# https://www.python.org/downloads/
```

### Error saat install dependencies?
```powershell
# Coba jalankan sebagai Administrator
# Atau gunakan:
python -m pip install --user requests beautifulsoup4 lxml
```

### Script tidak bisa dijalankan?
```powershell
# Set execution policy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Lalu jalankan lagi
.\install_and_run.ps1
```

---

## 📁 File yang Tersedia

| File | Deskripsi |
|------|-----------|
| `media_downloader.py` | Versi GUI lengkap |
| `media_downloader_cli.py` | Versi Command Line |
| `install_and_run.ps1` | PowerShell installer otomatis |
| `RUN_ME.bat` | BAT launcher untuk Windows |
| `README.md` | Dokumentasi lengkap |

---

## ⚠️ Catatan Penting

- Gunakan tool ini dengan bijak
- Hormati hak cipta dan ketentuan website
- Untuk penggunaan pribadi dan edukasi saja

---

## 💡 Tips

- Gunakan **Deep Scan** untuk website dengan banyak halaman
- Atur **jumlah thread** sesuai kecepatan internet (5-10 untuk koneksi cepat)
- File akan disimpan di folder terpisah berdasarkan tipe (image/, video/, audio/)
- Gunakan filter tipe media untuk menghemat bandwidth

---

**Made with ❤️ for Windows Users**
