import re, json, shutil
from pathlib import Path

# ===== ISI DATA ANDA =====
WA = "62895346796900"  # contoh: 6281234567890
EMAIL = "absrenv@protonmail.com"
KECAMATAN = "Martapura"
# =========================
NAMA = "Media Teknologi Martapura"
SITE = "https://jasapembuatanwebokutimur.great-site.net"
CHAT = f"https://wa.me/{WA}?text=Halo%20{NAMA.replace(' ', '%20')}%2C%20saya%20ingin%20konsultasi%20pembuatan%20website." if WA else "/contact#brief"
C = "src/components/"

def sub(f, pat, new, count=0):
    p = Path(f); s = p.read_text(encoding="utf-8")
    s, n = re.subn(pat, lambda m: new, s, count=count, flags=re.S)
    if not n: print("PERINGATAN:", f, pat)
    p.write_text(s, encoding="utf-8")

def teks(f, *pairs):  # ganti teks, spasi/baris baru diabaikan
    for a, b in pairs:
        sub(f, r"\s+".join(map(re.escape, a.split())), b)

teks(C+"Hero.astro", ("Discover new data flow", "Web Design &amp; Development Studio"),
    ("One platform to track", "Website Profesional"), ("the full picture", "untuk Usaha di OKU Timur"),
    ("A complete analytics platform designed to scale with your team - from your first event to billions of data points.", "Company profile, toko online &amp; custom web untuk UMKM, sekolah, desa, dan organisasi. Paket lengkap dengan domain, hosting, dan SSL, mulai Rp1,2 juta."))
sub(C+"Hero.astro", r">\s*Get Started\s*<", ">Konsultasi Gratis<")
sub(C+"Hero.astro", r">\s*Live demo\s*<", ">Brief Proyek<")
sub(C+"Hero.astro", r'data-open-modal(?=\s+aria-label="Live demo")', 'onclick="location.href=\'/contact#brief\'"')
teks(C+"Features1.astro", ("Embrace Innovation", "Layanan"), ("Unlike any tool you used before", "Website sesuai kebutuhan Anda"),
    ("Discover a new level of data analysis with our innovative and user-friendly platform. Transform your business needs with actionable insights.", "Perawatan juga tersedia: pembaruan konten, backup, dan perbaikan."),
    ("Real-time data visualization", "Company Profile dan Landing Page"), ("Advanced predictive analytics", "Katalog Online dengan pesanan WhatsApp"), ("Seamless integration with APIs", "Website Sekolah, Desa, dan custom web"))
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
sub(f, r"const navbarLinks = \[.*?\];", "const navbarLinks = [{ label: 'Home', href: '/#home' },{ label: 'About', href: '/about' },{ label: 'Services', href: '/services' },{ label: 'Contact', href: '/contact' }];")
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

sub(C+"Footer.astro", r'href="#"(?=\s*>\s*\{item\})', "href={({Home:'/',About:'/about',Services:'/services',Contact:'/contact'})[item] ?? (section.title === 'Layanan' ? '/services' : '/contact')}")

# ----- Formulir brief -----
kolom = 'class="w-full rounded-xl border border-white/15 bg-bgDark3 px-4 py-3 text-white"'
Path(C+"Brief.astro").write_text(f"""<section id="brief" class="bg-bgDark1 flex w-full justify-center px-6 py-20">
  <form id="form-brief" data-wa="{WA}" class="flex w-full max-w-xl flex-col gap-4">
    <h2 class="text-center text-3xl font-bold text-white">Brief Proyek</h2>
    <input name="Nama" required placeholder="Nama usaha / lembaga" {kolom} />
    <select name="Jenis" {kolom}><option>Landing Page</option><option>Company Profile</option><option>Toko / Katalog Online</option><option>Sekolah / Desa</option><option>Custom Web</option></select>
    <textarea name="Kebutuhan" rows="5" required placeholder="Ceritakan kebutuhan Anda" {kolom}></textarea>
    <button class="bg-primaryColor cursor-pointer rounded-xl py-3 font-bold text-white">Kirim lewat WhatsApp</button>
  </form>
</section>
<script is:inline>
  if (!window.briefSiap) {{
    window.briefSiap = true;
    document.addEventListener('submit', function (e) {{
      var f = e.target;
      if (f.id !== 'form-brief') return;
      e.preventDefault();
      if (!f.dataset.wa) return alert('Nomor WhatsApp belum diisi.');
      var t = 'Brief Proyek';
      new FormData(f).forEach(function (v, k) {{ t += '\\n' + k + ': ' + v; }});
      location.href = 'https://wa.me/' + f.dataset.wa + '?text=' + encodeURIComponent(t);
    }});
  }}
</script>
""", encoding="utf-8")

# ----- Halaman per menu -----
def halaman(file, judul, isi):
    imp = "".join(f"import {n} from '../components/{n}.astro';\n" for n in ["Navbar", *isi, "Footer", "ScrollUpButton"])
    badan = "".join(f"<{n} />" for n in isi)
    atas = "" if file == "index" else ' class="pt-20"'
    Path(f"src/pages/{file}.astro").write_text(f"---\nimport Layout from '../layouts/Layout.astro';\n{imp}---\n<Layout title=\"{judul} | {NAMA}\"><Navbar /><main{atas}>{badan}</main><Footer /><ScrollUpButton /></Layout>\n", encoding="utf-8")

halaman("index", "Jasa Pembuatan Website OKU Timur", ["Hero", "Pricing"])
halaman("about", "Tentang Kami", ["Features2", "FAQ"])
halaman("services", "Layanan", ["Features1", "FeaturesDiagonal"])
halaman("contact", "Kontak dan Brief Proyek", ["CtaBottom", "Brief"])
for d in ("src/pages/blog", "src/pages/careers"): shutil.rmtree(d, ignore_errors=True)
print("Selesai")

# ----- Halaman admin -----
Path("public/ubah.js").write_text(r"""(function () {
  var d = null, rapi = function (s) { return s.replace(/\s+/g, ' ').trim(); };
  function pasang() {
    if (!d) return;
    var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), n;
    while ((n = w.nextNode())) {
      var k = rapi(n.nodeValue);
      if (d.teks && Object.prototype.hasOwnProperty.call(d.teks, k)) n.nodeValue = d.teks[k];
    }
    document.querySelectorAll('img').forEach(function (i) {
      var baru = d.gambar && d.gambar[i.getAttribute('src')];
      if (baru) { i.removeAttribute('srcset'); i.src = baru; }
    });
    if (d.wa) {
      var f = document.getElementById('form-brief'); if (f) f.dataset.wa = d.wa;
      document.querySelectorAll('a[href*="wa.me"],a[href="/contact#brief"]').forEach(function (a) { a.href = 'https://wa.me/' + d.wa; });
    }
  }
  window.addEventListener('click', function (e) {
    if (d && d.wa && e.target.closest('[data-open-modal]')) { e.stopPropagation(); location.href = 'https://wa.me/' + d.wa; }
  }, true);
  document.addEventListener('astro:page-load', pasang);
  fetch('/ubah.json?' + Date.now()).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { d = j; pasang(); }).catch(function () {});
})();
""", encoding="utf-8")

Path("public/admin.php").write_text(r"""<?php
session_start();
$kunci = __DIR__ . '/admin-kunci.php';
$data = __DIR__ . '/ubah.json';
function h($s) { return htmlspecialchars($s, ENT_QUOTES, 'UTF-8'); }
function rapi($s) { return trim(preg_replace('/\s+/u', ' ', $s)); }
if (empty($_SESSION['token'])) $_SESSION['token'] = bin2hex(random_bytes(16));
$post = $_SERVER['REQUEST_METHOD'] === 'POST';
if ($post && !hash_equals($_SESSION['token'], $_POST['token'] ?? '')) exit('Sesi habis, muat ulang halaman.');
$hash = is_file($kunci) ? include $kunci : null;
$pesan = '';
if ($post && isset($_POST['sandi'])) {
  if (!$hash) {
    if (strlen($_POST['sandi']) >= 8) {
      $hash = password_hash($_POST['sandi'], PASSWORD_DEFAULT);
      file_put_contents($kunci, '<?php return ' . var_export($hash, true) . ';');
      $_SESSION['masuk'] = true;
    } else $pesan = 'Kata sandi minimal 8 karakter.';
  } elseif (password_verify($_POST['sandi'], $hash)) {
    session_regenerate_id(true); $_SESSION['masuk'] = true;
  } else { sleep(3); $pesan = 'Kata sandi salah.'; }
}
if (isset($_GET['keluar'])) { session_destroy(); header('Location: admin.php'); exit; }
$masuk = !empty($_SESSION['masuk']);
$d = is_file($data) ? json_decode(file_get_contents($data), true) : [];
$d += ['teks' => [], 'gambar' => [], 'wa' => ''];
$halaman = ['Home' => 'index.html', 'About' => 'about/index.html', 'Services' => 'services/index.html', 'Contact' => 'contact/index.html'];
$h = isset($halaman[$_GET['h'] ?? '']) ? $_GET['h'] : 'Home';
if ($masuk && $post && isset($_POST['simpan'])) {
  foreach ($_POST['asli'] ?? [] as $i => $asli) {
    $baru = rapi($_POST['baru'][$i] ?? '');
    if ($baru === $asli) unset($d['teks'][$asli]); else $d['teks'][$asli] = $baru;
  }
  $d['wa'] = preg_replace('/\D/', '', $_POST['wa'] ?? '');
  $jenis = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp'];
  foreach ($_POST['src'] ?? [] as $i => $src) {
    $tmp = $_FILES['foto']['tmp_name'][$i] ?? '';
    if (!$tmp) continue;
    $info = getimagesize($tmp);
    if (!$info || !isset($jenis[$info['mime']])) { $pesan = 'Gambar harus JPG, PNG, atau WEBP. '; continue; }
    if (!is_dir(__DIR__ . '/gambar')) mkdir(__DIR__ . '/gambar');
    $nama = 'gambar/' . bin2hex(random_bytes(8)) . '.' . $jenis[$info['mime']];
    if (move_uploaded_file($tmp, __DIR__ . '/' . $nama)) $d['gambar'][$src] = '/' . $nama;
  }
  $ok = file_put_contents($data, json_encode($d, JSON_UNESCAPED_UNICODE));
  $pesan .= $ok ? 'Tersimpan.' : 'Gagal menyimpan.';
}
?><!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Admin</title>
<style>body{font:16px system-ui;background:#17181b;color:#fff;max-width:640px;margin:auto;padding:16px}input,textarea{box-sizing:border-box;width:100%;padding:10px;margin:4px 0 14px;border-radius:8px;border:1px solid #555;background:#28292e;color:#fff;font:inherit}button{width:100%;padding:14px;border:0;border-radius:10px;background:#6366f1;color:#fff;font-weight:700}a{color:#a1a3f7;margin-right:14px}img{max-width:160px;display:block}</style>
<h2>Admin Website</h2><p><?= h($pesan) ?></p>
<?php if (!$masuk): ?>
<form method="post"><input type="hidden" name="token" value="<?= h($_SESSION['token']) ?>">
<label><?= $hash ? 'Kata sandi' : 'Buat kata sandi baru (minimal 8 karakter)' ?><input type="password" name="sandi" required></label><button>Masuk</button></form>
<?php else: ?>
<p><?php foreach ($halaman as $n => $f) echo "<a href='?h=$n'>$n</a>"; ?><a href="?keluar=1">Keluar</a></p>
<form method="post" enctype="multipart/form-data" action="?h=<?= h($h) ?>"><input type="hidden" name="token" value="<?= h($_SESSION['token']) ?>">
<label>Nomor WhatsApp (awali 62)<input name="wa" inputmode="numeric" value="<?= h($d['wa']) ?>"></label>
<?php
$dom = new DOMDocument(); libxml_use_internal_errors(true);
$dom->loadHTML('<?xml encoding="utf-8">' . file_get_contents(__DIR__ . '/' . $halaman[$h]));
$x = new DOMXPath($dom); $ada = []; $i = 0;
foreach ($x->query('//body//text()[not(ancestor::script) and not(ancestor::style) and not(ancestor::svg)]') as $t) {
  $a = rapi($t->nodeValue);
  if ($a === '' || isset($ada[$a])) continue;
  $ada[$a] = 1;
  echo '<input type="hidden" name="asli[' . $i . ']" value="' . h($a) . '"><textarea name="baru[' . $i . ']" rows="' . (strlen($a) > 60 ? 4 : 1) . '">' . h($d['teks'][$a] ?? $a) . '</textarea>';
  $i++;
}
echo '<h3>Gambar</h3>'; $j = 0; $g = [];
foreach ($x->query('//body//img') as $img) {
  $src = $img->getAttribute('src');
  if (isset($g[$src])) continue;
  $g[$src] = 1;
  echo '<img src="' . h($d['gambar'][$src] ?? $src) . '" alt=""><input type="hidden" name="src[' . $j . ']" value="' . h($src) . '"><input type="file" name="foto[' . $j . ']" accept="image/jpeg,image/png,image/webp">';
  $j++;
}
?>
<button name="simpan" value="1">Simpan halaman <?= h($h) ?></button></form>
<?php endif; ?>
""", encoding="utf-8")
sub("src/layouts/Layout.astro", r"</body>", '<script is:inline src="/ubah.js" defer></script></body>')
print("Admin siap")
