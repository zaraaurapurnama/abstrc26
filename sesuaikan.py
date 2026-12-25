import re, json, shutil
from pathlib import Path

# ===== ISI DATA ANDA =====
WA = "0895346796900"
EMAIL = "absrenv@protonmail.com"
KECAMATAN = "Martapura"
# =========================
NAMA = "Media Teknologi Martapura"
SITE = "https://jasapembuatanwebokutimur.great-site.net"
CHAT = f"https://wa.me/{WA}?text=Halo%20{NAMA.replace(' ', '%20')}%2C%20saya%20ingin%20konsultasi%20pembuatan%20website." if WA else "/#kontak"
C = "src/components/"

def sub(f, pat, new, count=0):
    p = Path(f); s = p.read_text(encoding="utf-8")
    s, n = re.subn(pat, lambda m: new, s, count=count, flags=re.S)
    if not n: print("PERINGATAN:", f, pat)
    p.write_text(s, encoding="utf-8")

def teks(f, *pairs):  # ganti teks, spasi/baris baru diabaikan
    for a, b in pairs:
        sub(f, r"\s+".join(map(re.escape, a.split())), b)

teks(C+"Hero.astro", ("Discover new data flow", "Jasa Pembuatan Website OKU Timur"),
    ("One platform to track", "Website Profesional"), ("the full picture", "untuk Usaha di OKU Timur"),
    ("A complete analytics platform designed to scale with your team - from your first event to billions of data points.", "Kami bantu UMKM, sekolah, desa, dan organisasi tampil di internet. Paket lengkap dengan domain, hosting, dan SSL, mulai Rp1,2 juta."))
sub(C+"Hero.astro", r">\s*Get Started\s*<", ">Konsultasi Gratis<")
sub(C+"Hero.astro", r">\s*Live demo\s*<", ">Lihat Layanan<")
teks(C+"Features1.astro", ("Embrace Innovation", "Layanan"), ("Unlike any tool you used before", "Website sesuai kebutuhan Anda"),
    ("Discover a new level of data analysis with our innovative and user-friendly platform. Transform your business needs with actionable insights.", "Perawatan juga tersedia: pembaruan konten, backup, dan perbaikan."),
    ("Real-time data visualization", "Company Profile dan Landing Page"), ("Advanced predictive analytics", "Katalog Online dengan pesanan WhatsApp"), ("Seamless integration with APIs", "Website Sekolah dan Desa"))
teks(C+"Features2.astro", ("Make Data-Driven Decisions", "Tentang Kami"), ("Issue tracking you'll enjoy using", NAMA),
    ("Monitor and track data issues with ease using our intuitive and efficient issue tracking system. Stay ahead of potential problems and improve your workflow.", "Melayani pembuatan website di Martapura, OKU Timur, dan sekitarnya, dengan website yang cepat, sesuai anggaran, dan komunikasi yang terbuka."),
    ("Collaborative environment", "Usaha kecil juga layak tampil profesional"), ("Smart issue categorization", "Website ringan dan nyaman di HP"), ("Customizable notifications", "Biaya disepakati sebelum dikerjakan"))
sub(C+"Features2.astro", r"<section", '<section id="about"', 1)
teks(C+"FeaturesDiagonal.astro", ("Accelerate Your Success", "Alur Pemesanan"), ("Build &amp; Launch without problems", "Mudah dari awal sampai tayang"),
    ("Our platform enables you to launch your data-driven projects with ease. Boost productivity and achieve better results. Empower your decision-making with advanced analytics", "1. Konsultasi gratis. 2. Penawaran disetujui, uang muka 50%. 3. Pengerjaan setelah bahan lengkap. 4. Revisi. 5. Pelunasan, website tayang, serah terima akses penuh."))
sub(C+"FeaturesDiagonal.astro", r">\s*Get Started\s*<", ">Konsultasi Gratis<")

# ----- Harga: 4 kartu dengan desain asli -----
f = Path(C+"Pricing.astro"); s = f.read_text(encoding="utf-8")
def blok(s, judul):  # div terluar kartu (2 tingkat di atas <h3>)
    pos = re.search(r"<h3[^>]*>\s*"+judul, s).start(); st = []
    for m in re.finditer(r"<div\b[^>]*?(/?)>|</div>", s[:pos]):
        if m[0] == "</div>": st.pop()
        elif not m[1]: st.append(m.start())
    a = st[-2]; d = 0
    for m in re.finditer(r"<div\b[^>]*?(/?)>|</div>", s[a:]):
        d += -1 if m[0] == "</div>" else (0 if m[1] else 1)
        if d == 0: return a, a+m.end()
T = ["Domain dan hosting 1 tahun", "SSL dan tampilan responsif", "WhatsApp, Google Maps, SEO dasar", "Revisi 3x, panduan, garansi bug 30 hari"]
def kartu(b, lama, nama, harga, desk, isi):
    b = re.sub(r"(<h3[^>]*>\s*)"+lama, lambda m: m[1]+nama, b)
    b = re.sub(r'data-(monthly|yearly)="[^"]*"', lambda m: f'data-{m[1]}="{harga}"', b)
    b = re.sub(r">\s*\$\d+\s*<", ">"+harga+"<", b).replace("/ month", "")
    b = re.sub(r"(<p[^>]*>)[^<{]*(</p>)", lambda m: m[1]+desk+m[2], b, count=1)
    b = b.replace("pricingData.map", json.dumps(isi+T)+".map")
    return re.sub(r">\s*Get Started\s*<", ">Konsultasi Gratis<", b).replace(lama+" plan", nama)
x, y, z = (blok(s, n) for n in ("Beginner", "Standard", "Premium"))
k1 = kartu(s[slice(*x)], "Beginner", "Landing Page", "Rp1,2 jt", "Perpanjangan Rp500.000/tahun", ["1 halaman, 3–5 hari"])
k2 = kartu(s[slice(*y)], "Standard", "Company Profile (terlaris)", "Rp2,5 jt", "Perpanjangan Rp750.000/tahun", ["Hingga 5 halaman dan galeri, 7–10 hari"])
k3 = kartu(s[slice(*z)], "Premium", "Katalog Online", "Rp3,5 jt", "Perpanjangan Rp900.000/tahun", ["Hingga 30 produk, panel admin, 10–14 hari"])
k4 = kartu(s[slice(*z)], "Premium", "Sekolah / Desa", "Rp4,5 jt", "Perpanjangan Rp1.000.000/tahun", ["Berita, galeri, panel admin, 14–21 hari"])
f.write_text(s[:x[0]]+k1+s[x[1]:y[0]]+k2+s[y[1]:z[0]]+k3+k4+s[z[1]:], encoding="utf-8")
teks(C+"Pricing.astro", ("Find Your Perfect Fit", "Paket Harga"), ("Choose your best plan", "Pilih paket yang pas"),
    ("Select the plan that suits your needs and benefit from our analytics tools.", "Tambahan: halaman Rp200.000, perawatan Rp200.000/bulan, logo Rp300.000, email bisnis mulai Rp300.000/tahun. Domain .sch.id dan .desa.id perlu dokumen resmi."))
sub(C+"Pricing.astro", r"<label\b", "<label hidden", 1)

faq = [("Harus paham teknologi?", "Tidak. Cukup siapkan informasi dan foto."), ("Bahan apa yang disiapkan?", "Nama usaha, logo, foto, deskripsi, dan kontak."),
       ("Bisa dibayar dua tahap?", "Bisa: uang muka 50% dan pelunasan."), ("Kalau tidak diperpanjang?", "Website nonaktif setelah masa domain dan hosting berakhir.")]
sub(C+"FAQ.astro", r"const FAQData = \[.*?\n\];", "const FAQData = "+json.dumps([{"question": q, "answer": a} for q, a in faq])+";")
teks(C+"FAQ.astro", ("Have any questions?", "Ada pertanyaan?"), ("Frequently Asked Questions", "Pertanyaan Umum"))

f = C+"CtaBottom.astro"
teks(f, ("Join 10,000+ teams who trust Tailcast", "Ceritakan Kebutuhan Website Anda"),
    ("Free forever for small projects, scalable for growing teams.", f"WhatsApp: {'+'+WA if WA else '[NOMOR WHATSAPP]'} · Email: {EMAIL} · {KECAMATAN}, Martapura, OKU Timur · Senin–Sabtu, 08.00–17.00 WIB"))
sub(f, r">\s*Get started\s*<", ">Chat WhatsApp<"); sub(f, r">\s*Talk to sales\s*<", ">Konsultasi Gratis<")
sub(f, r"<section", '<section id="kontak"', 1)

f = C+"Footer.astro"
data = [{"title": "Menu", "items": ["Home", "About", "Services", "Contact"]}, {"title": "Layanan", "items": ["Company Profile", "Katalog Online", "Sekolah & Desa", "Landing Page"]}, {"title": "Jam Kerja", "items": ["Senin–Sabtu", "08.00–17.00 WIB"]}]
sub(f, r"const footerData = \[.*?\n\];", "const footerData = "+json.dumps(data, ensure_ascii=False)+";")
sub(f, r">Tailcast<", ">"+NAMA+"<")
sub(f, r"Dashboard images were made.*?</a\s*>", f"© 2026 {NAMA} · Jasa pembuatan website di OKU Timur")
sub(f, r"<label[^>]*footer-email.*?</button>", "")
sub(f, r'<a[^>]*aria-label="(Facebook|Twitter|Instagram)".*?</a>', "")

f = C+"Navbar.astro"
sub(f, r"const navbarLinks = \[.*?\];", "const navbarLinks = [{ label: 'Home', href: '/#home' },{ label: 'About', href: '/#about' },{ label: 'Services', href: '/#features' },{ label: 'Contact', href: '/#kontak' }];")
sub(f, r">Tailcast<", ">Media Teknologi<")
sub(f, r"https://github\.com/matt765/Tailcast", CHAT)
sub(f, r"Source code \(opens in new tab\)", "Konsultasi"); sub(f, r"Source code", "Konsultasi")
sub(f, r"<GithubIcon\b[^>]*/>", "")

f = "src/layouts/Layout.astro"
sub(f, r"https://tailcast\.vercel\.app", SITE)
sub(f, r"Open-source dark-themed[^']*", "Jasa pembuatan website UMKM, sekolah, desa, dan instansi di OKU Timur. Paket lengkap dengan domain dan hosting, mulai Rp1,2 juta.")
sub(f, r'lang="en"', 'lang="id"'); sub(f, r'content="Tailcast"', f'content="{NAMA}"')
sub(f, r"import InvitationModal[^\n]*\n", ""); sub(f, r"<InvitationModal />", "")
sub(f, r"</body>", "<script is:inline>document.addEventListener('click',function(e){if(e.target.closest('[data-open-modal]'))location.href="+json.dumps(CHAT)+"})</script></body>")

f = "src/pages/index.astro"
sub(f, r'title="Tailcast"', f'title="Jasa Pembuatan Website OKU Timur | {NAMA}"')
for n in ("Brands", "Gallery", "Testimonials", "Blog"):
    sub(f, rf"<{n} />", ""); sub(f, rf"import {n} from[^\n]*\n", "")
for d in ("src/pages/blog", "src/pages/careers"): shutil.rmtree(d, ignore_errors=True)
for p in ("about", "services", "contact"): Path(f"src/pages/{p}.astro").unlink(missing_ok=True)
print("Selesai")
