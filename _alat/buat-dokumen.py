# Bangun ~/alih-aksara-sunda-kuno/dokumen/index.html dari halaman Dokumen Kawi
# Aksara Sunda Kuno ditulis dengan kode Unicode Sunda dan ditampilkan dengan font Pakuan
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Sunda Kuno: Tulis dalam Latin, Jadi Aksara Sunda Kuna, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Sunda Kuno langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis dengan bentuk naskah lontar, lengkap dengan n akhir, k akhir, tra, ro, dan angka Sunda Kuno. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#e6e9e4" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#121615" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/Pakuan-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Sunda Kuno';src:url('../fonts/Pakuan-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:130%;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1B80-1BBF,U+1CC0-1CC7,U+11F48-11F4A,U+FE00-FE01}")
# Palet abu batu andesit dari halaman alih aksara Sunda Kuno
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#e6e9e4,#121615);--g1:light-dark(#b4c0ba,#3a4a46);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#4a6273,#a8c2d2);--aksen-ink:light-dark(#ffffff,#0e1418);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f7f8f7,#0e1211);--card:light-dark(#ffffff,#161c1b);--ink:light-dark(#1f2625,#e9eeec);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#5c6866,#a4b1ae);--line:light-dark(#dfe5e3,#2a3331);--hover:light-dark(#eef2f1,#1d2524);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#1f2625,#eef2f1);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#e6ebe9,#080b0a);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#1f2625').replace('#c98a66', '#6f8a9c').replace('#d9bba8', '#c3cfd6').replace('#f6ede6', '#eef2f1').replace('#55443a', '#3f4c50')
# Glif Pakuan: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.3;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.3;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">ᮊ</span><h1>Dokumen aksara Sunda Kuno</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Seperti naskah lontar: kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (tanda e)" aria-label="Sisipkan é">é</button>'
       '</div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>n</b>, <b>k</b>, <b>m</b> akhir punya huruf sendiri, konsonan lain diberi pamaéh. <b>tra</b>, <b>ro</b>, <b>jnya</b>, <b>reu</b>, <b>leu</b> punya bentuk khusus. Huruf Sanskerta: ṭ ḍ ṇ ś ṣ, gh, ph, kh, bh. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Prasasti Kawali"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Sunda Kuno di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Konsonan akhir <b>n</b>, <b>k</b>, dan <b>m</b> punya huruf sendiri: <i>Sunda</i> → <span class="aks" data-aks="Sunda"></span>, <i>anak</i> → <span class="aks" data-aks="anak"></span>. <b>ng</b>, <b>r</b>, <b>h</b> memakai panyecek, panglayar, dan pangwisad; konsonan lain diberi pamaéh.</li>
      <li><b>tra</b>, <b>ro</b>, dan <b>jnya</b> otomatis berbentuk khusus: <i>puputra</i> → <span class="aks" data-aks="puputra"></span>. Suku kata <b>reu</b> dan <b>leu</b> memakai huruf sendiri.</li>
      <li>Huruf Sanskerta bisa diketik dengan diakritik: ṭ, ḍ, ṇ, ś, ṣ, atau gh, ph, kh, bh. Angka diapit titik: <i>1533</i> → <span class="aks" data-aks="1533"></span>. Beri petik untuk memisahkan, misalnya <i>tan'ta</i>.</li>
      <li>Bawaannya ditulis <b>berspasi</b> agar mudah dibaca. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung seperti naskah lontar.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Unicode Sunda. Di Word, pasang font <a href="../fonts/Pakuan-Regular.ttf" download>Pakuan</a> agar tampil sebagai Sunda Kuno; dengan font Sunda lain, teksnya tampil sebagai aksara Sunda baku. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya otomatis ditulis dengan angka Sunda Kuno yang diapit titik, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraSundaKuno;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // tanpa memisahkan konsonan bertanda pemati dari suku kata di depannya
  const putus = t => t.replace(/(?<=[^\\s\\u1BAB])(?=\\p{Lo})(?![\\u1BAA\\u1BAB])/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Sanghyang Siksa Kandang Karesian' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Jaga rang héés tamba tunduh, nginum twak tamba hanaang, nyatu tamba ponyo.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Sunda Kuno. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1518.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin (kode Sunda). Di Word, pakai font Pakuan agar tampil sebagai Sunda Kuno.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraSundaKuno;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'osn-Sund';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Sunda Kuno'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Sunda Kuno')
s = s.replace('Alih aksara Kawi', 'Alih aksara Sunda Kuno').replace('aksara Kawi', 'aksara Sunda Kuno').replace('Aksara Kawi', 'Aksara Sunda Kuno')
s = s.replace('/kawi/', '/sunda-kuno/').replace('aksara-kawi', 'aksara-sunda-kuno').replace('dokumen-kawi', 'dokumen-sunda-kuno')
s = s.replace('kaw-Kawi', 'osn-Sund').replace('kaw-Latn', 'osn-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "osn"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
