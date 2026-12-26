"""
==============================================
  Media Downloader Pro - Windows Tool
  Download semua media dari sebuah website
==============================================
  
  Cara Menggunakan:
  1. Install Python dari https://python.org
  2. Install dependencies: pip install requests beautifulsoup4 lxml
  3. Jalankan: python media_downloader.py
  
  Fitur:
  - Download semua gambar (jpg, png, gif, webp, svg)
  - Download semua video (mp4, webm, m3u8)
  - Download semua audio (mp3, wav, ogg)
  - Download semua dokumen (pdf, doc, zip)
  - GUI yang mudah digunakan
  - Filter berdasarkan tipe media
  - Progress bar untuk download
  - Multi-threading untuk kecepatan
"""

import os
import sys
import re
import json
import time
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from urllib.parse import urljoin, urlparse, unquote
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("=" * 50)
    print("ERROR: Dependencies belum terinstall!")
    print("=" * 50)
    print("\nSilakan jalankan perintah berikut di Command Prompt:")
    print("  pip install requests beautifulsoup4 lxml")
    print("\nAtau tekan Enter untuk install otomatis...")
    input()
    os.system("pip install requests beautifulsoup4 lxml")
    import requests
    from bs4 import BeautifulSoup


class MediaDownloader:
    """Core class untuk scraping dan download media"""
    
    MEDIA_EXTENSIONS = {
        'image': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp', '.ico', '.tiff'],
        'video': ['.mp4', '.webm', '.avi', '.mkv', '.mov', '.flv', '.wmv', '.m4v'],
        'audio': ['.mp3', '.wav', '.ogg', '.flac', '.aac', '.wma', '.m4a'],
        'document': ['.pdf', '.doc', '.docx', '.zip', '.rar', '.7z'],
        'stream': ['.m3u8', '.mpd']
    }
    
    def __init__(self, url, output_dir, log_callback=None, progress_callback=None):
        self.url = url
        self.output_dir = output_dir
        self.log_callback = log_callback
        self.progress_callback = progress_callback
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7',
            'Referer': url
        })
        self.media_found = []
        self.downloaded = 0
        self.total_files = 0
        self.is_cancelled = False
        
    def log(self, message):
        if self.log_callback:
            self.log_callback(message)
        print(message)
        
    def update_progress(self, current, total):
        if self.progress_callback:
            self.progress_callback(current, total)
    
    def get_page_content(self, url):
        """Ambil konten halaman"""
        try:
            self.log(f"[INFO] Mengambil halaman: {url}")
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            return response.text
        except Exception as e:
            self.log(f"[ERROR] Gagal mengambil halaman: {e}")
            return None
    
    def extract_media_urls(self, html_content):
        """Ekstrak semua URL media dari HTML"""
        soup = BeautifulSoup(html_content, 'lxml')
        media_urls = set()
        
        # 1. Extract dari tag img
        for img in soup.find_all('img'):
            src = img.get('src') or img.get('data-src') or img.get('data-lazy-src')
            if src:
                media_urls.add(self._normalize_url(src))
            # srcset
            srcset = img.get('srcset') or img.get('data-srcset')
            if srcset:
                for item in srcset.split(','):
                    url = item.strip().split(' ')[0]
                    if url:
                        media_urls.add(self._normalize_url(url))
        
        # 2. Extract dari tag video dan source
        for video in soup.find_all(['video', 'source']):
            src = video.get('src') or video.get('data-src')
            if src:
                media_urls.add(self._normalize_url(src))
            poster = video.get('poster')
            if poster:
                media_urls.add(self._normalize_url(poster))
        
        # 3. Extract dari tag audio
        for audio in soup.find_all('audio'):
            src = audio.get('src') or audio.get('data-src')
            if src:
                media_urls.add(self._normalize_url(src))
        
        # 4. Extract dari tag a (link download)
        for link in soup.find_all('a', href=True):
            href = link['href']
            if self._is_media_file(href):
                media_urls.add(self._normalize_url(href))
        
        # 5. Extract dari tag source (dalam video/audio)
        for source in soup.find_all('source'):
            src = source.get('src')
            if src:
                media_urls.add(self._normalize_url(src))
        
        # 6. Extract dari iframe (embed video)
        for iframe in soup.find_all('iframe'):
            src = iframe.get('src')
            if src and self._is_media_file(src):
                media_urls.add(self._normalize_url(src))
        
        # 7. Extract dari regex di dalam script dan style
        # Cari URL media di dalam JavaScript/inline content
        url_pattern = r'(?:https?://[^\s"\'<>]+?\.(?:jpg|jpeg|png|gif|webp|mp4|webm|mp3|ogg|pdf|zip|mkv|avi|m3u8)[^\s"\'<>]*)'
        found_urls = re.findall(url_pattern, html_content, re.IGNORECASE)
        for url in found_urls:
            media_urls.add(url.rstrip(')\'";'))
        
        # 8. Cari URL di data attributes
        data_pattern = r'data-(?:src|url|video|image|original|lazy)[\s]*=[\s]*["\']([^"\']+)["\']'
        found_data = re.findall(data_pattern, html_content, re.IGNORECASE)
        for url in found_data:
            if url.startswith('http') or url.startswith('//'):
                media_urls.add(self._normalize_url(url))
        
        # 9. Extract dari background-image CSS
        bg_pattern = r'url\(["\']?(.*?)["\']?\)'
        found_bg = re.findall(bg_pattern, html_content)
        for url in found_bg:
            if self._is_media_file(url):
                media_urls.add(self._normalize_url(url))
        
        # 10. Extract dari meta tags (og:image, twitter:image)
        for meta in soup.find_all('meta', property=['og:image', 'og:video']):
            content = meta.get('content')
            if content:
                media_urls.add(self._normalize_url(content))
        
        # Filter dan kategorisasi
        for url in media_urls:
            if url and url != 'about:blank':
                category = self._categorize_media(url)
                if category:
                    self.media_found.append({
                        'url': url,
                        'category': category,
                        'filename': self._get_filename(url)
                    })
        
        return self.media_found
    
    def _normalize_url(self, url):
        """Normalisasi URL"""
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
        """Cek apakah URL adalah file media"""
        url_lower = url.lower().split('?')[0]
        all_extensions = []
        for exts in self.MEDIA_EXTENSIONS.values():
            all_extensions.extend(exts)
        return any(url_lower.endswith(ext) for ext in all_extensions)
    
    def _categorize_media(self, url):
        """Kategorisasi media berdasarkan ekstensi"""
        url_lower = url.lower().split('?')[0]
        for category, extensions in self.MEDIA_EXTENSIONS.items():
            if any(url_lower.endswith(ext) for ext in extensions):
                return category
        return None
    
    def _get_filename(self, url):
        """Ekstrak nama file dari URL"""
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path)
        if not filename:
            filename = f"media_{hash(url) % 100000}"
        # Bersihkan nama file
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        return filename
    
    def download_file(self, media_info, index):
        """Download satu file media"""
        if self.is_cancelled:
            return False
            
        url = media_info['url']
        category = media_info['category']
        filename = media_info['filename']
        
        # Buat folder berdasarkan kategori
        category_dir = os.path.join(self.output_dir, category)
        os.makedirs(category_dir, exist_ok=True)
        
        filepath = os.path.join(category_dir, filename)
        
        # Skip jika sudah ada
        if os.path.exists(filepath):
            self.log(f"[SKIP] Sudah ada: {filename}")
            self.downloaded += 1
            self.update_progress(self.downloaded, self.total_files)
            return True
        
        try:
            response = self.session.get(url, timeout=60, stream=True)
            response.raise_for_status()
            
            # Cek content type
            content_type = response.headers.get('content-type', '')
            if 'text/html' in content_type:
                self.log(f"[SKIP] Bukan media (HTML): {filename}")
                return False
            
            # Download dengan progress
            total_size = int(response.headers.get('content-length', 0))
            
            with open(filepath, 'wb') as f:
                downloaded_size = 0
                for chunk in response.iter_content(chunk_size=8192):
                    if self.is_cancelled:
                        return False
                    if chunk:
                        f.write(chunk)
                        downloaded_size += len(chunk)
            
            size_mb = downloaded_size / (1024 * 1024)
            self.log(f"[OK] Downloaded: {filename} ({size_mb:.2f} MB)")
            self.downloaded += 1
            self.update_progress(self.downloaded, self.total_files)
            return True
            
        except Exception as e:
            self.log(f"[ERROR] Gagal download {filename}: {e}")
            # Hapus file partial
            if os.path.exists(filepath):
                os.remove(filepath)
            return False
    
    def download_all(self, categories=None, max_workers=5):
        """Download semua media yang ditemukan"""
        if not self.media_found:
            self.log("[INFO] Tidak ada media yang ditemukan!")
            return
        
        # Filter berdasarkan kategori
        if categories:
            filtered = [m for m in self.media_found if m['category'] in categories]
        else:
            filtered = self.media_found
        
        # Hapus duplikat berdasarkan URL
        seen_urls = set()
        unique_media = []
        for m in filtered:
            if m['url'] not in seen_urls:
                seen_urls.add(m['url'])
                unique_media.append(m)
        
        self.total_files = len(unique_media)
        self.log(f"\n[INFO] Total media ditemukan: {self.total_files}")
        self.log(f"[INFO] Mulai download ke: {self.output_dir}\n")
        
        # Download dengan multi-threading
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
                    self.log(f"[ERROR] Exception: {e}")
        
        self.log(f"\n[SELESAI] Downloaded: {self.downloaded}/{self.total_files} files")
    
    def cancel(self):
        """Batalkan download"""
        self.is_cancelled = True


class MediaDownloaderApp:
    """GUI Application menggunakan Tkinter"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🎬 Media Downloader Pro - Download Semua Media dari Website")
        self.root.geometry("900x700")
        self.root.configure(bg='#1e1e2e')
        
        # Style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Warna custom
        self.colors = {
            'bg': '#1e1e2e',
            'fg': '#cdd6f4',
            'accent': '#89b4fa',
            'success': '#a6e3a1',
            'error': '#f38ba8',
            'warning': '#f9e2af',
            'surface': '#313244',
            'overlay': '#45475a'
        }
        
        self.downloader = None
        self.download_thread = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup UI components"""
        # Header
        header_frame = tk.Frame(self.root, bg=self.colors['bg'], pady=10)
        header_frame.pack(fill=tk.X, padx=20)
        
        title_label = tk.Label(
            header_frame,
            text="🎬 Media Downloader Pro",
            font=('Segoe UI', 18, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['accent']
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header_frame,
            text="Download semua gambar, video, audio dari website manapun",
            font=('Segoe UI', 10),
            bg=self.colors['bg'],
            fg=self.colors['fg']
        )
        subtitle_label.pack()
        
        # URL Input
        url_frame = tk.Frame(self.root, bg=self.colors['bg'])
        url_frame.pack(fill=tk.X, padx=20, pady=5)
        
        tk.Label(
            url_frame,
            text="URL Website:",
            font=('Segoe UI', 10, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['fg']
        ).pack(anchor=tk.W)
        
        self.url_entry = tk.Entry(
            url_frame,
            font=('Segoe UI', 11),
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            insertbackground=self.colors['fg'],
            relief=tk.FLAT,
            bd=0
        )
        self.url_entry.pack(fill=tk.X, ipady=8, pady=(5, 0))
        self.url_entry.insert(0, "https://")
        
        # Options Frame
        options_frame = tk.LabelFrame(
            self.root,
            text=" Opsi Download ",
            font=('Segoe UI', 10, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['accent'],
            relief=tk.GROOVE,
            bd=2
        )
        options_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Checkboxes untuk tipe media
        check_frame = tk.Frame(options_frame, bg=self.colors['bg'])
        check_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.var_image = tk.BooleanVar(value=True)
        self.var_video = tk.BooleanVar(value=True)
        self.var_audio = tk.BooleanVar(value=True)
        self.var_document = tk.BooleanVar(value=False)
        self.var_stream = tk.BooleanVar(value=False)
        
        checkboxes = [
            ("🖼️ Gambar", self.var_image),
            ("🎥 Video", self.var_video),
            ("🎵 Audio", self.var_audio),
            ("📄 Dokumen", self.var_document),
            ("📡 Stream", self.var_stream)
        ]
        
        for i, (text, var) in enumerate(checkboxes):
            cb = tk.Checkbutton(
                check_frame,
                text=text,
                variable=var,
                font=('Segoe UI', 10),
                bg=self.colors['bg'],
                fg=self.colors['fg'],
                selectcolor=self.colors['surface'],
                activebackground=self.colors['bg'],
                activeforeground=self.colors['accent']
            )
            cb.grid(row=0, column=i, padx=10, sticky=tk.W)
        
        # Thread count
        thread_frame = tk.Frame(options_frame, bg=self.colors['bg'])
        thread_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        tk.Label(
            thread_frame,
            text="Jumlah Thread:",
            font=('Segoe UI', 10),
            bg=self.colors['bg'],
            fg=self.colors['fg']
        ).pack(side=tk.LEFT)
        
        self.thread_var = tk.StringVar(value="5")
        thread_spin = tk.Spinbox(
            thread_frame,
            from_=1,
            to=20,
            textvariable=self.thread_var,
            width=5,
            font=('Segoe UI', 10),
            bg=self.colors['surface'],
            fg=self.colors['fg']
        )
        thread_spin.pack(side=tk.LEFT, padx=5)
        
        # Output directory
        dir_frame = tk.Frame(options_frame, bg=self.colors['bg'])
        dir_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        tk.Label(
            dir_frame,
            text="Folder Output:",
            font=('Segoe UI', 10),
            bg=self.colors['bg'],
            fg=self.colors['fg']
        ).pack(side=tk.LEFT)
        
        self.dir_entry = tk.Entry(
            dir_frame,
            font=('Segoe UI', 10),
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            relief=tk.FLAT
        )
        self.dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.dir_entry.insert(0, os.path.join(os.path.expanduser("~"), "Downloads", "MediaDownloader"))
        
        browse_btn = tk.Button(
            dir_frame,
            text="📁 Browse",
            command=self.browse_directory,
            font=('Segoe UI', 9),
            bg=self.colors['overlay'],
            fg=self.colors['fg'],
            relief=tk.FLAT,
            padx=10
        )
        browse_btn.pack(side=tk.RIGHT)
        
        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg=self.colors['bg'])
        btn_frame.pack(fill=tk.X, padx=20, pady=5)
        
        self.scan_btn = tk.Button(
            btn_frame,
            text="🔍 Scan Media",
            command=self.scan_media,
            font=('Segoe UI', 11, 'bold'),
            bg='#89b4fa',
            fg='#1e1e2e',
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor='hand2'
        )
        self.scan_btn.pack(side=tk.LEFT, padx=5)
        
        self.download_btn = tk.Button(
            btn_frame,
            text="⬇️ Download Semua",
            command=self.start_download,
            font=('Segoe UI', 11, 'bold'),
            bg='#a6e3a1',
            fg='#1e1e2e',
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor='hand2',
            state=tk.DISABLED
        )
        self.download_btn.pack(side=tk.LEFT, padx=5)
        
        self.cancel_btn = tk.Button(
            btn_frame,
            text="❌ Batal",
            command=self.cancel_download,
            font=('Segoe UI', 11, 'bold'),
            bg='#f38ba8',
            fg='#1e1e2e',
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor='hand2',
            state=tk.DISABLED
        )
        self.cancel_btn.pack(side=tk.RIGHT, padx=5)
        
        # Progress Bar
        progress_frame = tk.Frame(self.root, bg=self.colors['bg'])
        progress_frame.pack(fill=tk.X, padx=20, pady=5)
        
        self.progress_var = tk.DoubleVar(value=0)
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            variable=self.progress_var,
            maximum=100,
            mode='determinate'
        )
        self.progress_bar.pack(fill=tk.X, ipady=3)
        
        self.status_label = tk.Label(
            progress_frame,
            text="Siap - Masukkan URL dan klik Scan",
            font=('Segoe UI', 9),
            bg=self.colors['bg'],
            fg=self.colors['warning']
        )
        self.status_label.pack(anchor=tk.W, pady=2)
        
        # Log Area
        log_frame = tk.LabelFrame(
            self.root,
            text=" Log ",
            font=('Segoe UI', 10, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['accent'],
            relief=tk.GROOVE,
            bd=2
        )
        log_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(5, 10))
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            font=('Consolas', 9),
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            insertbackground=self.colors['fg'],
            relief=tk.FLAT,
            wrap=tk.WORD
        )
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Footer
        footer_label = tk.Label(
            self.root,
            text="Media Downloader Pro v1.0 | Gunakan dengan bijak dan hormati hak cipta",
            font=('Segoe UI', 8),
            bg=self.colors['bg'],
            fg=self.colors['overlay']
        )
        footer_label.pack(side=tk.BOTTOM, pady=5)
    
    def browse_directory(self):
        """Buka dialog pilih folder"""
        directory = filedialog.askdirectory()
        if directory:
            self.dir_entry.delete(0, tk.END)
            self.dir_entry.insert(0, directory)
    
    def log(self, message):
        """Tambah pesan ke log"""
        def _update():
            self.log_text.insert(tk.END, message + "\n")
            self.log_text.see(tk.END)
        self.root.after(0, _update)
    
    def update_progress(self, current, total):
        """Update progress bar"""
        if total > 0:
            percentage = (current / total) * 100
            self.root.after(0, lambda: self.progress_var.set(percentage))
            self.root.after(0, lambda: self.status_label.config(
                text=f"Progress: {current}/{total} files ({percentage:.1f}%)"
            ))
    
    def scan_media(self):
        """Scan media dari URL"""
        url = self.url_entry.get().strip()
        
        if not url or url == "https://":
            messagebox.showwarning("Peringatan", "Masukkan URL website terlebih dahulu!")
            return
        
        self.log_text.delete(1.0, tk.END)
        self.log(f"[INFO] Memulai scan: {url}")
        self.status_label.config(text="Scanning...", fg=self.colors['warning'])
        self.scan_btn.config(state=tk.DISABLED)
        
        def _scan():
            try:
                output_dir = self.dir_entry.get()
                self.downloader = MediaDownloader(
                    url=url,
                    output_dir=output_dir,
                    log_callback=self.log,
                    progress_callback=self.update_progress
                )
                
                html = self.downloader.get_page_content(url)
                if html:
                    media_list = self.downloader.extract_media_urls(html)
                    
                    # Hitung per kategori
                    categories = {}
                    for m in media_list:
                        cat = m['category']
                        categories[cat] = categories.get(cat, 0) + 1
                    
                    self.log(f"\n{'='*50}")
                    self.log(f"[HASIL SCAN] Ditemukan {len(media_list)} media:")
                    for cat, count in categories.items():
                        self.log(f"  - {cat}: {count} files")
                    self.log(f"{'='*50}\n")
                    
                    self.root.after(0, lambda: self.status_label.config(
                        text=f"Scan selesai - {len(media_list)} media ditemukan",
                        fg=self.colors['success']
                    ))
                    self.root.after(0, lambda: self.download_btn.config(state=tk.NORMAL))
                else:
                    self.root.after(0, lambda: self.status_label.config(
                        text="Gagal mengambil halaman!",
                        fg=self.colors['error']
                    ))
            except Exception as e:
                self.log(f"[ERROR] {e}")
                self.root.after(0, lambda: self.status_label.config(
                    text=f"Error: {e}",
                    fg=self.colors['error']
                ))
            finally:
                self.root.after(0, lambda: self.scan_btn.config(state=tk.NORMAL))
        
        threading.Thread(target=_scan, daemon=True).start()
    
    def start_download(self):
        """Mulai download semua media"""
        if not self.downloader or not self.downloader.media_found:
            messagebox.showwarning("Peringatan", "Scan media terlebih dahulu!")
            return
        
        # Tentukan kategori yang dipilih
        categories = []
        if self.var_image.get():
            categories.append('image')
        if self.var_video.get():
            categories.append('video')
        if self.var_audio.get():
            categories.append('audio')
        if self.var_document.get():
            categories.append('document')
        if self.var_stream.get():
            categories.append('stream')
        
        if not categories:
            messagebox.showwarning("Peringatan", "Pilih minimal satu tipe media!")
            return
        
        max_workers = int(self.thread_var.get())
        
        self.download_btn.config(state=tk.DISABLED)
        self.cancel_btn.config(state=tk.NORMAL)
        self.status_label.config(text="Downloading...", fg=self.colors['warning'])
        
        def _download():
            try:
                self.downloader.download_all(categories=categories, max_workers=max_workers)
                self.root.after(0, lambda: self.status_label.config(
                    text=f"Download selesai! Folder: {self.dir_entry.get()}",
                    fg=self.colors['success']
                ))
                self.root.after(0, lambda: messagebox.showinfo(
                    "Selesai",
                    f"Download selesai!\n\nLokasi: {self.dir_entry.get()}"
                ))
            except Exception as e:
                self.log(f"[ERROR] {e}")
                self.root.after(0, lambda: self.status_label.config(
                    text=f"Error: {e}",
                    fg=self.colors['error']
                ))
            finally:
                self.root.after(0, lambda: self.download_btn.config(state=tk.NORMAL))
                self.root.after(0, lambda: self.cancel_btn.config(state=tk.DISABLED))
        
        self.download_thread = threading.Thread(target=_download, daemon=True).start()
    
    def cancel_download(self):
        """Batalkan download"""
        if self.downloader:
            self.downloader.cancel()
            self.log("[INFO] Download dibatalkan oleh user")
            self.status_label.config(text="Download dibatalkan", fg=self.colors['error'])
            self.cancel_btn.config(state=tk.DISABLED)
            self.download_btn.config(state=tk.NORMAL)


def main():
    """Main entry point"""
    root = tk.Tk()
    
    # Set icon (jika ada)
    try:
        root.iconbitmap('icon.ico')
    except:
        pass
    
    app = MediaDownloaderApp(root)
    
    # Center window
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    main()
