"""
==============================================
  Media Downloader Pro - CLI Version
  Versi Command Line (tanpa GUI)
==============================================

  Cara Menggunakan:
  python media_downloader_cli.py <URL> [OPTIONS]

  Options:
    -o, --output    Folder output (default: ./downloads)
    -t, --type      Tipe media: image,video,audio,all (default: all)
    -w, --workers   Jumlah thread (default: 5)
    -d, --deep      Deep scan (scan semua link di halaman)
    -v, --verbose   Tampilkan detail lengkap

  Contoh:
    python media_downloader_cli.py https://dramakita.io/drama/barista-di-dunia-kiamat/
    python media_downloader_cli.py https://example.com -o ./my_downloads -t image,video
    python media_downloader_cli.py https://example.com --deep --workers 10
"""

import os
import sys
import re
import time
import argparse
import hashlib
from urllib.parse import urljoin, urlparse, unquote, urldefrag
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("\n" + "="*60)
    print("  ERROR: Dependencies belum terinstall!")
    print("="*60)
    print("\n  Jalankan perintah berikut:")
    print("  pip install requests beautifulsoup4 lxml")
    print("="*60 + "\n")
    sys.exit(1)


class Colors:
    """ANSI Colors untuk terminal"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    
    @staticmethod
    def disable():
        Colors.HEADER = ''
        Colors.BLUE = ''
        Colors.CYAN = ''
        Colors.GREEN = ''
        Colors.WARNING = ''
        Colors.FAIL = ''
        Colors.ENDC = ''
        Colors.BOLD = ''
        Colors.UNDERLINE = ''


class MediaDownloaderCLI:
    """CLI Media Downloader"""
    
    MEDIA_EXTENSIONS = {
        'image': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp', '.ico', '.tiff', '.avif'],
        'video': ['.mp4', '.webm', '.avi', '.mkv', '.mov', '.flv', '.wmv', '.m4v', '.ts'],
        'audio': ['.mp3', '.wav', '.ogg', '.flac', '.aac', '.wma', '.m4a'],
        'document': ['.pdf', '.doc', '.docx', '.zip', '.rar', '.7z', '.epub'],
        'stream': ['.m3u8', '.mpd']
    }
    
    def __init__(self, url, output_dir='./downloads', media_types=None, 
                 max_workers=5, deep_scan=False, verbose=False):
        self.url = url
        self.output_dir = output_dir
        self.media_types = media_types or ['image', 'video', 'audio', 'document', 'stream']
        self.max_workers = max_workers
        self.deep_scan = deep_scan
        self.verbose = verbose
        
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding': 'gzip, deflate, br',
            'Referer': url,
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        })
        
        self.media_found = []
        self.visited_urls = set()
        self.stats = {'downloaded': 0, 'skipped': 0, 'failed': 0, 'total_size': 0}
        
    def print_banner(self):
        """Print banner"""
        banner = f"""
{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗
║          🎬 Media Downloader Pro - CLI v1.0              ║
║     Download Semua Media dari Website dengan Mudah       ║
╚══════════════════════════════════════════════════════════╝{Colors.ENDC}
"""
        print(banner)
        print(f"{Colors.BLUE}[*] Target URL : {self.url}{Colors.ENDC}")
        print(f"{Colors.BLUE}[*] Output     : {os.path.abspath(self.output_dir)}{Colors.ENDC}")
        print(f"{Colors.BLUE}[*] Media Types: {', '.join(self.media_types)}{Colors.ENDC}")
        print(f"{Colors.BLUE}[*] Workers    : {self.max_workers}{Colors.ENDC}")
        print(f"{Colors.BLUE}[*] Deep Scan  : {'Ya' if self.deep_scan else 'Tidak'}{Colors.ENDC}")
        print()
    
    def log(self, level, message):
        """Print log message"""
        prefixes = {
            'info': f"{Colors.BLUE}[INFO]{Colors.ENDC}",
            'ok': f"{Colors.GREEN}[OK]{Colors.ENDC}",
            'warn': f"{Colors.WARNING}[WARN]{Colors.ENDC}",
            'error': f"{Colors.FAIL}[ERROR]{Colors.ENDC}",
            'scan': f"{Colors.CYAN}[SCAN]{Colors.ENDC}"
        }
        prefix = prefixes.get(level, '[???]')
        print(f"  {prefix} {message}")
    
    def fetch_page(self, url):
        """Fetch halaman"""
        try:
            if self.verbose:
                self.log('info', f"Fetching: {url}")
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            return response.text
        except requests.exceptions.Timeout:
            self.log('error', f"Timeout: {url}")
            return None
        except requests.exceptions.HTTPError as e:
            self.log('error', f"HTTP {e.response.status_code}: {url}")
            return None
        except Exception as e:
            self.log('error', f"Failed: {url} - {e}")
            return None
    
    def normalize_url(self, url):
        """Normalisasi URL"""
        if not url:
            return None
        url = url.strip()
        if url.startswith('data:') or url.startswith('javascript:'):
            return None
        if url.startswith('//'):
            url = 'https:' + url
        elif url.startswith('/'):
            url = urljoin(self.url, url)
        elif not url.startswith('http'):
            url = urljoin(self.url, url)
        # Remove fragment
        url, _ = urldefrag(url)
        return unquote(url)
    
    def get_extension(self, url):
        """Dapatkan ekstensi file dari URL"""
        path = urlparse(url).path.lower()
        _, ext = os.path.splitext(path)
        return ext
    
    def categorize_url(self, url):
        """Kategorisasi URL berdasarkan ekstensi"""
        ext = self.get_extension(url)
        for category, extensions in self.MEDIA_EXTENSIONS.items():
            if ext in extensions:
                return category
        return None
    
    def get_filename(self, url):
        """Dapatkan nama file dari URL"""
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path)
        if not filename or filename == '/':
            # Generate filename dari URL hash
            url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
            ext = self.get_extension(url) or '.jpg'
            filename = f"media_{url_hash}{ext}"
        # Bersihkan nama file
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        # Batasi panjang
        if len(filename) > 200:
            name, ext = os.path.splitext(filename)
            filename = name[:195] + ext
        return filename
    
    def extract_from_html(self, html, base_url):
        """Ekstrak media URLs dari HTML"""
        soup = BeautifulSoup(html, 'lxml')
        urls = set()
        
        # 1. Images
        for img in soup.find_all('img'):
            for attr in ['src', 'data-src', 'data-lazy-src', 'data-original', 'data-url']:
                val = img.get(attr)
                if val:
                    n_url = self.normalize_url(val)
                    if n_url:
                        urls.add(n_url)
            # srcset
            for attr in ['srcset', 'data-srcset']:
                val = img.get(attr)
                if val:
                    for item in val.split(','):
                        parts = item.strip().split(' ')
                        if parts:
                            n_url = self.normalize_url(parts[0])
                            if n_url:
                                urls.add(n_url)
        
        # 2. Video
        for vid in soup.find_all(['video', 'source']):
            for attr in ['src', 'data-src']:
                val = vid.get(attr)
                if val:
                    n_url = self.normalize_url(val)
                    if n_url:
                        urls.add(n_url)
            poster = vid.get('poster')
            if poster:
                n_url = self.normalize_url(poster)
                if n_url:
                    urls.add(n_url)
        
        # 3. Audio
        for aud in soup.find_all('audio'):
            for attr in ['src', 'data-src']:
                val = aud.get(attr)
                if val:
                    n_url = self.normalize_url(val)
                    if n_url:
                        urls.add(n_url)
        
        # 4. Links
        for a in soup.find_all('a', href=True):
            href = a['href']
            if self.categorize_url(href):
                n_url = self.normalize_url(href)
                if n_url:
                    urls.add(n_url)
        
        # 5. Iframe
        for iframe in soup.find_all('iframe'):
            src = iframe.get('src')
            if src:
                n_url = self.normalize_url(src)
                if n_url and self.categorize_url(n_url):
                    urls.add(n_url)
        
        # 6. Meta tags
        for meta in soup.find_all('meta'):
            prop = meta.get('property', '') or meta.get('name', '')
            if any(x in prop.lower() for x in ['image', 'video', 'audio']):
                content = meta.get('content')
                if content:
                    n_url = self.normalize_url(content)
                    if n_url:
                        urls.add(n_url)
        
        # 7. Regex patterns di seluruh HTML
        # URL media di JavaScript/inline
        patterns = [
            r'(?:https?:)?//[^"\'\s<>]+?\.(?:jpg|jpeg|png|gif|webp|svg|mp4|webm|mp3|ogg|mkv|avi|m3u8|pdf)(?:\?[^"\'\s<>]*)?',
            r'data-(?:src|url|video|image|original|lazy-src|bg)[\s]*=[\s]*["\']([^"\']+)["\']',
            r'url\(["\']?(https?://[^"\')\s]+?)["\']?\)',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, html, re.IGNORECASE)
            for match in matches:
                url = match if match.startswith('http') else 'https:' + match
                n_url = self.normalize_url(url.rstrip(')\'";'))
                if n_url and self.categorize_url(n_url):
                    urls.add(n_url)
        
        # 8. JSON-LD / structured data
        for script in soup.find_all('script', type='application/ld+json'):
            try:
                import json
                data = json.loads(script.string)
                json_str = json.dumps(data)
                url_matches = re.findall(r'https?://[^"\\]+?\.(?:jpg|jpeg|png|gif|webp|mp4|webm|mp3)', json_str, re.IGNORECASE)
                for m_url in url_matches:
                    n_url = self.normalize_url(m_url)
                    if n_url:
                        urls.add(n_url)
            except:
                pass
        
        return urls
    
    def extract_internal_links(self, html, base_url):
        """Ekstrak link internal untuk deep scan"""
        soup = BeautifulSoup(html, 'lxml')
        base_domain = urlparse(base_url).netloc
        links = set()
        
        for a in soup.find_all('a', href=True):
            href = a['href']
            n_url = self.normalize_url(href)
            if n_url:
                link_domain = urlparse(n_url).netloc
                if link_domain == base_domain and n_url not in self.visited_urls:
                    links.add(n_url)
        
        return links
    
    def scan(self):
        """Scan semua media"""
        self.print_banner()
        self.log('info', 'Memulai scan...')
        print()
        
        # Fetch halaman utama
        html = self.fetch_page(self.url)
        if not html:
            self.log('error', 'Gagal mengambil halaman utama!')
            return False
        
        self.visited_urls.add(self.url)
        
        # Extract media dari halaman utama
        self.log('scan', 'Scanning halaman utama...')
        media_urls = self.extract_from_html(html, self.url)
        
        # Deep scan - scan halaman lain
        if self.deep_scan:
            self.log('info', 'Deep scan aktif - mencari halaman lain...')
            internal_links = self.extract_internal_links(html, self.url)
            self.log('info', f'Ditemukan {len(internal_links)} link internal')
            
            max_pages = 20  # Batasi jumlah halaman
            for i, link in enumerate(list(internal_links)[:max_pages]):
                if link in self.visited_urls:
                    continue
                self.visited_urls.add(link)
                self.log('scan', f'Scanning halaman {i+1}/{min(len(internal_links), max_pages)}: {link[:80]}...')
                
                sub_html = self.fetch_page(link)
                if sub_html:
                    sub_urls = self.extract_from_html(sub_html, link)
                    media_urls.update(sub_urls)
        
        # Filter dan kategorisasi
        for url in media_urls:
            category = self.categorize_url(url)
            if category and category in self.media_types:
                self.media_found.append({
                    'url': url,
                    'category': category,
                    'filename': self.get_filename(url)
                })
        
        # Hapus duplikat berdasarkan URL
        seen = set()
        unique = []
        for m in self.media_found:
            if m['url'] not in seen:
                seen.add(m['url'])
                unique.append(m)
        self.media_found = unique
        
        # Print hasil
        print()
        print(f"{Colors.BOLD}{'═'*60}{Colors.ENDC}")
        print(f"{Colors.GREEN}{Colors.BOLD}  HASIL SCAN: Ditemukan {len(self.media_found)} media{Colors.ENDC}")
        print(f"{Colors.BOLD}{'═'*60}{Colors.ENDC}")
        
        categories = {}
        for m in self.media_found:
            cat = m['category']
            categories[cat] = categories.get(cat, 0) + 1
        
        icons = {'image': '🖼️', 'video': '🎥', 'audio': '🎵', 'document': '📄', 'stream': '📡'}
        for cat, count in sorted(categories.items()):
            icon = icons.get(cat, '📁')
            print(f"  {icon} {cat:12s}: {count} files")
        
        print(f"{Colors.BOLD}{'═'*60}{Colors.ENDC}")
        print()
        
        return len(self.media_found) > 0
    
    def download_file(self, media_info):
        """Download satu file"""
        url = media_info['url']
        category = media_info['category']
        filename = media_info['filename']
        
        # Buat folder
        category_dir = os.path.join(self.output_dir, category)
        os.makedirs(category_dir, exist_ok=True)
        
        filepath = os.path.join(category_dir, filename)
        
        # Skip jika sudah ada
        if os.path.exists(filepath):
            self.stats['skipped'] += 1
            if self.verbose:
                self.log('warn', f"Skip (exists): {filename}")
            return True
        
        try:
            response = self.session.get(url, timeout=60, stream=True)
            response.raise_for_status()
            
            # Cek content type
            content_type = response.headers.get('content-type', '')
            if 'text/html' in content_type and 'application' not in content_type:
                self.stats['skipped'] += 1
                return False
            
            # Download
            total_size = int(response.headers.get('content-length', 0))
            downloaded_size = 0
            
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded_size += len(chunk)
            
            size_str = self.format_size(downloaded_size)
            self.stats['downloaded'] += 1
            self.stats['total_size'] += downloaded_size
            
            if self.verbose or True:
                self.log('ok', f"{filename} ({size_str})")
            
            return True
            
        except Exception as e:
            self.stats['failed'] += 1
            self.log('error', f"Failed: {filename} - {str(e)[:60]}")
            if os.path.exists(filepath):
                os.remove(filepath)
            return False
    
    def download_all(self):
        """Download semua media"""
        if not self.media_found:
            self.log('warn', 'Tidak ada media untuk didownload!')
            return
        
        total = len(self.media_found)
        self.log('info', f'Mulai download {total} files dengan {self.max_workers} workers...')
        print()
        
        start_time = time.time()
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(self.download_file, m): m for m in self.media_found}
            
            done_count = 0
            for future in as_completed(futures):
                done_count += 1
                try:
                    future.result()
                except Exception as e:
                    self.stats['failed'] += 1
                
                # Progress bar
                progress = (done_count / total) * 100
                bar_length = 40
                filled = int(bar_length * done_count / total)
                bar = '█' * filled + '░' * (bar_length - filled)
                sys.stdout.write(f'\r  {Colors.CYAN}[{bar}]{Colors.ENDC} {done_count}/{total} ({progress:.0f}%)')
                sys.stdout.flush()
        
        elapsed = time.time() - start_time
        print()
        print()
        
        # Print summary
        print(f"{Colors.BOLD}{'═'*60}{Colors.ENDC}")
        print(f"{Colors.GREEN}{Colors.BOLD}  DOWNLOAD SELESAI!{Colors.ENDC}")
        print(f"{Colors.BOLD}{'═'*60}{Colors.ENDC}")
        print(f"  ✅ Downloaded : {self.stats['downloaded']} files")
        print(f"  ⏭️  Skipped   : {self.stats['skipped']} files")
        print(f"  ❌ Failed     : {self.stats['failed']} files")
        print(f"  📦 Total Size : {self.format_size(self.stats['total_size'])}")
        print(f"  ⏱️  Waktu     : {elapsed:.1f} detik")
        print(f"  📁 Lokasi     : {os.path.abspath(self.output_dir)}")
        print(f"{Colors.BOLD}{'═'*60}{Colors.ENDC}")
    
    def format_size(self, size_bytes):
        """Format ukuran file"""
        if size_bytes == 0:
            return "0 B"
        units = ['B', 'KB', 'MB', 'GB']
        i = 0
        size = float(size_bytes)
        while size >= 1024 and i < len(units) - 1:
            size /= 1024
            i += 1
        return f"{size:.2f} {units[i]}"
    
    def run(self):
        """Jalankan full process"""
        if self.scan():
            self.download_all()
        else:
            self.log('warn', 'Tidak ada media yang ditemukan.')


def main():
    parser = argparse.ArgumentParser(
        description='🎬 Media Downloader Pro - Download semua media dari website',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh penggunaan:
  python media_downloader_cli.py https://dramakita.io/drama/barista-di-dunia-kiamat/
  python media_downloader_cli.py https://example.com -o ./downloads -t image,video
  python media_downloader_cli.py https://example.com --deep --workers 10
        """
    )
    
    parser.add_argument('url', help='URL website yang akan di-scan')
    parser.add_argument('-o', '--output', default='./downloads', help='Folder output (default: ./downloads)')
    parser.add_argument('-t', '--type', default='all', help='Tipe media: image,video,audio,document,stream,all (default: all)')
    parser.add_argument('-w', '--workers', type=int, default=5, help='Jumlah thread (default: 5)')
    parser.add_argument('-d', '--deep', action='store_true', help='Deep scan - scan semua link internal')
    parser.add_argument('-v', '--verbose', action='store_true', help='Tampilkan detail lengkap')
    parser.add_argument('--no-color', action='store_true', help='Disable warna terminal')
    
    args = parser.parse_args()
    
    if args.no_color:
        Colors.disable()
    
    # Parse media types
    if args.type == 'all':
        media_types = ['image', 'video', 'audio', 'document', 'stream']
    else:
        media_types = [t.strip() for t in args.type.split(',')]
    
    # Create downloader
    downloader = MediaDownloaderCLI(
        url=args.url,
        output_dir=args.output,
        media_types=media_types,
        max_workers=args.workers,
        deep_scan=args.deep,
        verbose=args.verbose
    )
    
    # Run
    downloader.run()


if __name__ == '__main__':
    main()
