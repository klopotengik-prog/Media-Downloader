@echo off
title Media Downloader Pro - Auto Install & Run
color 0B
setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║     Media Downloader Pro - Auto Setup                 ║
echo ║     Satu file untuk install dan jalankan              ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Check Python
echo [1/3] Checking Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python tidak ditemukan!
    echo.
    echo Install Python dari: https://www.python.org/downloads/
    echo Atau jalankan: winget install Python.Python.3.11
    echo.
    pause
    exit /b 1
)
echo [OK] Python found
python --version
echo.

REM Install dependencies
echo [2/3] Installing dependencies...
python -m pip install requests beautifulsoup4 lxml --quiet 2>nul
if %errorlevel% neq 0 (
    echo [WARN] Retrying with --user flag...
    python -m pip install --user requests beautifulsoup4 lxml --quiet 2>nul
)
echo [OK] Dependencies installed
echo.

REM Create Python script
echo [3/3] Creating Media Downloader...
set SCRIPT_PATH=%TEMP%\media_downloader_auto.py

(
echo import os, sys, re, threading
echo import tkinter as tk
echo from tkinter import ttk, filedialog, messagebox, scrolledtext
echo from urllib.parse import urljoin, urlparse, unquote
echo from concurrent.futures import ThreadPoolExecutor, as_completed
echo try:
echo     import requests
echo     from bs4 import BeautifulSoup
echo except ImportError:
echo     print^("ERROR: pip install requests beautifulsoup4 lxml"^)
echo     input^(^)
echo     sys.exit^(1^)
echo.
echo class MediaDownloader:
echo     EXT = {'image': ['.jpg','.jpeg','.png','.gif','.webp','.svg','.bmp'],
echo            'video': ['.mp4','.webm','.avi','.mkv','.mov','.flv'],
echo            'audio': ['.mp3','.wav','.ogg','.flac','.aac'],
echo            'document': ['.pdf','.doc','.zip','.rar']}
echo     def __init__(self, url, out, log_cb=None, prog_cb=None^):
echo         self.url, self.output_dir = url, out
echo         self.log_cb, self.prog_cb = log_cb, prog_cb
echo         self.s = requests.Session^(^)
echo         self.s.headers.update^({'User-Agent': 'Mozilla/5.0'})
echo         self.media, self.dl, self.total, self.cancel = [], 0, 0, False
echo     def log(self, m^):
echo         if self.log_cb: self.log_cb^(m^)
echo     def prog(self, c, t^):
echo         if self.prog_cb: self.prog_cb^(c, t^)
echo     def fetch(self, url^):
echo         try:
echo             self.log^(f"[INFO] Fetching: {url}"^)
echo             r = self.s.get^(url, timeout=30^)
echo             r.raise_for_status^(^)
echo             return r.text
echo         except Exception as e:
echo             self.log^(f"[ERROR] {e}"^)
echo             return None
echo     def norm(self, url^):
echo         if not url: return url
echo         url = url.strip^(^)
echo         if url.startswith^('//'^): url = 'https:' + url
echo         elif url.startswith^('/'^): url = urljoin^(self.url, url^)
echo         elif not url.startswith^('http'^): url = urljoin^(self.url, url^)
echo         return unquote^(url^)
echo     def is_media(self, url^):
echo         u = url.lower^(^).split^('?'^)[0]
echo         return any^(u.endswith^(e^) for exts in self.EXT.values^(^) for e in exts^)
echo     def cat(self, url^):
echo         u = url.lower^(^).split^('?'^)[0]
echo         for c, exts in self.EXT.items^(^):
echo             if any^(u.endswith^(e^) for e in exts^): return c
echo         return None
echo     def fname(self, url^):
echo         f = os.path.basename^(urlparse^(url^).path^)
echo         if not f: f = f"media_{hash^(url^) %% 100000}"
echo         return re.sub^(r'[<>:"/\\|?*]', '_', f^)
echo     def extract(self, html^):
echo         soup = BeautifulSoup^(html, 'lxml'^)
echo         urls = set^(^)
echo         for img in soup.find_all^('img'^):
echo             for a in ['src','data-src','data-lazy-src']:
echo                 v = img.get^(a^)
echo                 if v: urls.add^(self.norm^(v^)^)
echo         for vid in soup.find_all^(['video','source']^):
echo             v = vid.get^('src'^) or vid.get^('data-src'^)
echo             if v: urls.add^(self.norm^(v^)^)
echo         for aud in soup.find_all^('audio'^):
echo             v = aud.get^('src'^)
echo             if v: urls.add^(self.norm^(v^)^)
echo         for a in soup.find_all^('a', href=True^):
echo             if self.is_media^(a['href']^): urls.add^(self.norm^(a['href']^)^)
echo         for m in re.findall^(r'(?:https?://[^\s"''<>]+?\.(?:jpg|jpeg|png|gif|webp|mp4|webm|mp3|ogg|pdf|zip|mkv)[^\s"''<>]*)', html, re.I^):
echo             urls.add^(m.rstrip^(")';"^)^)
echo         for u in urls:
echo             if u:
echo                 c = self.cat^(u^)
echo                 if c: self.media.append^({'url':u,'cat':c,'fname':self.fname^(u^)^})
echo         return self.media
echo     def dl_file(self, m^):
echo         if self.cancel: return False
echo         d = os.path.join^(self.output_dir, m['cat']^)
echo         os.makedirs^(d, exist_ok=True^)
echo         p = os.path.join^(d, m['fname']^)
echo         if os.path.exists^(p^):
echo             self.log^(f"[SKIP] {m['fname']}"^)
echo             self.dl += 1
echo             self.prog^(self.dl, self.total^)
echo             return True
echo         try:
echo             r = self.s.get^(m['url'], timeout=60, stream=True^)
echo             r.raise_for_status^(^)
echo             with open^(p, 'wb'^) as f:
echo                 for chunk in r.iter_content^(8192^):
echo                     if self.cancel: return False
echo                     if chunk: f.write^(chunk^)
echo             self.log^(f"[OK] {m['fname']}"^)
echo             self.dl += 1
echo             self.prog^(self.dl, self.total^)
echo             return True
echo         except Exception as e:
echo             self.log^(f"[ERR] {m['fname']}: {e}"^)
echo             if os.path.exists^(p^): os.remove^(p^)
echo             return False
echo     def dl_all(self, cats=None, workers=5^):
echo         if not self.media:
echo             self.log^("[INFO] No media found"^)
echo             return
echo         f = [m for m in self.media if not cats or m['cat'] in cats]
echo         seen = set^(^)
echo         uniq = []
echo         for m in f:
echo             if m['url'] not in seen:
echo                 seen.add^(m['url']^)
echo                 uniq.append^(m^)
echo         self.total = len^(uniq^)
echo         self.log^(f"\n[INFO] Total: {self.total} files"^)
echo         with ThreadPoolExecutor^(max_workers=workers^) as ex:
echo             futs = {ex.submit^(self.dl_file, m^): m for m in uniq}
echo             for fut in as_completed^(futs^):
echo                 if self.cancel: break
echo                 try: fut.result^(^)
echo                 except: pass
echo         self.log^(f"\n[DONE] {self.dl}/{self.total}"^)
echo.
echo class App:
echo     def __init__(self, root^):
echo         self.root = root
echo         self.root.title^("Media Downloader Pro"^)
echo         self.root.geometry^("850x650"^)
echo         self.root.configure^(bg='#1e1e2e'^)
echo         self.dl = None
echo         self.ui^(^)
echo     def ui^(self^):
echo         tk.Label^(self.root, text="🎬 Media Downloader Pro", font^=('Segoe UI',18,'bold'^), bg='#1e1e2e', fg='#89b4fa'^).pack^(pady=10^)
echo         tk.Label^(self.root, text="Download semua media dari website", font^=('Segoe UI',10^), bg='#1e1e2e', fg='#cdd6f4'^).pack^(^)
echo         f1 = tk.Frame^(self.root, bg='#1e1e2e'^)
echo         f1.pack^(fill=tk.X, padx=20, pady=5^)
echo         tk.Label^(f1, text="URL:", font^=('Segoe UI',10,'bold'^), bg='#1e1e2e', fg='#cdd6f4'^).pack^(anchor=tk.W^)
echo         self.url_e = tk.Entry^(f1, font^=('Segoe UI',11^), bg='#313244', fg='#cdd6f4', relief=tk.FLAT^)
echo         self.url_e.pack^(fill=tk.X, ipady=8, pady=5^)
echo         self.url_e.insert^(0, "https://"^)
echo         f2 = tk.Frame^(self.root, bg='#1e1e2e'^)
echo         f2.pack^(fill=tk.X, padx=20, pady=5^)
echo         self.vi, self.vv, self.va = tk.BooleanVar^(value=True^), tk.BooleanVar^(value=True^), tk.BooleanVar^(value=True^)
echo         tk.Checkbutton^(f2, text="🖼️ Gambar", variable=self.vi, bg='#1e1e2e', fg='#cdd6f4', selectcolor='#313244'^).pack^(side=tk.LEFT, padx=5^)
echo         tk.Checkbutton^(f2, text="🎥 Video", variable=self.vv, bg='#1e1e2e', fg='#cdd6f4', selectcolor='#313244'^).pack^(side=tk.LEFT, padx=5^)
echo         tk.Checkbutton^(f2, text="🎵 Audio", variable=self.va, bg='#1e1e2e', fg='#cdd6f4', selectcolor='#313244'^).pack^(side=tk.LEFT, padx=5^)
echo         f3 = tk.Frame^(self.root, bg='#1e1e2e'^)
echo         f3.pack^(fill=tk.X, padx=20, pady=5^)
echo         tk.Label^(f3, text="Folder:", bg='#1e1e2e', fg='#cdd6f4'^).pack^(side=tk.LEFT^)
echo         self.dir_e = tk.Entry^(f3, font^=('Segoe UI',10^), bg='#313244', fg='#cdd6f4', relief=tk.FLAT^)
echo         self.dir_e.pack^(side=tk.LEFT, fill=tk.X, expand=True, padx=5^)
echo         self.dir_e.insert^(0, os.path.join^(os.path.expanduser^("~"^), "Downloads", "MediaDownloader"^)^)
echo         tk.Button^(f3, text="📁", command=self.browse, bg='#45475a', fg='#cdd6f4', relief=tk.FLAT^).pack^(side=tk.RIGHT^)
echo         f4 = tk.Frame^(self.root, bg='#1e1e2e'^)
echo         f4.pack^(fill=tk.X, padx=20, pady=5^)
echo         self.scan_b = tk.Button^(f4, text="🔍 Scan", command=self.scan, font^=('Segoe UI',11,'bold'^), bg='#89b4fa', fg='#1e1e2e', relief=tk.FLAT, padx=20, pady=8^)
echo         self.scan_b.pack^(side=tk.LEFT, padx=5^)
echo         self.dl_b = tk.Button^(f4, text="⬇️ Download", command=self.start, font^=('Segoe UI',11,'bold'^), bg='#a6e3a1', fg='#1e1e2e', relief=tk.FLAT, padx=20, pady=8, state=tk.DISABLED^)
echo         self.dl_b.pack^(side=tk.LEFT, padx=5^)
echo         self.cancel_b = tk.Button^(f4, text="❌ Batal", command=self.cancel, font^=('Segoe UI',11,'bold'^), bg='#f38ba8', fg='#1e1e2e', relief=tk.FLAT, padx=20, pady=8, state=tk.DISABLED^)
echo         self.cancel_b.pack^(side=tk.RIGHT, padx=5^)
echo         self.prog_v = tk.DoubleVar^(^)
echo         ttk.Progressbar^(self.root, variable=self.prog_v, maximum=100^).pack^(fill=tk.X, padx=20, ipady=3^)
echo         self.status = tk.Label^(self.root, text="Siap", font^=('Segoe UI',9^), bg='#1e1e2e', fg='#f9e2af'^)
echo         self.status.pack^(anchor=tk.W, padx=20, pady=2^)
echo         f5 = tk.LabelFrame^(self.root, text=" Log ", font^=('Segoe UI',10,'bold'^), bg='#1e1e2e', fg='#89b4fa', relief=tk.GROOVE^)
echo         f5.pack^(fill=tk.BOTH, expand=True, padx=20, pady=5^)
echo         self.log_t = scrolledtext.ScrolledText^(f5, font^=('Consolas',9^), bg='#313244', fg='#cdd6f4', relief=tk.FLAT^)
echo         self.log_t.pack^(fill=tk.BOTH, expand=True, padx=5, pady=5^)
echo     def browse(self^):
echo         d = filedialog.askdirectory^(^)
echo         if d: self.dir_e.delete^(0, tk.END^); self.dir_e.insert^(0, d^)
echo     def log(self, m^):
echo         self.root.after^(0, lambda: (self.log_t.insert^(tk.END, m+"\n"^), self.log_t.see^(tk.END^)^)^)
echo     def uprog(self, c, t^):
echo         if t > 0:
echo             p = (c/t^)*100
echo             self.root.after^(0, lambda: (self.prog_v.set^(p^), self.status.config^(text=f"Progress: {c}/{t} ({p:.1f}%%)"^)^)^)
echo     def scan(self^):
echo         url = self.url_e.get^(^).strip^(^)
echo         if not url or url == "https://":
echo             messagebox.showwarning^("Warning", "Masukkan URL!"^)
echo             return
echo         self.log_t.delete^(1.0, tk.END^)
echo         self.log^(f"[INFO] Scanning: {url}"^)
echo         self.status.config^(text="Scanning...", fg='#f9e2af'^)
echo         self.scan_b.config^(state=tk.DISABLED^)
echo         def _scan^(^):
echo             try:
echo                 self.dl = MediaDownloader^(url, self.dir_e.get^(^), self.log, self.uprog^)
echo                 html = self.dl.fetch^(url^)
echo                 if html:
echo                     ml = self.dl.extract^(html^)
echo                     cats = {}
echo                     for m in ml: cats[m['cat']] = cats.get^(m['cat'], 0^) + 1
echo                     self.log^(f"\n{'='*50}"^)
echo                     self.log^(f"[HASIL] {len^(ml^)} media:"^)
echo                     for c, n in cats.items^(^): self.log^(f"  - {c}: {n}"^)
echo                     self.log^(f"{'='*50}\n"^)
echo                     self.root.after^(0, lambda: (self.status.config^(text=f"Selesai - {len^(ml^)} media", fg='#a6e3a1'^), self.dl_b.config^(state=tk.NORMAL^)^)^)
echo             except Exception as e: self.log^(f"[ERROR] {e}"^)
echo             finally: self.root.after^(0, lambda: self.scan_b.config^(state=tk.NORMAL^)^)
echo         threading.Thread^(target=_scan, daemon=True^).start^(^)
echo     def start(self^):
echo         if not self.dl or not self.dl.media:
echo             messagebox.showwarning^("Warning", "Scan dulu!"^)
echo             return
echo         cats = []
echo         if self.vi.get^(^): cats.append^('image'^)
echo         if self.vv.get^(^): cats.append^('video'^)
echo         if self.va.get^(^): cats.append^('audio'^)
echo         self.dl_b.config^(state=tk.DISABLED^)
echo         self.cancel_b.config^(state=tk.NORMAL^)
echo         def _dl^(^):
echo             try:
echo                 self.dl.dl_all^(cats=cats, workers=5^)
echo                 self.root.after^(0, lambda: (self.status.config^(text="Selesai!", fg='#a6e3a1'^), messagebox.showinfo^("Done", "Download selesai!"^)^)^)
echo             except Exception as e: self.log^(f"[ERROR] {e}"^)
echo             finally: self.root.after^(0, lambda: (self.dl_b.config^(state=tk.NORMAL^), self.cancel_b.config^(state=tk.DISABLED^)^)^)
echo         threading.Thread^(target=_dl, daemon=True^).start^(^)
echo     def cancel(self^):
echo         if self.dl:
echo             self.dl.cancel = True
echo             self.log^("[INFO] Dibatalkan"^)
echo             self.cancel_b.config^(state=tk.DISABLED^)
echo             self.dl_b.config^(state=tk.NORMAL^)
echo.
echo if __name__ == "__main__":
echo     root = tk.Tk^(^)
echo     App^(root^)
echo     root.mainloop^(^)
) > "%SCRIPT_PATH%"

echo [OK] Script created
echo.
echo ========================================
echo  Setup selesai! Memulai aplikasi...
echo ========================================
echo.

timeout /t 2 /nobreak >nul

REM Run the script
python "%SCRIPT_PATH%"

echo.
echo Tekan tombol apapun untuk keluar...
pause >nul
