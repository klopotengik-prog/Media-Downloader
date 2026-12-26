import { useState } from 'react';

export default function App() {
  const [copiedCmd, setCopiedCmd] = useState('');

  const copyToClipboard = (text: string, id: string) => {
    navigator.clipboard.writeText(text);
    setCopiedCmd(id);
    setTimeout(() => setCopiedCmd(''), 2000);
  };

  return (
    <div style={{
      minHeight: '100vh',
      background: '#0f0f1a',
      color: '#e8e8e8',
      fontFamily: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    }}>
      {/* Background Animation */}
      <div style={{
        position: 'fixed',
        top: 0,
        left: 0,
        width: '100%',
        height: '100%',
        zIndex: 0,
        overflow: 'hidden',
        pointerEvents: 'none',
      }}>
        <div style={{
          position: 'absolute',
          width: '200%',
          height: '200%',
          top: '-50%',
          left: '-50%',
          background: `radial-gradient(circle at 20% 50%, rgba(108, 99, 255, 0.05) 0%, transparent 50%),
                      radial-gradient(circle at 80% 20%, rgba(240, 147, 251, 0.05) 0%, transparent 50%),
                      radial-gradient(circle at 50% 80%, rgba(79, 172, 254, 0.05) 0%, transparent 50%)`,
          animation: 'bgRotate 30s linear infinite',
        }} />
      </div>

      {/* Header */}
      <header style={{ textAlign: 'center', padding: '80px 20px 40px', position: 'relative', zIndex: 1 }}>
        <div style={{ fontSize: '4rem', marginBottom: '20px', animation: 'float 3s ease-in-out infinite' }}>🎬</div>
        <h1 style={{
          fontSize: '3rem',
          background: 'linear-gradient(135deg, #6c63ff, #3f51b5)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
          marginBottom: '15px',
          fontWeight: 800,
        }}>
          Media Downloader Pro
        </h1>
        <p style={{ fontSize: '1.3rem', color: '#a0a0b0', maxWidth: '600px', margin: '0 auto' }}>
          Tool Windows untuk download semua media (gambar, video, audio) dari website manapun dengan mudah dan cepat
        </p>
      </header>

      {/* Download Section */}
      <section style={{ textAlign: 'center', padding: '40px 20px', position: 'relative', zIndex: 1 }}>
        <a href="/media_downloader.py" download style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: '12px',
          padding: '18px 40px',
          background: 'linear-gradient(135deg, #6c63ff, #3f51b5)',
          color: 'white',
          textDecoration: 'none',
          borderRadius: '50px',
          fontSize: '1.2rem',
          fontWeight: 700,
          boxShadow: '0 10px 30px rgba(108, 99, 255, 0.3)',
          transition: 'all 0.3s ease',
          marginBottom: '15px',
        }}>
          ⬇️ Download Python Script (GUI)
        </a>
        <br />
        <a href="/media_downloader_cli.py" download style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: '12px',
          padding: '18px 40px',
          background: 'linear-gradient(135deg, #4facfe, #00f2fe)',
          color: 'white',
          textDecoration: 'none',
          borderRadius: '50px',
          fontSize: '1.2rem',
          fontWeight: 700,
          boxShadow: '0 10px 30px rgba(79, 172, 254, 0.3)',
          transition: 'all 0.3s ease',
          marginBottom: '15px',
        }}>
          ⬇️ Download CLI Version
        </a>
        <br />
        <a href="/RUN_ME.bat" download style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: '12px',
          padding: '15px 35px',
          background: 'linear-gradient(135deg, #a6e3a1, #4caf50)',
          color: '#1e1e2e',
          textDecoration: 'none',
          borderRadius: '50px',
          fontSize: '1.1rem',
          fontWeight: 700,
          boxShadow: '0 10px 30px rgba(166, 227, 161, 0.3)',
          transition: 'all 0.3s ease',
        }}>
          🖥️ Download BAT Launcher
        </a>
        <div style={{
          display: 'inline-block',
          padding: '5px 15px',
          background: 'rgba(108, 99, 255, 0.2)',
          border: '1px solid rgba(108, 99, 255, 0.3)',
          borderRadius: '20px',
          fontSize: '0.85rem',
          color: '#8b83ff',
          marginTop: '15px',
        }}>
          v1.0 • Python 3.8+ • Windows 10/11
        </div>
      </section>

      {/* Features */}
      <section style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))',
        gap: '25px',
        padding: '60px 40px',
        maxWidth: '1200px',
        margin: '0 auto',
        position: 'relative',
        zIndex: 1,
      }}>
        {[
          { icon: '🖼️', title: 'Download Gambar', desc: 'Download semua gambar: JPG, PNG, GIF, WebP, SVG, dan format lainnya.' },
          { icon: '🎥', title: 'Download Video', desc: 'Ekstrak video dari halaman: MP4, WebM, MKV, dan format lainnya.' },
          { icon: '🎵', title: 'Download Audio', desc: 'Download semua audio: MP3, WAV, OGG, FLAC, dan lainnya.' },
          { icon: '⚡', title: 'Multi-Threading', desc: 'Download cepat dengan multi-threading hingga 20 thread.' },
          { icon: '🎨', title: 'GUI Modern', desc: 'Interface dark mode, progress bar, dan log real-time.' },
          { icon: '🔍', title: 'Deep Scan', desc: 'Scan srcset, data attributes, background CSS, dan JavaScript.' },
        ].map((f, i) => (
          <div key={i} style={{
            background: '#16213e',
            borderRadius: '20px',
            padding: '35px',
            border: '1px solid rgba(255,255,255,0.05)',
            transition: 'all 0.3s ease',
          }}>
            <div style={{ fontSize: '2.5rem', marginBottom: '15px' }}>{f.icon}</div>
            <h3 style={{ fontSize: '1.2rem', marginBottom: '10px' }}>{f.title}</h3>
            <p style={{ color: '#a0a0b0', fontSize: '0.95rem' }}>{f.desc}</p>
          </div>
        ))}
      </section>

      {/* Steps */}
      <section style={{ padding: '60px 40px', maxWidth: '900px', margin: '0 auto', position: 'relative', zIndex: 1 }}>
        <h2 style={{
          textAlign: 'center',
          fontSize: '2rem',
          marginBottom: '40px',
          background: 'linear-gradient(135deg, #4facfe, #00f2fe)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
        }}>
          🚀 Cara Menggunakan
        </h2>

        {[
          {
            num: '1',
            title: 'Install Python',
            desc: 'Download dan install Python 3.8+ dari python.org. Centang "Add Python to PATH".',
            code: 'https://www.python.org/downloads/'
          },
          {
            num: '2',
            title: 'Download Tool',
            desc: 'Download file media_downloader.py dan RUN_ME.bat ke folder yang sama.',
            code: null
          },
          {
            num: '3',
            title: 'Jalankan',
            desc: 'Double-click RUN_ME.bat atau buka Command Prompt dan jalankan:',
            code: 'python media_downloader.py'
          },
          {
            num: '4',
            title: 'Masukkan URL & Download',
            desc: 'Masukkan URL website, klik "Scan Media", lalu klik "Download Semua".',
            code: 'https://dramakita.io/drama/barista-di-dunia-kiamat/'
          },
        ].map((step, i) => (
          <div key={i} style={{
            display: 'flex',
            gap: '20px',
            marginBottom: '30px',
            padding: '25px',
            background: '#1a1a2e',
            borderRadius: '15px',
            border: '1px solid rgba(255,255,255,0.05)',
          }}>
            <div style={{
              flexShrink: 0,
              width: '50px',
              height: '50px',
              background: 'linear-gradient(135deg, #4facfe, #00f2fe)',
              borderRadius: '50%',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '1.3rem',
              fontWeight: 800,
              color: '#0f0f1a',
            }}>
              {step.num}
            </div>
            <div>
              <h3 style={{ fontSize: '1.1rem', marginBottom: '8px' }}>{step.title}</h3>
              <p style={{ color: '#a0a0b0', fontSize: '0.95rem' }}>{step.desc}</p>
              {step.code && (
                <div
                  onClick={() => copyToClipboard(step.code!, `step-${i}`)}
                  style={{
                    background: '#0f0f1a',
                    padding: '12px 18px',
                    borderRadius: '8px',
                    fontFamily: "'Consolas', monospace",
                    fontSize: '0.9rem',
                    color: '#4facfe',
                    marginTop: '10px',
                    border: '1px solid rgba(79, 172, 254, 0.2)',
                    display: 'inline-block',
                    cursor: 'pointer',
                  }}
                >
                  {step.code}
                  {copiedCmd === `step-${i}` ? ' ✅' : ' 📋'}
                </div>
              )}
            </div>
          </div>
        ))}
      </section>

      {/* CLI Usage */}
      <section style={{ padding: '40px', maxWidth: '900px', margin: '0 auto', position: 'relative', zIndex: 1 }}>
        <h2 style={{
          textAlign: 'center',
          fontSize: '2rem',
          marginBottom: '30px',
          background: 'linear-gradient(135deg, #f093fb, #f5576c)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
        }}>
          💻 CLI Version (Command Line)
        </h2>
        <div style={{
          background: '#16213e',
          borderRadius: '15px',
          padding: '25px',
          border: '1px solid rgba(255,255,255,0.1)',
        }}>
          <p style={{ color: '#a0a0b0', marginBottom: '15px' }}>
            Untuk pengguna yang lebih suka command line, gunakan versi CLI:
          </p>
          <div
            onClick={() => copyToClipboard('python media_downloader_cli.py https://dramakita.io/drama/barista-di-dunia-kiamat/', 'cli-basic')}
            style={{
              background: '#0f0f1a',
              padding: '12px 18px',
              borderRadius: '8px',
              fontFamily: "'Consolas', monospace",
              fontSize: '0.85rem',
              color: '#4caf50',
              marginBottom: '10px',
              cursor: 'pointer',
              border: '1px solid rgba(76, 175, 80, 0.2)',
            }}
          >
            <span style={{ color: '#a0a0b0' }}># Basic usage</span><br />
            python media_downloader_cli.py https://dramakita.io/drama/barista-di-dunia-kiamat/
            {copiedCmd === 'cli-basic' ? ' ✅' : ' 📋'}
          </div>
          <div
            onClick={() => copyToClipboard('python media_downloader_cli.py https://example.com -o ./downloads -t image,video -w 10 --deep', 'cli-advanced')}
            style={{
              background: '#0f0f1a',
              padding: '12px 18px',
              borderRadius: '8px',
              fontFamily: "'Consolas', monospace",
              fontSize: '0.85rem',
              color: '#4facfe',
              cursor: 'pointer',
              border: '1px solid rgba(79, 172, 254, 0.2)',
            }}
          >
            <span style={{ color: '#a0a0b0' }}># Advanced with options</span><br />
            python media_downloader_cli.py https://example.com -o ./downloads -t image,video -w 10 --deep
            {copiedCmd === 'cli-advanced' ? ' ✅' : ' 📋'}
          </div>
        </div>
      </section>

      {/* Preview */}
      <section style={{ padding: '40px', maxWidth: '1000px', margin: '0 auto', position: 'relative', zIndex: 1 }}>
        <h2 style={{
          textAlign: 'center',
          fontSize: '2rem',
          marginBottom: '30px',
          background: 'linear-gradient(135deg, #f093fb, #f5576c)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
        }}>
          📺 Preview Tampilan
        </h2>
        <div style={{
          background: '#16213e',
          borderRadius: '15px',
          overflow: 'hidden',
          border: '1px solid rgba(255,255,255,0.1)',
          boxShadow: '0 30px 60px rgba(0,0,0,0.5)',
        }}>
          <div style={{
            background: '#2d2d3f',
            padding: '12px 15px',
            display: 'flex',
            alignItems: 'center',
            gap: '8px',
          }}>
            <div style={{ width: '12px', height: '12px', borderRadius: '50%', background: '#ff5f57' }} />
            <div style={{ width: '12px', height: '12px', borderRadius: '50%', background: '#febc2e' }} />
            <div style={{ width: '12px', height: '12px', borderRadius: '50%', background: '#28c840' }} />
            <span style={{ marginLeft: '10px', fontSize: '0.85rem', color: '#a0a0b0' }}>🎬 Media Downloader Pro</span>
          </div>
          <div style={{
            padding: '30px',
            fontFamily: "'Consolas', monospace",
            fontSize: '0.85rem',
            color: '#a0a0b0',
            lineHeight: '1.8',
          }}>
            <span style={{ color: '#4facfe' }}>[INFO]</span> Memulai scan: https://dramakita.io/drama/barista-di-dunia-kiamat/<br />
            <span style={{ color: '#4facfe' }}>[INFO]</span> Mengambil halaman...<br />
            <span style={{ color: '#4caf50' }}>[OK]</span> Halaman berhasil diambil<br />
            <br />
            ══════════════════════════════════════════════════════<br />
            <span style={{ color: '#ff9800' }}>[HASIL SCAN]</span> Ditemukan 47 media:<br />
            &nbsp;&nbsp;- image: 38 files<br />
            &nbsp;&nbsp;- video: 5 files<br />
            &nbsp;&nbsp;- audio: 4 files<br />
            ══════════════════════════════════════════════════════<br />
            <br />
            <span style={{ color: '#4facfe' }}>[INFO]</span> Total media: 47 files<br />
            <span style={{ color: '#4facfe' }}>[INFO]</span> Mulai download...<br />
            <br />
            <span style={{ color: '#4caf50' }}>[OK]</span> Downloaded: poster-main.jpg (0.45 MB)<br />
            <span style={{ color: '#4caf50' }}>[OK]</span> Downloaded: episode-1-thumb.png (0.32 MB)<br />
            <span style={{ color: '#4caf50' }}>[OK]</span> Downloaded: video-intro.mp4 (12.5 MB)<br />
            <span style={{ color: '#4caf50' }}>[OK]</span> Downloaded: bg-pattern.webp (0.18 MB)<br />
            <span style={{ color: '#ff9800' }}>[SKIP]</span> Sudah ada: logo.png<br />
            <br />
            <span style={{ color: '#4caf50' }}>[SELESAI]</span> Downloaded: 45/47 files ✅
          </div>
        </div>
      </section>

      {/* Supported Types */}
      <section style={{ padding: '40px', maxWidth: '1000px', margin: '0 auto', textAlign: 'center', position: 'relative', zIndex: 1 }}>
        <h2 style={{ fontSize: '2rem', marginBottom: '30px' }}>🌐 Support Berbagai Website & Format</h2>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '10px', justifyContent: 'center', marginBottom: '30px' }}>
          {['📺 Streaming Drama', '📰 Portal Berita', '🛒 E-Commerce', '📸 Gallery Foto', '🎵 Music Sites', '📚 Blog/WordPress', '🎓 Educational', '🏢 Company Profile', '🎮 Gaming Sites', '🍳 Recipe Sites'].map((tag, i) => (
            <span key={i} style={{
              padding: '8px 18px',
              background: '#1a1a2e',
              borderRadius: '20px',
              fontSize: '0.9rem',
              border: '1px solid rgba(255,255,255,0.1)',
            }}>
              {tag}
            </span>
          ))}
        </div>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '10px', justifyContent: 'center' }}>
          {['JPG/PNG/GIF', 'WebP/SVG/AVIF', 'MP4/WebM/MKV', 'MP3/WAV/OGG', 'PDF/ZIP/DOC', 'M3U8/MPD'].map((fmt, i) => (
            <span key={i} style={{
              padding: '6px 14px',
              background: 'rgba(108, 99, 255, 0.15)',
              borderRadius: '15px',
              fontSize: '0.85rem',
              color: '#8b83ff',
              border: '1px solid rgba(108, 99, 255, 0.3)',
            }}>
              {fmt}
            </span>
          ))}
        </div>
      </section>

      {/* Footer */}
      <footer style={{
        textAlign: 'center',
        padding: '40px 20px',
        color: '#a0a0b0',
        fontSize: '0.9rem',
        borderTop: '1px solid rgba(255,255,255,0.05)',
        marginTop: '60px',
        position: 'relative',
        zIndex: 1,
      }}>
        <p>⚠️ Gunakan tool ini dengan bijak. Hormati hak cipta dan ketentuan penggunaan website.</p>
        <p style={{ marginTop: '10px' }}>Media Downloader Pro v1.0 • Made with ❤️ for Windows Users</p>
      </footer>

      {/* CSS Animations */}
      <style>{`
        @keyframes float {
          0%, 100% { transform: translateY(0); }
          50% { transform: translateY(-10px); }
        }
        @keyframes bgRotate {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
        a:hover {
          transform: translateY(-3px);
          filter: brightness(1.1);
        }
        body {
          margin: 0;
          padding: 0;
        }
        * {
          box-sizing: border-box;
        }
      `}</style>
    </div>
  );
}
