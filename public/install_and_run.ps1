# ==============================================
# Media Downloader Pro - PowerShell Installer
# Satu command untuk install dan jalankan
# ==============================================

# Warna output
$Host.UI.RawUI.ForegroundColor = "Cyan"

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  Media Downloader Pro - Installer" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Fungsi untuk mengecek command
function Test-CommandExists {
    param ($command)
    $oldPreference = $ErrorActionPreference
    $ErrorActionPreference = 'stop'
    try {
        if (Get-Command $command) { return $true }
    } catch {
        return $false
    } finally {
        $ErrorActionPreference = $oldPreference
    }
}

# Step 1: Cek Python
Write-Host "[1/4] Mengecek Python..." -ForegroundColor Yellow
if (Test-CommandExists "python") {
    $pythonVersion = python --version 2>&1
    Write-Host "  ✓ Python ditemukan: $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "  ✗ Python tidak ditemukan!" -ForegroundColor Red
    Write-Host "`n  Silakan install Python terlebih dahulu:" -ForegroundColor Yellow
    Write-Host "  1. Buka: https://www.python.org/downloads/" -ForegroundColor White
    Write-Host "  2. Download Python 3.8 atau lebih baru" -ForegroundColor White
    Write-Host "  3. Install dengan CENTANG 'Add Python to PATH'" -ForegroundColor White
    Write-Host "  4. Jalankan ulang script ini`n" -ForegroundColor White
    
    $install = Read-Host "  Buka halaman download Python sekarang? (Y/N)"
    if ($install -eq 'Y' -or $install -eq 'y') {
        Start-Process "https://www.python.org/downloads/"
    }
    exit 1
}

# Step 2: Install dependencies
Write-Host "`n[2/4] Menginstall dependencies..." -ForegroundColor Yellow
Write-Host "  Installing: requests, beautifulsoup4, lxml" -ForegroundColor White

try {
    python -m pip install --upgrade pip --quiet
    python -m pip install requests beautifulsoup4 lxml --quiet
    Write-Host "  ✓ Dependencies berhasil diinstall" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Gagal install dependencies" -ForegroundColor Red
    Write-Host "  Error: $_" -ForegroundColor Red
    exit 1
}

# Step 3: Download script
Write-Host "`n[3/4] Mendownload Media Downloader..." -ForegroundColor Yellow

$downloadDir = "$env:USERPROFILE\MediaDownloader"
if (-not (Test-Path $downloadDir)) {
    New-Item -ItemType Directory -Path $downloadDir | Out-Null
}

$scriptPath = "$downloadDir\media_downloader.py"

try {
    # Download dari current directory atau buat file baru
    $currentDir = Split-Path -Parent $MyInvocation.MyCommand.Path
    $sourceScript = Join-Path $currentDir "media_downloader.py"
    
    if (Test-Path $sourceScript) {
        Copy-Item $sourceScript $scriptPath -Force
        Write-Host "  ✓ Script berhasil disalin ke: $scriptPath" -ForegroundColor Green
    } else {
        Write-Host "  ! Script source tidak ditemukan, membuat versi minimal..." -ForegroundColor Yellow
        
        # Buat script minimal inline
        $minimalScript = @'
import os
import sys
import re
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from urllib.parse import urljoin, urlparse, unquote
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("ERROR: Dependencies belum terinstall!")
    print("Jalankan: pip install requests beautifulsoup4 lxml")
    input("Tekan Enter untuk keluar...")
    sys.exit(1)

class MediaDownloader:
    MEDIA_EXTENSIONS = {
        'image': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp', '.ico'],
        'video': ['.mp4', '.webm', '.avi', '.mkv', '.mov', '.flv', '.wmv', '.m4v'],
        'audio': ['.mp3', '.wav', '.ogg', '.flac', '.aac', '.wma', '.m4a'],
        'document': ['.pdf', '.doc', '.docx', '.zip', '.rar', '.7z']
    }
    
    def __init__(self, url, output_dir, log_callback=None, progress_callback=None):
        self.url = url
        self.output_dir = output_dir
        self.log_callback = log_callback
        self.progress_callback = progress_callback
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        })
        self.media_found = []
        self.downloaded = 0
        self.total_files = 0
        self.is_cancelled = False
        
    def log(self, message):
        if self.log_callback:
            self.log_callback(message)
        
    def update_progress(self, current, total):
        if self.progress_callback:
            self.progress_callback(current, total)
    
    def get_page_content(self, url):
        try:
            self.log(f"[INFO] Mengambil: {url}")
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            return response.text
        except Exception as e:
            self.log(f"[ERROR] Gagal: {e}")
            return None
    
    def extract_media_urls(self, html_content):
        soup = BeautifulSoup(html_content, 'lxml')
        media_urls = set()
        
        for img in soup.find_all('img'):
            for attr in ['src', 'data-src', 'data-lazy-src']:
                src = img.get(attr)
                if src:
                    media_urls.add(self._normalize_url(src))
        
        for video in soup.find_all(['video', 'source']):
            src = video.get('src') or video.get('data-src')
            if src:
                media_urls.add(self._normalize_url(src))
        
        for audio in soup.find_all('audio'):
            src = audio.get('src')
            if src:
                media_urls.add(self._normalize_url(src))
        
        for link in soup.find_all('a', href=True):
            href = link['href']
            if self._is_media_file(href):
                media_urls.add(self._normalize_url(href))
        
        url_pattern = r'(?:https?://[^\s"\'<>]+?\.(?:jpg|jpeg|png|gif|webp|mp4|webm|mp3|ogg|pdf|zip|mkv)[^\s"\'<>]*)'
        found_urls = re.findall(url_pattern, html_content, re.IGNORECASE)
        for url in found_urls:
            media_urls.add(url.rstrip(')\'";'))
        
        for url in media_urls:
            if url:
                category = self._categorize_media(url)
                if category:
                    self.media_found.append({
                        'url': url,
                        'category': category,
                        'filename': self._get_filename(url)
                    })
        
        return self.media_found
    
    def _normalize_url(self, url):
        if not url:
            return url
        url = url.strip()
        if url.startswith('//'):
            url = 'https:' + url
        elif url.startswith('/'):
            url = urljoin(self.url, url)
        elif not url.startswith('http'):
            url = urljoin(self.url, url)
        return unquote(url)
    
    def _is_media_file(self, url):
        url_lower = url.lower().split('?')[0]
        all_extensions = []
        for exts in self.MEDIA_EXTENSIONS.values():
            all_extensions.extend(exts)
        return any(url_lower.endswith(ext) for ext in all_extensions)
    
    def _categorize_media(self, url):
        url_lower = url.lower().split('?')[0]
        for category, extensions in self.MEDIA_EXTENSIONS.items():
            if any(url_lower.endswith(ext) for ext in extensions):
                return category
        return None
    
    def _get_filename(self, url):
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path)
        if not filename:
            filename = f"media_{hash(url) % 100000}"
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        return filename
    
    def download_file(self, media_info, index):
        if self.is_cancelled:
            return False
            
        url = media_info['url']
        category = media_info['category']
        filename = media_info['filename']
        
        category_dir = os.path.join(self.output_dir, category)
        os.makedirs(category_dir, exist_ok=True)
        
        filepath = os.path.join(category_dir, filename)
        
        if os.path.exists(filepath):
            self.log(f"[SKIP] Sudah ada: {filename}")
            self.downloaded += 1
            self.update_progress(self.downloaded, self.total_files)
            return True
        
        try:
            response = self.session.get(url, timeout=60, stream=True)
            response.raise_for_status()
            
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if self.is_cancelled:
                        return False
                    if chunk:
                        f.write(chunk)
            
            self.log(f"[OK] Downloaded: {filename}")
            self.downloaded += 1
            self.update_progress(self.downloaded, self.total_files)
            return True
            
        except Exception as e:
            self.log(f"[ERROR] Gagal {filename}: {e}")
            if os.path.exists(filepath):
                os.remove(filepath)
            return False
    
    def download_all(self, categories=None, max_workers=5):
        if not self.media_found:
            self.log("[INFO] Tidak ada media!")
            return
        
        if categories:
            filtered = [m for m in self.media_found if m['category'] in categories]
        else:
            filtered = self.media_found
        
        seen_urls = set()
        unique_media = []
        for m in filtered:
            if m['url'] not in seen_urls:
                seen_urls.add(m['url'])
                unique_media.append(m)
        
        self.total_files = len(unique_media)
        self.log(f"\n[INFO] Total: {self.total_files} files")
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {}
            for i, media in enumerate(unique_media):
                if self.is_cancelled:
                    break
                future = executor.submit(self.download_file, media, i)
                futures[future] = media
            
            for future in as_completed(futures):
                if self.is_cancelled:
                    break
                try:
                    future.result()
                except Exception as e:
                    self.log(f"[ERROR] {e}")
        
        self.log(f"\n[SELESAI] {self.downloaded}/{self.total_files} files")
    
    def cancel(self):
        self.is_cancelled = True


class MediaDownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Media Downloader Pro")
        self.root.geometry("850x650")
        self.root.configure(bg='#1e1e2e')
        
        self.downloader = None
        self.download_thread = None
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg='#1e1e2e', pady=10)
        header.pack(fill=tk.X, padx=20)
        
        tk.Label(header, text="🎬 Media Downloader Pro", font=('Segoe UI', 18, 'bold'),
                bg='#1e1e2e', fg='#89b4fa').pack()
        tk.Label(header, text="Download semua media dari website", font=('Segoe UI', 10),
                bg='#1e1e2e', fg='#cdd6f4').pack()
        
        # URL Input
        url_frame = tk.Frame(self.root, bg='#1e1e2e')
        url_frame.pack(fill=tk.X, padx=20, pady=5)
        
        tk.Label(url_frame, text="URL Website:", font=('Segoe UI', 10, 'bold'),
                bg='#1e1e2e', fg='#cdd6f4').pack(anchor=tk.W)
        
        self.url_entry = tk.Entry(url_frame, font=('Segoe UI', 11), bg='#313244',
                                 fg='#cdd6f4', insertbackground='#cdd6f4', relief=tk.FLAT)
        self.url_entry.pack(fill=tk.X, ipady=8, pady=(5, 0))
        self.url_entry.insert(0, "https://")
        
        # Options
        opt_frame = tk.LabelFrame(self.root, text=" Opsi ", font=('Segoe UI', 10, 'bold'),
                                 bg='#1e1e2e', fg='#89b4fa', relief=tk.GROOVE)
        opt_frame.pack(fill=tk.X, padx=20, pady=10)
        
        check_frame = tk.Frame(opt_frame, bg='#1e1e2e')
        check_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.var_image = tk.BooleanVar(value=True)
        self.var_video = tk.BooleanVar(value=True)
        self.var_audio = tk.BooleanVar(value=True)
        self.var_document = tk.BooleanVar(value=False)
        
        for i, (text, var) in enumerate([
            ("🖼️ Gambar", self.var_image),
            ("🎥 Video", self.var_video),
            ("🎵 Audio", self.var_audio),
            ("📄 Dokumen", self.var_document)
        ]):
            tk.Checkbutton(check_frame, text=text, variable=var, font=('Segoe UI', 10),
                          bg='#1e1e2e', fg='#cdd6f4', selectcolor='#313244').grid(row=0, column=i, padx=10)
        
        # Directory
        dir_frame = tk.Frame(opt_frame, bg='#1e1e2e')
        dir_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        tk.Label(dir_frame, text="Folder:", font=('Segoe UI', 10),
                bg='#1e1e2e', fg='#cdd6f4').pack(side=tk.LEFT)
        
        self.dir_entry = tk.Entry(dir_frame, font=('Segoe UI', 10), bg='#313244',
                                 fg='#cdd6f4', relief=tk.FLAT)
        self.dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.dir_entry.insert(0, os.path.join(os.path.expanduser("~"), "Downloads", "MediaDownloader"))
        
        tk.Button(dir_frame, text="📁", command=self.browse_directory,
                 font=('Segoe UI', 9), bg='#45475a', fg='#cdd6f4', relief=tk.FLAT).pack(side=tk.RIGHT)
        
        # Buttons
        btn_frame = tk.Frame(self.root, bg='#1e1e2e')
        btn_frame.pack(fill=tk.X, padx=20, pady=5)
        
        self.scan_btn = tk.Button(btn_frame, text="🔍 Scan", command=self.scan_media,
                                 font=('Segoe UI', 11, 'bold'), bg='#89b4fa', fg='#1e1e2e',
                                 relief=tk.FLAT, padx=20, pady=8, cursor='hand2')
        self.scan_btn.pack(side=tk.LEFT, padx=5)
        
        self.download_btn = tk.Button(btn_frame, text="⬇️ Download", command=self.start_download,
                                     font=('Segoe UI', 11, 'bold'), bg='#a6e3a1', fg='#1e1e2e',
                                     relief=tk.FLAT, padx=20, pady=8, cursor='hand2', state=tk.DISABLED)
        self.download_btn.pack(side=tk.LEFT, padx=5)
        
        self.cancel_btn = tk.Button(btn_frame, text="❌ Batal", command=self.cancel_download,
                                   font=('Segoe UI', 11, 'bold'), bg='#f38ba8', fg='#1e1e2e',
                                   relief=tk.FLAT, padx=20, pady=8, cursor='hand2', state=tk.DISABLED)
        self.cancel_btn.pack(side=tk.RIGHT, padx=5)
        
        # Progress
        prog_frame = tk.Frame(self.root, bg='#1e1e2e')
        prog_frame.pack(fill=tk.X, padx=20, pady=5)
        
        self.progress_var = tk.DoubleVar(value=0)
        self.progress_bar = ttk.Progressbar(prog_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(fill=tk.X, ipady=3)
        
        self.status_label = tk.Label(prog_frame, text="Siap", font=('Segoe UI', 9),
                                    bg='#1e1e2e', fg='#f9e2af')
        self.status_label.pack(anchor=tk.W, pady=2)
        
        # Log
        log_frame = tk.LabelFrame(self.root, text=" Log ", font=('Segoe UI', 10, 'bold'),
                                 bg='#1e1e2e', fg='#89b4fa', relief=tk.GROOVE)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(5, 10))
        
        self.log_text = scrolledtext.ScrolledText(log_frame, font=('Consolas', 9),
                                                 bg='#313244', fg='#cdd6f4', relief=tk.FLAT)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
    
    def browse_directory(self):
        directory = filedialog.askdirectory()
        if directory:
            self.dir_entry.delete(0, tk.END)
            self.dir_entry.insert(0, directory)
    
    def log(self, message):
        def _update():
            self.log_text.insert(tk.END, message + "\n")
            self.log_text.see(tk.END)
        self.root.after(0, _update)
    
    def update_progress(self, current, total):
        if total > 0:
            percentage = (current / total) * 100
            self.root.after(0, lambda: self.progress_var.set(percentage))
            self.root.after(0, lambda: self.status_label.config(
                text=f"Progress: {current}/{total} ({percentage:.1f}%)"
            ))
    
    def scan_media(self):
        url = self.url_entry.get().strip()
        if not url or url == "https://":
            messagebox.showwarning("Peringatan", "Masukkan URL!")
            return
        
        self.log_text.delete(1.0, tk.END)
        self.log(f"[INFO] Scanning: {url}")
        self.status_label.config(text="Scanning...", fg='#f9e2af')
        self.scan_btn.config(state=tk.DISABLED)
        
        def _scan():
            try:
                output_dir = self.dir_entry.get()
                self.downloader = MediaDownloader(url, output_dir, self.log, self.update_progress)
                
                html = self.downloader.get_page_content(url)
                if html:
                    media_list = self.downloader.extract_media_urls(html)
                    
                    categories = {}
                    for m in media_list:
                        cat = m['category']
                        categories[cat] = categories.get(cat, 0) + 1
                    
                    self.log(f"\n{'='*50}")
                    self.log(f"[HASIL] {len(media_list)} media:")
                    for cat, count in categories.items():
                        self.log(f"  - {cat}: {count}")
                    self.log(f"{'='*50}\n")
                    
                    self.root.after(0, lambda: self.status_label.config(
                        text=f"Selesai - {len(media_list)} media", fg='#a6e3a1'
                    ))
                    self.root.after(0, lambda: self.download_btn.config(state=tk.NORMAL))
            except Exception as e:
                self.log(f"[ERROR] {e}")
            finally:
                self.root.after(0, lambda: self.scan_btn.config(state=tk.NORMAL))
        
        threading.Thread(target=_scan, daemon=True).start()
    
    def start_download(self):
        if not self.downloader or not self.downloader.media_found:
            messagebox.showwarning("Peringatan", "Scan terlebih dahulu!")
            return
        
        categories = []
        if self.var_image.get(): categories.append('image')
        if self.var_video.get(): categories.append('video')
        if self.var_audio.get(): categories.append('audio')
        if self.var_document.get(): categories.append('document')
        
        self.download_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.NORMAL)
        
        def _download():
            try:
                self.downloader.download_all(categories=categories, max_workers=5)
                self.root.after(0, lambda: self.status_label.config(
                    text="Download selesai!", fg='#a6e3a1'
                ))
                self.root.after(0, lambda: messagebox.showinfo("Selesai", "Download selesai!"))
            except Exception as e:
                self.log(f"[ERROR] {e}")
            finally:
                self.root.after(0, lambda: self.download_btn.config(state=tk.NORMAL))
                self.root.after(0, lambda: self.cancel_btn.config(state=tk.DISABLED))
        
        threading.Thread(target=_download, daemon=True).start()
    
    def cancel_download(self):
        if self.downloader:
            self.downloader.cancel()
            self.log("[INFO] Dibatalkan")
            self.cancel_btn.config(state=tk.DISABLED)
            self.download_btn.config(state=tk.NORMAL)


if __name__ == "__main__":
    root = tk.Tk()
    app = MediaDownloaderApp(root)
    root.mainloop()
'@
        
        Set-Content -Path $scriptPath -Value $minimalScript -Encoding UTF8
        Write-Host "  ✓ Script minimal berhasil dibuat" -ForegroundColor Green
    }
} catch {
    Write-Host "  ✗ Gagal menyalin script" -ForegroundColor Red
    Write-Host "  Error: $_" -ForegroundColor Red
    exit 1
}

# Step 4: Jalankan
Write-Host "`n[4/4] Menjalankan Media Downloader..." -ForegroundColor Yellow
Write-Host "  Script location: $scriptPath" -ForegroundColor White
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  Setup selesai! Memulai aplikasi..." -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Start-Sleep -Seconds 2

# Jalankan script
python $scriptPath

Write-Host "`nTekan Enter untuk keluar..." -ForegroundColor Gray
Read-Host
