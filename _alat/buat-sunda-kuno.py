# Bangun ~/alih-aksara-sunda-kuno/index.html dari halaman Jawa (mengikuti buat-sumbawa.py)
# Aksara Sunda Kuno ditulis dengan kode Unicode Sunda dan ditampilkan dengan font Pakuan
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def sk(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(SAMPURASUN, JUDUL, HATUR, KAWALI, HURUF_A, TANDA_A, KHUSUS_A, AKHIR_A, TANYA_A, GAMBAR_A, ANGKA_A, NASKAH_A) = sk(
    'Sampurasun', 'Sunda Kuna', 'Hatur nuhun', 'Kawali', 'Aksara', 'Rarangkén', 'Aksara husus', 'Panungtung', 'Tanya jawab', 'Gambar', 'Angka', 'Naskah')
(C_SUNDA, C_ANAK, C_LAIN, C_AJNYA, C_PUTRA, C_ROMA, C_LEUMPANG, C_AMBEK, C_TAHUN, C_SAKTI, C_KANDANG, C_GHA) = sk(
    'Sunda', 'anak', 'lain', 'ajnya', 'puputra', 'roma', 'leumpang', 'ambek', '1533', 'sakti', 'kandang', 'ghana')
KA = 'ᮊ'
LANG = 'osn-Sund'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Sunda Kuno secara langsung, dengan bentuk huruf naskah lontar dan prasasti, huruf n akhir, k akhir, jnya, tra, ro, reu, leu, angka Sunda Kuno, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Sunda Kuno · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Sunda Kuno Online: Latin ke Aksara Sunda Kuna dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Sunda Kuno: Latin ⇄ aksara Sunda Kuna')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/sunda-kuno')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/sunda-kuno'")
s = s.replace('aksara-jawa.png', 'aksara-sunda-kuno.png')
rep('content="#efe5d6" media', 'content="#e6e9e4" media')
rep('content="#1e1712" media', 'content="#121615" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Sunda Kuno: tulisan {JUDUL} pada batu prasasti"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Pakuan-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Sunda Kuno (aksara Sunda Kuna, Old Sundanese script) dan sebaliknya, aksara naskah lontar, gebang, dan prasasti Kerajaan Sunda dan Pajajaran seperti Prasasti Batutulis, Prasasti Kawali, dan Sanghyang Siksa Kandang Karesian. Ditulis dengan kode Unicode Sunda dan ditampilkan dengan font Pakuan buatan sendiri yang bentuknya miring dan bersudut seperti di naskah. Ada huruf n akhir, k akhir, m akhir, jnya, tra, ro, reu, leu, huruf Sanskerta gha, ṭa, ḍa, ṇa, pha, śa, ṣa, angka Sunda Kuno yang mirip huruf, titik dan titik dua, uraian tiap suku kata, editor gambar, serta kutipan naskah dan prasasti Sunda Kuno. Tampilannya berwarna abu batu andesit, dengan batu prasasti bertulis aksara Sunda Kuno yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Sunda Kuno';src:url('fonts/Pakuan-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:130%;unicode-range:U+25CC,U+1B80-1BBF,U+1CC0-1CC7,U+11F48-11F4A,U+FE00-FE01}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Sunda Kuno'")
s = s.replace('"Aksara Jawa"', '"Aksara Sunda Kuno"')

# Palet abu batu andesit (batu prasasti) dan lumut
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#e6e9e4,#121615);--g1:light-dark(#b4c0ba,#3a4a46);--g2:light-dark(#c6d0cb,#2f3c39);--g3:light-dark(#d7dfdb,#25312f);--g4:light-dark(#e8eeeb,#1b2423);\n'
       ' --aksen:light-dark(#4a6273,#a8c2d2);\n'
       ' --lempeng-garis:light-dark(#2c3532,#d5ddd9);--lempeng-isi:light-dark(#aab4ad,#4a5551);--kilau:light-dark(#ffffff,#e3ece8);--bulan:light-dark(#f6f8f5,#1c2422);--aksen-ink:light-dark(#ffffff,#0e1418);\n'
       ' --kayu:light-dark(#6f7f4a,#5a6a3a);--tali:light-dark(#8a6a3a,#d2b07a);\n'
       ' --bg:light-dark(#f7f8f7,#0e1211);--card:light-dark(#ffffff,#161c1b);--ink:light-dark(#1f2625,#e9eeec);\n'
       ' --soft:light-dark(#5c6866,#a4b1ae);--line:light-dark(#dfe5e3,#2a3331);--hover:light-dark(#eef2f1,#1d2524);\n'
       ' --aks:light-dark(#1f2625,#eef2f1);')
for a, b in [('#3a2717', '#1f2625'), ('%233a2717', '%231f2625'), ('#8b5a2b', '#4a6273'), ('#e0b787', '#a8c2d2'),
             ('#6e4520', '#2c3532'), ('#f8f1e6', '#f3f6f5')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "lumut: ['#dfe6dc', '#b7c4b0']")
rep("sogan: ['#5a3518', '#26140a']", "andesit: ['#3f4a48', '#161c1b']")
s = s.replace("['#4a6273', 'soga']", "['#4a6273', 'abu batu']").replace("['#1f2625', 'cokelat sogan']", "['#1f2625', 'tinta gelap']")

# ---------------- Hero: batu prasasti bertulis aksara Sunda Kuno ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:276px 690px}\n'
    '.lempeng-svg text{font-family:\'Aksara Sunda Kuno\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-20px;height:190px;width:auto;max-width:none}')

# Tulisan pahatan di batu: pembuka Prasasti Batutulis, nama pembuat, dan nama Allah
BARIS = sk('Wang na pun ini sakakala', 'prebu ratu purane pun', 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala', spasi=False)
BARIS_Y = [330, 394, 458, 522]
BATU = 'M112,690 C92,624 96,520 118,440 C138,356 170,276 228,236 C276,204 344,206 392,240 C440,276 458,356 456,450 C454,540 440,620 424,690 C330,700 210,700 112,690 Z'
pahat = ''.join(
    f'<text x="{284 - k * 2}" y="{y}" text-anchor="middle" font-size="{(22, 22, 21, 20)[k]}" transform="rotate(-2 284 {y})">{BARIS[k]}</text>'
    for k, y in enumerate(BARIS_Y))
retak = '<path d="M140,560 C160,590 150,630 170,668 M398,252 C388,282 404,306 392,334 M236,616 C270,604 300,624 346,612 M300,214 C306,226 300,238 310,246" fill="none" stroke="var(--lempeng-garis)" stroke-width="1.2" opacity=".35"/>'
rumput = ''.join(f'<path d="M{x},700 q{d},-{h} {d * 2},-{h + 12} M{x + 6},700 q-{d},-{h - 6} -{d * 2},-{h + 4}" fill="none" stroke="var(--kayu)" stroke-width="2.2" stroke-linecap="round"/>'
                 for x, d, h in [(70, 6, 30), (128, 5, 22), (440, 6, 34), (506, 5, 24), (380, 4, 18), (190, 4, 16)])
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".6"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="batu-klip"><path d="{BATU}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="360" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,170 C40,156 90,182 160,170 S280,156 340,170"/>
      <path d="M300,610 C360,596 410,624 470,610 S560,598 600,608"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Batu prasasti dari andesit, seperti Prasasti Batutulis di Bogor (1533) yang dibuat Prabu Surawisesa
           untuk mengenang ayahnya, Sri Baduga Maharaja (Prabu Siliwangi). Tulisan pahatannya aksara Sunda Kuno:
           pembuka Prasasti Batutulis "Wang na pun ini sakakala, prebu ratu purane pun" (inilah tanda peringatan
           untuk prabu ratu almarhum), nama pembuat "Mahesa Muhammad Elba", dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <ellipse cx="276" cy="694" rx="236" ry="18" fill="var(--g2)"/>
        <!-- Batu kecil (lingga) dan batu tapak di samping prasasti -->
        <path d="M466,696 L468,618 C468,602 494,602 496,618 L498,696 Z" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round"/>
        <path d="M40,696 C34,672 54,656 80,658 C104,660 116,678 110,696 Z" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round"/>
        <path d="{BATU}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="3" stroke-linejoin="round"/>
        <g clip-path="url(#batu-klip)">
          <path d="M150,296 L420,296 M124,362 L440,362 M116,426 L448,426 M112,490 L452,490 M112,554 L452,554" stroke="var(--lempeng-garis)" stroke-width="1.2" opacity=".25"/>
          {pahat}
          {retak}
          <rect x="80" y="180" width="400" height="540" fill="url(#kilau)" opacity=".9"/>
        </g>
        {rumput}
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: batu prasasti bergoyang dan pahatannya berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik batu: kilau menyapu pahatan")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 2).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -40 + (1 - (1 - p) ** 3) * 620;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Sunda Kuna';")

# Nav dan judul (tautan ganti aksara tetap ke Aksara Sunda baku)
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Sunda Kuno</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#naskah">Naskah</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SAMPURASUN}</span> Sampurasun</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Sunda Kuno</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#naskah">Naskah</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara naskah lontar dan prasasti Kerajaan Sunda. Ketik dalam huruf Latin, aksara Sunda Kuno langsung muncul dengan bentuk naskahnya, lengkap dengan n akhir, k akhir, tra, ro, dan angka kunonya. <a href="#unicode">Belum semuanya ada di Unicode</a>; situs ini memakai kode aksara Sunda.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Sunda Kuna").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Sunda Kuna di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Wang na pun ini sakakala, prebu ratu purané pun.
Aya ma nu pandeuri pakeun heubeul jaya dina buana.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kutipan acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Sunda Kuno yang disalin dari situs ini, atau teks aksara Sunda baku. Huruf tanpa tanda vokal dibaca a.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Sunda Kuno tidak memakai pasangan. Konsonan akhir punya huruf atau tanda sendiri: <b>n</b> → <b>n akhir</b> (<b>Sunda</b> → <span class="aks">{C_SUNDA}</span>), <b>k</b> → <b>k akhir</b> (<b>anak</b> → <span class="aks">{C_ANAK}</span>), <b>m</b> → <b>m akhir</b>, <b>ng r h</b> → panyecek, panglayar, pangwisad. Konsonan lain diberi pamaéh. '
       f'<b>tra</b>, <b>ro</b>, dan <b>jnya</b> punya bentuk khusus: <b>puputra</b> → <span class="aks">{C_PUTRA}</span>. <b>reu</b> dan <b>leu</b> punya huruf sendiri. '
       f'Huruf Sanskerta: <b>kh sy bh gh ph ṭ ḍ ṇ ś ṣ</b>. Angka diapit titik: <b>1533</b> → <span class="aks">{C_TAHUN}</span>. Beri petik untuk memisahkan, misalnya <b>tan\'ta</b>.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Sunda Kuno</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis Sunda Kuno di aplikasi lain?</b> Teks yang disalin memakai kode aksara Sunda. Di perangkat lain tampil sebagai aksara Sunda baku, atau sebagai Sunda Kuno bila font Pakuan dipasang. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Pakuan-Regular.ttf" download>Unduh font Pakuan</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lontar: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Sunda Kuno',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, SWARA, VOKAL, AKHIR, SISIP, SANSKERTA, PAMAEH, REU, LEU, ANGKA, TITIK, TITIK2, BINDU, NAMA_VOKAL, NAMA_SISIP } = window.AksaraSundaKuno;")
s = s.replace("'aksj-'", "'akssk-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Sunda Kuno')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Sunda Kuno';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Sunda Kuno' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'osn-Sund' : 'osn';\n    latin.lang = a === 'maju' ? 'osn' : 'osn-Sund';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Pakuan Pajajaran', 'Kawali', 'Galuh', 'Prabu Siliwangi', 'Sri Baduga Maharaja', 'Galunggung', 'puputra', 'ajnyana', 'sakakala', 'Batutulis'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const DASAR = ['k', 'g', 'ng', 'c', 'j', 'ny', 't', 'd', 'n', 'p', 'b', 'm', 'y', 'r', 'l', 'w', 's', 'h'];
  const NAMA_K = { ng: 'nga', ny: 'nya' };
  $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l], NAMA_K[l] || l + 'a', '')).join('')
    + ['a', 'i', 'u', 'é', 'o', 'e', 'eu'].map(v => tile(SWARA[v], v, 'huruf vokal', v)).join('');
  $('g-khusus').innerHTML = [
    [KONS.n + PAMAEH, 'n', 'n akhir', 'an'], [AKHIR.k, 'k', 'k akhir', 'ak'], [AKHIR.m, 'm', 'm akhir', 'am'],
    [KONS.j + '\u1BAB' + KONS.ny, 'jnya', 'ja berkait', 'jnya'], [KONS.t + SISIP.r, 'tra', 'ta + panyakra', 'tra'],
    [KONS.r + VOKAL.o, 'ro', 'ra + panolong', 'ro'], [REU, 'reu', 'huruf kuno', 'reu'], [LEU, 'leu', 'huruf kuno', 'leu']
  ].map(([a, l, n, x]) => tile(a, l, n, x)).join('');
  $('g-serapan').innerHTML = ['kh', 'gh', 'ṭ', 'ḍ', 'ṇ', 'ph', 'bh', 'ś', 'ṣ', 'sy'].map(l => tile(KONS[l], SANSKERTA[l], '', SANSKERTA[l])).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'é', 'o', 'e', 'eu'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/ \(.*\)/, ''))).join('')
    + ['y', 'r', 'l', 'm', 'w'].map(c => tile(KONS.k + SISIP[c], 'k' + c + 'a', NAMA_SISIP[c].replace(/ \(.*\)/, ''))).join('');
  $('g-akhir').innerHTML = tile(KONS.k + AKHIR.ng, 'kang', 'panyecek') + tile(KONS.k + AKHIR.r, 'kar', 'panglayar') + tile(KONS.k + AKHIR.h, 'kah', 'pangwisad')
    + tile(KONS.p + PAMAEH, 'p', 'pamaéh') + tile(TITIK, ',', 'titik') + tile(TITIK2, '.', 'titik dua')
    // Bindu dan avagraha tidak punya ejaan Latin: kartunya menyisipkan tandanya apa adanya
    + [['surya', 'bindu surya'], ['panglong', 'bindu panglong'], ['purnama', 'bindu purnama'], ['cakra', 'bindu cakra']].map(([k, n]) => tile(BINDU[k], '§', n, BINDU[k])).join('')
    + [['\u1CC4', 'bindu leu satanga'], ['\u1CC5', 'bindu ka satanga'], ['\u1CC6', 'bindu da satanga'], ['\u1CC7', 'bindu ba satanga'], ['\u1BBA', 'avagraha']].map(([a, n]) => tile(a, a === '\u1BBA' ? "'" : '§', n, a)).join('');
  $('g-angka').innerHTML = [...ANGKA].map((a, i) => tile(a, String(i), ({ 1: 'seperti ga', 3: 'seperti o', 6: 'seperti u', 7: 'seperti la', 8: 'seperti ca', 9: 'seperti da' })[i] || '', String(i))).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin dengan kode aksara Sunda. Pasang font Pakuan agar tampil sebagai Sunda Kuno, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Naskah dan prasasti Sunda Kuno (pengganti paribasan) ----------------
NASKAH_DATA = [
    {'l': 'Wang na pun ini sakakala, prebu ratu purané pun',
     'a': 'Inilah tanda peringatan untuk prabu ratu almarhum. Kalimat pembuka Prasasti Batutulis di Bogor (1533), dibuat Prabu Surawisesa untuk mengenang ayahnya, Sri Baduga Maharaja, raja Sunda di Pakuan Pajajaran.',
     's': 'Prasasti Batutulis'},
    {'l': 'Aya ma nu pandeuri pakeun heubeul jaya dina buana',
     'a': 'Bagi yang datang kemudian, berbuatlah kebaikan agar lama jaya di dunia. Bagian akhir Prasasti Kawali I di Astana Gede, Ciamis, peninggalan Prabu Niskala Wastu Kancana.',
     's': 'Prasasti Kawali'},
    {'l': 'Hana nguni hana mangké, tan hana nguni tan hana mangké',
     'a': 'Ada dahulu ada sekarang, tidak ada dahulu tidak ada sekarang: masa kini lahir dari masa lalu. Dari naskah Amanat Galunggung, nasihat Rakeyan Darmasiksa.',
     's': 'Amanat Galunggung'},
    {'l': "Jaga rang héés tamba tunduh, nginum twak tamba hanaang, nyatu tamba ponyo",
     'a': 'Tidurlah sekadar pengusir kantuk, minumlah sekadar pengusir haus, makanlah sekadar pengusir lapar: jangan berlebihan. Dari naskah Sanghyang Siksa Kandang Karesian (1518).',
     's': 'Siksa Kandang Karesian'},
    {'l': 'Pakuan Pajajaran',
     'a': 'Ibu kota Kerajaan Sunda di sekitar Bogor sekarang. Nama font Pakuan di situs ini diambil dari nama kota ini.',
     's': 'Kerajaan Sunda'},
    {'l': 'Sri Baduga Maharaja',
     'a': 'Raja Sunda di Pakuan Pajajaran (1482–1521) yang dikenang dalam Prasasti Batutulis, dikenal dalam cerita rakyat sebagai Prabu Siliwangi.',
     's': 'Raja Sunda'},
]
for k in NASKAH_DATA:
    k['x'] = sk(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="osn">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(NASKAH_DATA))
NASKAH_HTML = f'''<section class="kt" id="naskah"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{NASKAH_A}</span> Naskah dan prasasti</p>
    <h2>Kutipan Sunda Kuno</h2>
    <p class="isi">Kalimat dari prasasti dan naskah lontar Kerajaan Sunda, ditulis kembali dengan aksara Sunda Kuno. Ejaannya disesuaikan dengan ejaan Latin sekarang. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', NASKAH_HTML)

NASKAH_CSS = '''
/* Kutipan Sunda Kuno */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.9;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', NASKAH_CSS + '\n/* Arah & uraian */')

NASKAH_JS = '''<script>
{
  // Kutipan Sunda Kuno: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraSundaKuno;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kutipan acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in NASKAH_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', NASKAH_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda Sunda Kuno</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf mengikuti tabel perbandingan Sunda Kuno dan Sunda baku dalam dokumen Unicode L2/26-195 dan L2/26-033. Kodenya kode Unicode Sunda.</p>
  </div>
  <h3>Aksara ngalagena dan swara <span class="aks" aria-hidden="true">{HURUF_A}</span><small>18 huruf dasar yang berbunyi a, dan 7 huruf vokal</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf khas Sunda Kuno <span class="aks" aria-hidden="true">{KHUSUS_A}</span><small>huruf mati berkait bawah, tra, ro, reu, dan leu</small></h3>
  <div class="grid" id="g-khusus"></div>
  <h3>Huruf Sanskerta<small>untuk kata dari bahasa Sanskerta dan Jawa Kuno</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Rarangkén <span class="aks" aria-hidden="true">{TANDA_A}</span><small>tanda vokal dan tanda sisipan -ya-, -ra-, -la-, -ma-, -wa-</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda akhir dan tanda baca <span class="aks" aria-hidden="true">{AKHIR_A}</span><small>panyecek, panglayar, pangwisad, pamaéh, titik, dan bindu</small></h3>
  <div class="grid" id="g-akhir"></div>
  <h3>Angka <span class="aks" aria-hidden="true">{ANGKA_A}</span><small>banyak yang mirip huruf, jadi angka diapit titik</small></h3>
  <div class="grid" id="g-angka"></div>
</div></section>'''.replace('id="g-ngimbang"', 'id="g-serapan"')
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: F. M. Nasrullah, <a href="https://www.unicode.org/L2/L2026/26195-old-sundanese-additions.pdf">Proposal to encode Old Sundanese additions</a> (L2/26-195, 2026) dan '
               '<a href="https://www.unicode.org/L2/L2026/26033-unencoded-characters-old-sundanese.pdf">On Unencoded Characters for Old Sundanese</a> (L2/26-033); '
               'I. Nurwansah, <a href="https://www.unicode.org/L2/L2021/21221-three-sundanese-chars.pdf">Wrong Identities of Three Historical Sundanese Characters</a> (L2/21-221); '
               'A. Gunawan dan A. Griffiths, <i>Old Sundanese Inscriptions: Renewing the Philological Approach</i> (Archipel 101, 2021); '
               'R. Sopian, <i>Old Sundanese Script in Kabuyutan Ciburuy Manuscripts</i> (2020).')
FAQ = [
    ('Apa itu aksara Sunda Kuno?',
     'Aksara Sunda Kuno (Sunda Kuna) adalah aksara yang dipakai di tatar Sunda kira-kira dari abad ke-14 sampai ke-18 untuk menulis bahasa Sunda Kuno, dan kadang bahasa Jawa Kuno dan Sanskerta. Aksara ini turun dari aksara Kawi dan dipahat di prasasti seperti Prasasti Kawali dan Prasasti Batutulis, atau digores di naskah daun lontar dan ditulis dengan tinta di daun gebang, seperti Sanghyang Siksa Kandang Karesian. Aksara Sunda baku yang diajarkan sekarang adalah hasil penyusunan ulang aksara ini pada akhir abad ke-20.',
     'Aksara Sunda Kuno (<i>Sunda Kuna</i>) adalah aksara yang dipakai di tatar Sunda kira-kira dari abad ke-14 sampai ke-18 untuk menulis bahasa Sunda Kuno, dan kadang bahasa Jawa Kuno dan Sanskerta. Aksara ini turun dari aksara <a href="../kawi/">Kawi</a> dan dipahat di prasasti seperti Prasasti Kawali dan Prasasti Batutulis, atau digores di naskah daun lontar dan ditulis dengan tinta di daun gebang, seperti <i>Sanghyang Siksa Kandang Karesian</i>. <a href="../sunda/">Aksara Sunda baku</a> yang diajarkan sekarang adalah hasil penyusunan ulang aksara ini pada akhir abad ke-20.'),
    ('Apa bedanya dengan aksara Sunda baku?',
     'Bentuk hurufnya lebih miring dan bersudut, seperti goresan pisau pangot di daun lontar, dan beberapa huruf vokal berbeda jauh. Angkanya mirip huruf (1 seperti ga, 6 seperti u, 9 seperti da), jadi angka diapit titik. Sunda Kuno juga punya huruf yang tidak dipakai lagi dalam aksara Sunda baku: n akhir dan k akhir berupa huruf na dan ka dengan kait di bawah, m akhir, jnya, tra, ro, reu, leu, dan huruf Sanskerta. Sunda Kuno tidak memakai pasangan; konsonan mati diberi pamaéh.',
     f'Bentuk hurufnya lebih miring dan bersudut, seperti goresan pisau pangot di daun lontar, dan beberapa huruf vokal berbeda jauh. Angkanya mirip huruf (1 seperti ga, 6 seperti u, 9 seperti da), jadi angka diapit titik: <i>1533</i> {A_(C_TAHUN)}. Sunda Kuno juga punya huruf yang tidak dipakai lagi dalam aksara Sunda baku: <b>n akhir</b> dan <b>k akhir</b> berupa huruf na dan ka dengan kait di bawah (<i>lain</i> {A_(C_LAIN)}, <i>anak</i> {A_(C_ANAK)}), <b>m akhir</b> (<i>ambek</i> {A_(C_AMBEK)}), <b>jnya</b> (<i>ajnya</i> {A_(C_AJNYA)}), <b>tra</b> (<i>puputra</i> {A_(C_PUTRA)}), <b>ro</b> (<i>roma</i> {A_(C_ROMA)}), <b>reu</b>, <b>leu</b> (<i>leumpang</i> {A_(C_LEUMPANG)}), dan huruf Sanskerta. Sunda Kuno tidak memakai pasangan; konsonan mati diberi pamaéh.'),
    ('Apakah aksara Sunda Kuno sudah ada di Unicode?',
     'Sebagian. Unicode adalah standar huruf komputer. Huruf Sunda Kuno memakai kode yang sama dengan aksara Sunda baku, hanya bentuknya yang berbeda, dan beberapa huruf kuno seperti k akhir, m akhir, reu, leu, dan bindu sudah ada. Huruf lain baru diusulkan (L2/26-195, 2026): jnya, tra, ro, dan n akhir. Situs ini menuliskan huruf usulan itu dengan urutan kode yang sudah ada: n akhir = na + pamaéh, jnya = ja + virama + nya, tra = ta + panyakra, ro = ra + panolong. Font Pakuan menampilkan urutan itu dengan bentuk Sunda Kuno, dan di tempat lain teksnya tetap terbaca benar dengan font Sunda biasa. Huruf Sanskerta yang belum diusulkan memakai huruf dasar ditambah pemilih variasi (variation selector).',
     'Sebagian. Unicode adalah standar huruf komputer. Huruf Sunda Kuno memakai kode yang sama dengan aksara Sunda baku, hanya bentuknya yang berbeda, dan beberapa huruf kuno seperti k akhir, m akhir, reu, leu, dan bindu sudah ada. Huruf lain baru <b>diusulkan</b> (L2/26-195, 2026): jnya, tra, ro, dan n akhir. Situs ini menuliskan huruf usulan itu dengan <b>urutan kode yang sudah ada</b>: n akhir = na + pamaéh, jnya = ja + virama + nya, tra = ta + panyakra, ro = ra + panolong. Font <b>Pakuan</b> menampilkan urutan itu dengan bentuk Sunda Kuno, dan di tempat lain teksnya tetap terbaca benar dengan font Sunda biasa. Huruf Sanskerta yang belum diusulkan (gha, ṭa, ḍa, ṇa, pha, śa, ṣa) memakai huruf dasar ditambah pemilih variasi (<i>variation selector</i>). Untuk dibagikan dengan bentuk Sunda Kuno, jadikan gambar dengan <a href="#gambar">editor gambar</a>, atau <a href="fonts/Pakuan-Regular.ttf" download>unduh font Pakuan</a>.<br><small>' + SUMBER_HTML + '</small>'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Sunda Kuno?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Sunda Kuno langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya sun pada Sunda = sa + panyuku + huruf n akhir. Untuk arah sebaliknya, pilih Aksara → Latin. Huruf Sanskerta bisa diketik dengan tanda diakritik, misalnya ṭ, ḍ, ṇ, ś, ṣ, atau gh dan ph.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Sunda Kuno langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>sun</i> pada <i>Sunda</i> {A_(C_SUNDA)} = sa + panyuku + huruf n akhir. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>. Huruf Sanskerta bisa diketik dengan tanda diakritik, misalnya ṭ, ḍ, ṇ, ś, ṣ, atau gh dan ph: <i>ghana</i> {A_(C_GHA)}.'),
    ('Apa itu sistem garis bawah?',
     'Dalam naskah Sunda Kuno, huruf ka, na, dan ja yang diberi kait atau garis di bawahnya berubah fungsi: ka menjadi k akhir, na menjadi n akhir, dan ja menjadi jnya. Sopian (2020) menyebutnya sistem garis bawah, ditemukan antara lain di naskah Kabuyutan Ciburuy. Contohnya anak, lain, dan ajnya.',
     f'Dalam naskah Sunda Kuno, huruf <b>ka</b>, <b>na</b>, dan <b>ja</b> yang diberi kait atau garis di bawahnya berubah fungsi: ka menjadi <b>k akhir</b>, na menjadi <b>n akhir</b>, dan ja menjadi <b>jnya</b>. Sopian (2020) menyebutnya sistem garis bawah, ditemukan antara lain di naskah Kabuyutan Ciburuy. Contohnya <i>anak</i> {A_(C_ANAK)}, <i>lain</i> {A_(C_LAIN)}, dan <i>ajnya</i> {A_(C_AJNYA)}.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Pakuan digambar oleh Mahesa Muhammad Elba dengan goresan bersudut lalu dimiringkan, mengikuti tabel perbandingan Sunda Kuno dan Sunda baku dalam dokumen Unicode L2/26-195 dan tabel huruf L2/26-033 (Nasrullah), yang bersumber dari naskah dan kajian Nurwansah, Sopian, serta Gunawan dan Griffiths. Bentuk huruf berbeda antarnaskah dan antarzaman, jadi bentuk di sini adalah salah satu versi. Nama font diambil dari Pakuan Pajajaran, ibu kota Kerajaan Sunda. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Pakuan</b> digambar oleh Mahesa Muhammad Elba dengan goresan bersudut lalu dimiringkan, mengikuti tabel perbandingan Sunda Kuno dan Sunda baku dalam dokumen Unicode L2/26-195 dan tabel huruf L2/26-033 (Nasrullah), yang bersumber dari naskah dan kajian Nurwansah, Sopian, serta Gunawan dan Griffiths. Bentuk huruf berbeda antarnaskah dan antarzaman, jadi bentuk di sini adalah salah satu versi. Nama font diambil dari Pakuan Pajajaran, ibu kota Kerajaan Sunda. Font ini berlisensi SIL Open Font License 1.1.'),
    ('Apakah alih aksara Sunda Kuno ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Sunda Kuno ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, Bima, Kanayatn, Bilang-bilang, dan Satera Jontal, serta font Sunda Pasangan, Tambo Alam, Yupa, Tanjung Tanah, Sangaji Kai, Adil Talino, Elong Maliung, Lawas, dan Pakuan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="unicode"' if i == 2 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../bima/">Bima</a>, <a href="../kanayatn/">Kanayatn</a>, <a href="../bilang/">Bilang-bilang</a>, dan <a href="../sumbawa/">Satera Jontal</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Sunda Kuno</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#unicode') document.getElementById('unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#unicode"]')) document.getElementById('unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/sunda-kuno/'; node['image'] = 'https://aksara.terus.in/sunda-kuno/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/sunda-kuno/#aplikasi'; node['name'] = 'Alih Aksara Sunda Kuno'
        node['url'] = 'https://aksara.terus.in/sunda-kuno/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/sunda-kuno/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Sunda Kuno', 'Alih aksara Sunda Kuno ke Latin', 'Huruf n akhir, k akhir, m akhir, jnya, tra, ro, reu, leu',
                               'Huruf Sanskerta gha, ṭa, ḍa, ṇa, pha, śa, ṣa', 'Angka Sunda Kuno', 'Uraian tiap suku kata', 'Editor gambar aksara Sunda Kuno', 'Kutipan prasasti dan naskah Sunda Kuno', 'Font Pakuan']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/sunda-kuno/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{HATUR}<small>Hatur nuhun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Sunda Kuno di halaman ini ditampilkan dengan font <a href="fonts/Pakuan-Regular.ttf" download>Pakuan</a> (SIL Open Font License 1.1) dengan kode Unicode Sunda.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../sunda/">Sunda</a>, <a href="../kawi/">Kawi</a>, <a href="../jawa/">Jawa</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../bima/">Bima</a>, <a href="../kanayatn/">Kanayatn</a>, <a href="../bilang/">Bilang-bilang</a>, <a href="../sumbawa/">Satera Jontal</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Pakuan © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Sunda%20Kuno%20dengan%20bentuk%20naskahnya')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fsunda-kuno%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraSundaKuno')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Di WhatsApp atau Instagram, teks yang disalin tampil sebagai aksara Sunda baku atau kotak-kotak. Agar tetap berbentuk Sunda Kuno,')
rep('Agar tetap berbentuk Sunda Kuno, Jadikan gambar saja:', 'Agar tetap berbentuk Sunda Kuno, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraSundaKuno.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Sampurasun', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Pakuan Pajajaran',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Hana nguni\\nhana mangké', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ᮊᮌᮍᮎᮏᮑᮒᮓᮔᮕᮘᮙᮚᮛᮜᮝᮞᮠᮃᮄᮅᮇ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Sunda Kuno di aksara.terus.in/sunda-kuno';")
rep("document.fonts.load('400 100px \"Aksara Sunda Kuno\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Sunda Kuno\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Sunda Kuno\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Sunda Kuno\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Sunda Kuno').replace('alih aksara Jawa ini', 'alih aksara Sunda Kuno ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/sunda-kuno')
s = s.replace('aksara Jawa', 'aksara Sunda Kuno').replace('Aksara Jawa', 'Aksara Sunda Kuno')
s = s.replace('aksara Sunda Kuno <a href="../jawa/">', 'aksara <a href="../jawa/">')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: konsonan bertanda pamaéh atau virama menempel ke suku kata sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /[\\u1BAA\\u1BAB]/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian naskah */')
sisa = re.findall('[ꦀ-꧎꧐-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'sundakuno', '#1f2625')
rep('.lead{', '.lead a{color:var(--aksen)}\n.lead{')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = s.replace('/sunda-kuno/og.png"', '/sunda-kuno/og.png?v=2"')   # og.png dibuat ulang dengan Pakuan 0.2
# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik huruf untuk menambahkannya ke kotak Latin.</p>', 'Klik huruf untuk menambahkannya ke kotak Latin.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">5 pelajaran aksara Sunda Kuno</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
