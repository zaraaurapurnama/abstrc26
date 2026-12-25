import re, shutil, json
from pathlib import Path

# ISI DATA ANDA
WA = ""  # format 628xxxxxxxxxx
EMAIL = "[EMAIL]"
ALAMAT = "[KECAMATAN], Martapura, OKU Timur"

NAMA = "Media Teknologi Martapura"
SITE = "https://jasapembuatanwebokutimur.great-site.net"
CHAT = f"https://wa.me/{WA}" if WA else "/contact"

def edit(path, pairs):
    p = Path(path); s = p.read_text(encoding="utf-8")
    for pat, new in pairs:
        s, n = re.subn(pat, lambda m: new, s, flags=re.S)
        if not n: print("PERINGATAN tidak cocok:", path, pat)
    p.write_text(s, encoding="utf-8")

edit("src/layouts/Layout.astro", [
    (r"https://tailcast\.vercel\.app", SITE),
    (r"Open-source dark-themed[^']*", "Jasa pembuatan website UMKM, sekolah, desa, dan instansi di OKU Timur. Paket lengkap mulai Rp1,2 juta."),
    (r'lang="en"', 'lang="id"'), (r"en_US", "id_ID"), (r'content="Tailcast"', f'content="{NAMA}"'),
    (r"import InvitationModal[^\n]*\n", ""), (r"<InvitationModal />", ""),
    (r'<meta (property="og:image[^"]*"|name="twitter:image")[^>]*/>', ""),
])
edit("src/components/Navbar.astro", [
    (r"\s*\{ label: '(Blog|Careers)'[^}]*\},", ""),
    (r"<TailcastLogo />", '<span class="font-bold text-purple-400">MT</span>'),
    (r">Tailcast<", ">Media Teknologi<"),
    (r"https://github\.com/matt765/Tailcast", CHAT),
    (r"Source code \(opens in new tab\)", "Konsultasi"), (r"Source code", "Konsultasi"),
    (r"<GithubIcon[^>]*/>", ""),
])

def page(file, title, body):
    Path(file).write_text(f"""---
import Layout from '../layouts/Layout.astro';
import Navbar from '../components/Navbar.astro';
import Footer from '../components/Footer.astro';
import ScrollUpButton from '../components/ScrollUpButton.astro';
---
<Layout title="{title} | {NAMA}">
  <Navbar />
  <div class="mx-auto max-w-5xl px-6 pt-32 pb-20 text-gray-400">{body}</div>
  <Footer />
  <ScrollUpButton />
</Layout>
""", encoding="utf-8")

H1 = lambda t, p: f'<h1 class="mb-4 text-center text-4xl font-bold text-white md:text-5xl">{t}</h1><p class="mx-auto mb-10 max-w-2xl text-center">{p}</p>'
H2 = lambda t: f'<h2 class="mt-16 mb-6 text-center text-3xl font-bold text-white">{t}</h2>'
BOX = "rounded-2xl border border-gray-700 bg-white/5 p-6"
BTN = "mt-4 inline-block rounded-lg bg-purple-600 px-6 py-3 font-semibold text-white"
btn = lambda t="Konsultasi Gratis": f'<a class="{BTN}" href="{CHAT}">{t}</a>'
def cards(items):
    return '<div class="grid gap-4 md:grid-cols-2">' + "".join(
        f'<div class="{BOX}"><h3 class="mb-2 text-xl font-semibold text-white">{a}</h3><p>{b}</p></div>' for a, b in items) + "</div>"

layanan = cards([("Company Profile", "Perkenalkan usaha atau lembaga secara meyakinkan."),
    ("Katalog Online", "Tampilkan produk, terima pesanan lewat WhatsApp."),
    ("Website Sekolah &amp; Desa", "Profil, berita, pengumuman, dan galeri."),
    ("Landing Page", "Satu halaman untuk promosi produk atau acara.")])

paket = [("Landing Page", "1.200.000", "500.000", "1 halaman, 3–5 hari"),
    ("Company Profile ★", "2.500.000", "750.000", "Hingga 5 halaman dan galeri, 7–10 hari"),
    ("Katalog Online", "3.500.000", "900.000", "Hingga 30 produk, panel admin, 10–14 hari"),
    ("Sekolah / Desa", "4.500.000", "1.000.000", "Berita, galeri, panel admin, 14–21 hari")]
harga = cards([(n, f'<span class="text-2xl font-bold text-white">Rp{h}</span><br>Perpanjangan Rp{r}/tahun<br>{i}') for n, h, r, i in paket])
harga += '<p class="mt-6 text-center">Termasuk domain .com/.my.id dan hosting 1 tahun, SSL, tampilan responsif, tombol WhatsApp, Google Maps, SEO dasar, revisi 3x, panduan, dan garansi bug 30 hari.</p><p class="mt-2 text-center">Tambahan: halaman Rp200.000 · perawatan Rp200.000/bulan · logo Rp300.000 · email bisnis mulai Rp300.000/tahun.</p>'

faq = "".join(f'<details class="{BOX} mb-3"><summary class="cursor-pointer text-white">{q}</summary><p class="mt-2">{a}</p></details>' for q, a in [
    ("Harus paham teknologi?", "Tidak. Cukup siapkan informasi dan foto."),
    ("Bisa dibayar dua tahap?", "Bisa: uang muka 50% dan pelunasan."),
    ("Kalau tidak diperpanjang?", "Website nonaktif setelah masa domain dan hosting berakhir.")])

page("src/pages/index.astro", "Jasa Pembuatan Website OKU Timur",
    H1("Website Profesional untuk Usaha di OKU Timur", "Kami bantu UMKM, sekolah, desa, dan organisasi tampil di internet. Paket lengkap mulai Rp1,2 juta.")
    + f'<div class="text-center">{btn()}</div>' + H2("Layanan") + layanan + H2("Paket Harga") + harga + H2("Pertanyaan Umum") + faq)
page("src/pages/services.astro", "Layanan dan Harga",
    H1("Layanan dan Harga", "Pilih paket sesuai kebutuhan.") + layanan + H2("Paket") + harga
    + H2("Alur Pemesanan") + cards([("1. Konsultasi", "Gratis."), ("2. Uang muka", "Penawaran disetujui, bayar 50%."),
      ("3. Pengerjaan", "Desain, pembuatan, dan revisi."), ("4. Serah terima", "Pelunasan, website tayang, akses penuh diserahkan.")])
    + f'<div class="text-center">{btn()}</div>')
page("src/pages/about.astro", "Tentang Kami",
    H1("Tentang Kami", f"{NAMA} melayani pembuatan website di Martapura, OKU Timur, dan sekitarnya.")
    + cards([("Terjangkau", "Usaha kecil juga layak tampil profesional."), ("Cepat", "Website ringan dan nyaman di HP."),
      ("Terbuka", "Biaya disepakati sebelum dikerjakan."), ("Didampingi", "Dari domain sampai serah terima.")]))
page("src/pages/contact.astro", "Kontak",
    H1("Ceritakan Kebutuhan Website Anda", "Senin–Sabtu, 08.00–17.00 WIB")
    + f'<div class="{BOX} text-center"><p>WhatsApp: {"+" + WA if WA else "[NOMOR WHATSAPP]"}<br>Email: {EMAIL}<br>Alamat: {ALAMAT}</p>'
    + (btn("Chat WhatsApp") if WA else "") + "</div>")

Path("src/components/Footer.astro").write_text(f'<footer class="border-t border-gray-800 py-8 text-center text-sm text-gray-400">© 2026 {NAMA} · Jasa pembuatan website di OKU Timur</footer>\n', encoding="utf-8")

for d in ("src/pages/blog", "src/pages/careers"):
    shutil.rmtree(d, ignore_errors=True)
Path("public/og-image.png").unlink(missing_ok=True)
Path("public/robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap-index.xml\n")
