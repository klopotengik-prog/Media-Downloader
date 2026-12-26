# 🎯 SATU COMMAND POWERSHELL - QUICK START

## ⚡ CARA TERCEPAT (Copy-Paste ke PowerShell)

### Opsi 1: Jika sudah download semua file ke folder yang sama

```powershell
powershell -ExecutionPolicy Bypass -Command "& {python -m pip install requests beautifulsoup4 lxml --quiet; python media_downloader.py}"
```

### Opsi 2: Download dan jalankan otomatis (ganti URL dengan link file Anda)

```powershell
powershell -ExecutionPolicy Bypass -Command "& {$url='https://YOUR_URL/media_downloader.py'; $path=\"$env:TEMP\media_downloader.py\"; Invoke-WebRequest -Uri $url -OutFile $path; python -m pip install requests beautifulsoup4 lxml --quiet; python $path}"
```

### Opsi 3: Install semua + jalankan (paling lengkap)

```powershell
powershell -ExecutionPolicy Bypass -Command "& {Write-Host 'Installing dependencies...' -ForegroundColor Cyan; python -m pip install requests beautifulsoup4 lxml --quiet; Write-Host 'Starting Media Downloader...' -ForegroundColor Green; python media_downloader.py}"
```

---

## 📝 PENJELASAN COMMAND

### Command Dasar (Opsi 1):
```powershell
powershell -ExecutionPolicy Bypass -Command "& {python -m pip install requests beautifulsoup4 lxml --quiet; python media_downloader.py}"
```

**Penjelasan:**
- `powershell -ExecutionPolicy Bypass` → Jalankan PowerShell tanpa batasan policy
- `python -m pip install requests beautifulsoup4 lxml --quiet` → Install dependencies
- `python media_downloader.py` → Jalankan aplikasi

---

## 🚀 CARA PAKAI LENGKAP

### Step 1: Download semua file
Download file-file ini ke satu folder:
- `media_downloader.py`
- `install_and_run.ps1`
- `RUN_ME.bat`

### Step 2: Buka PowerShell di folder tersebut
```powershell
# Navigate ke folder
cd "C:\path\to\your\folder"
```

### Step 3: Jalankan salah satu command di atas

**Atau cara paling mudah:**
```powershell
.\install_and_run.ps1
```

---

## 💡 COMMAND ALTERNATIF

### Untuk CLI Version:
```powershell
python media_downloader_cli.py https://dramakita.io/drama/barista-di-dunia-kiamat/
```

### Dengan opsi custom:
```powershell
python media_downloader_cli.py https://example.com -o ./downloads -t image,video -w 10 --deep
```

---

## 🔧 TROUBLESHOOTING

### Jika Python belum terinstall:
```powershell
# Install via winget
winget install Python.Python.3.11

# Restart PowerShell setelah install
```

### Jika error execution policy:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Jika pip error:
```powershell
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

---

## 📋 CHECKLIST SEBELUM JALAN

✅ Python 3.8+ terinstall  
✅ Python ada di PATH  
✅ File `media_downloader.py` sudah didownload  
✅ Koneksi internet aktif  

---

## 🎬 SETELAH JALAN

1. Masukkan URL website target
2. Klik **Scan Media**
3. Pilih tipe media (gambar/video/audio)
4. Klik **Download Semua**
5. Tunggu selesai!

File akan tersimpan di: `C:\Users\[YourName]\Downloads\MediaDownloader\`

---

**Happy Downloading! 🎉**
