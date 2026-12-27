# Membuat font "Pakuan": aksara Sunda Kuno pada kode Unicode Sunda (U+1B80–U+1BBF, U+1CC0–U+1CC7).
# Menurut Nasrullah (2026, L2/26-195 "Proposal to encode Old Sundanese additions") Sunda Kuno memakai kode yang
# sama dengan aksara Sunda baku, hanya bentuknya yang berbeda (lebih miring dan bersudut), dan ada beberapa huruf
# yang belum masuk Unicode. Font ini menampilkan semua huruf dengan bentuk Sunda Kuno:
#   - huruf, angka, dan tanda memakai kode Sunda-nya. Angka Sunda Kuno mirip huruf: 1 = ga, 3 = o, 6 = u,
#     7 = la, 8 = ca, 9 = da;
#   - huruf yang diusulkan L2/26-195 dibentuk dengan ligatur dari urutan kode yang sudah ada, sehingga di tempat
#     lain tetap terbaca benar:
#       na + pamaéh = n akhir   ka + pamaéh = k akhir   ja + virama + nya = jnya   ("sistem garis bawah")
#       ta + panyakra = tra     ra + panolong = ro
#   - huruf Sanskerta yang belum diusulkan memakai huruf dasar + pemilih variasi (cmap format 14):
#       ga+FE00 = gha  ta+FE00 = ṭa  da+FE00 = ḍa  na+FE00 = ṇa  pa+FE00 = pha  sa+FE00 = śa  sa+FE01 = ṣa
#   - tanda baca titik dan titik dua memakai KAWI PUNCTUATION DOT/DOUBLE DOT (U+11F49, U+11F4A), sesuai usulan
#     L2/26-195 agar kedua kode itu juga dipakai aksara Sunda. Angka diapit titik: ᳀ ,4, .
# Bentuk huruf mengikuti tabel perbandingan Sunda Kuno dan Sunda baku di L2/26-195 dan tabel huruf L2/26-033,
# digambar ulang dengan goresan bersudut, lalu dimiringkan seperti tulisan pada lontar dan gebang.
# Nama font dari Pakuan Pajajaran, ibu kota Kerajaan Sunda.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, psMat, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 40
H = 300                 # tinggi badan huruf
SISI = 34
MIRING = math.tan(math.radians(14))
SX = 1.5                # bentuk huruf dilebarkan sebelum digores, agar tebal goresan tetap

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Pakuan-Regular', 'Pakuan', 'Pakuan Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.2'
f.em = 1000
f.ascent, f.descent = 850, 250
f.os2_winascent, f.os2_windescent = 1000, 420
f.hhea_ascent, f.hhea_descent = 1000, -420
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 850, -250, 0
SKRIP = (('DFLT', ('dflt',)), ('sund', ('dflt',)), ('kawi', ('dflt',)))


def C(x1, y1, x2, y2, x, y):
    return ('c', x1, y1, x2, y2, x, y)


def lapis_dari(jalur, tebal=TEBAL, titik_=(), tutup=()):
    lapis = fontforge.layer()
    for k, gores in enumerate(jalur):
        c = fontforge.contour()
        c.moveTo(gores[0][0] * SX, gores[0][1])
        for t in gores[1:]:
            if t[0] == 'c': c.cubicTo((t[1] * SX, t[2]), (t[3] * SX, t[4]), (t[5] * SX, t[6]))
            else: c.lineTo(t[0] * SX, t[1])
        if k in tutup: c.closed = True
        lapis += c
    if jalur:
        lapis = lapis.stroke('circular', tebal, 'butt', 'miterclip', joinlimit=2.2)
    for x, y, r in titik_:
        x *= SX
        k = r * 0.5523
        c = fontforge.contour()
        c.moveTo(x, y + r)
        c.cubicTo((x + k, y + r), (x + r, y + k), (x + r, y)); c.cubicTo((x + r, y - k), (x + k, y - r), (x, y - r))
        c.cubicTo((x - k, y - r), (x - r, y - k), (x - r, y)); c.cubicTo((x - r, y + k), (x - k, y + r), (x, y + r))
        c.closed = True
        lapis += c
    return lapis


def gambar(g, jalur, tebal=TEBAL, titik_=(), tutup=()):
    g.layers['Fore'] = g.layers['Fore'] + lapis_dari(jalur, tebal, titik_, tutup)
    g.removeOverlap()


def geser(jalur, dx=0, dy=0):
    return [[(t[0], t[1] + dx, t[2] + dy, t[3] + dx, t[4] + dy, t[5] + dx, t[6] + dy) if t[0] == 'c' else (t[0] + dx, t[1] + dy) for t in g] for g in jalur]


# ---------------- Bentuk huruf (tegak; dimiringkan sesudahnya) ----------------
Z = [(0, H), (82, H), (0, 0), (90, 0)]                         # bentuk Z, dasar ga, nga, a
N = [(0, 0), (0, H), (52, H), (118, 40), (118, H)]             # bentuk N bertopi, dasar ba, nya, i
KAIT = [[(60, -40), C(110, -40, 118, -80, 92, -104), (92, -150)]]   # kait di bawah: tanda huruf mati (garis bawah)
def tujuh(x, y=0, lebar=82, tinggi=H, miring=30):
    return [(x, y + tinggi), (x + lebar, y + tinggi), (x + lebar - miring, y)]

KA = [tujuh(0), tujuh(110), [(0, H + 62), (196, H + 62)]]
GA = [Z, [(118, 208), C(150, 252, 206, 248, 204, 196), (176, 0)]]
NGA = [Z, [(116, 212), C(176, 220, 196, 156, 158, 118)], [(124, 168), C(170, 150, 184, 90, 176, 0)]]
CA = [[(78, 200), (32, 74), C(12, 18, -26, -6, -24, 36), C(-22, 74, 22, 72, 44, 40), (70, 0), (124, 0), (166, H)]]
DA_ = [(122, H), (0, H), (0, 0), (60, 0), (92, 120), (138, 0)]
DA = [DA_]
JA = [DA_, [(52, 200), C(92, 236, 140, 210, 134, 150)]]
NA = [[(6, H + 40), (128, H + 40)], [(116, 236), (118, 40), C(118, -6, 148, -4, 158, 20)],
      [(116, 150), C(66, 214, -6, 176, 0, 100), C(6, 22, 76, 6, 116, 62)]]
# N berongga (garis rangkap) seperti tabel L2/26-195 hlm. 8: dasar ba, nya, dan vokal i. Digores lebih tipis
# (TEBAL_RONGGA) dan konturnya tertutup, jadi rongga di dalam batang N tetap terbuka.
TEBAL_RONGGA = 30
NB = [(0, 0), (0, H), (70, H), (138, 110), (138, H), (186, H), (186, 0), (118, 0), (48, 190), (48, 0)]
# nya: N berongga disambung palang atas ke satu batang tebal (dua goresan rapat yang menyatu)
NYA = [NB, [(186, H), (262, H)], [(226, H), (226, 0)], [(248, H), (248, 0)]]
TA = [[(0, 186), (66, 186), (0, 0), (74, 0)], [(104, H), (104, 0)], [(104, 172), C(126, 224, 190, 222, 186, 160), (176, 40)]]
PA = [[(0, H), (82, H), (0, 0), (104, 0), (128, H)]]
BA = [NB]
MA = [tujuh(0, lebar=150, miring=48), [(0, 160), (62, 160)], [(0, 6), (66, 6)]]
YA = [[(0, 200), (60, 200), (0, 0), (66, 0)], [(92, 0), (92, H), (172, 0), (172, H)]]
RA = [[(0, H), (126, H)], [(4, 218), (110, 218), (62, 0)], [(12, 176), (44, 100)]]
LA = [[(10, -44), C(-26, 70, -10, 240, 58, H), (96, H), (96, 0), (196, 0), (196, H)]]
WA = [[(130, H), (0, H), (0, 0), (104, 0), (104, 168), (36, 168)]]
# sa: dua bentuk berdampingan. Masing-masing segitiga berongga di atas (garis atas, lalu turun ke sudut kiri di
# tengah) dengan kaki yang turun miring ke kanan bawah, seperti "7" yang ditekuk ke kiri.
SA_SEGI = [(0, H), (92, H), (16, 128)]
SA_KAKI = [(16, 128), (70, 0)]
SA = [SA_SEGI, geser([SA_SEGI], 118)[0], SA_KAKI, geser([SA_KAKI], 118)[0]]
HA = [[(0, H), (72, H), (0, 0), (92, 0), (92, H)], tujuh(116, lebar=80)]

# Huruf vokal
A_ = [[(8, H), (92, H), (0, 118), (78, 118), (44, -96), (12, 26)], [(116, H), (184, H), (146, 196)]]
# i: N berongga dengan dua garis pendek di bawah (=). Jaraknya dibuat cukup lebar agar tidak menyatu setelah dimiringkan.
I_ = [NB, [(20, -62), (104, -62)], [(20, -128), (104, -128)]]
U_ = [[(4, H + 46), (78, H + 46)], [(6, H), (80, H), (0, 0), (62, 0), (100, 128), (156, 0)]]
E_ = [[(62, 214), C(56, 296, 160, 316, 158, 244), C(156, 190, 92, 186, 66, 214), (0, 76), (78, 76), (42, -86), (12, 20)]]
O_ATAS = [(0, 104), (0, H + 30), (52, H + 30), (116, 140), (116, H + 30), (196, H + 30)]
O_ = [O_ATAS + [(134, 0), (196, 0), (228, 100), (270, 0)]]
ANGKA2 = [O_ATAS + [(124, -96)]]
EMPAT = RA + [[(52, -54), (38, -118)]]

# Ligatur dan huruf yang belum ada di Unicode
TRA = [[(96, 26), (0, 26), (0, H), (36, H), (118, 120)], [(118, 120), C(152, 214, 246, 214, 238, 140), C(232, 80, 160, 70, 136, 110)]]
RO = [[(0, 40), (0, H), (52, H), (116, 100), (116, H), (196, H), (134, 0)]]
GHA = [[(0, 0), (0, H)], [(64, 0), (64, H), (162, H), (130, 0)]]
DDA = [[(122, H), (0, H), (0, 0), (60, 0), (86, 104)], [(52, 204), (122, 204), (92, 84)]]
NNA = [[(0, 0), (0, H)], [(54, H), (54, 0), (126, 0), (126, H), (200, H), (164, 0)]]
PHA = [tujuh(0, lebar=80), tujuh(102, lebar=80), [(150, H), C(150, 236, 212, 228, 216, 268)]]
SHA = [[(0, 0), (0, H), (150, H), (118, 0)], [(36, 254), C(84, 254, 96, 196, 62, 170)]]
SSA = [[(0, H), (0, 0), (112, 0), (142, H)], [(36, 254), C(84, 254, 96, 196, 62, 170)]]

# angka 0: lingkaran besar setinggi badan huruf dan tetap bulat (tidak ikut dimiringkan atau dilebarkan),
# jadi titik-titiknya dibalik dulu dari kemiringan dan SX
def _tegak(x, y): return ((x - y * MIRING) / SX, y)
def _lingkar(cx, cy, r):
    k = r * 0.5523
    titik = [(cx + r, cy), (cx + r, cy + k), (cx + k, cy + r), (cx, cy + r), (cx - k, cy + r), (cx - r, cy + k), (cx - r, cy),
             (cx - r, cy - k), (cx - k, cy - r), (cx, cy - r), (cx + k, cy - r), (cx + r, cy - k), (cx + r, cy)]
    t = [_tegak(*p) for p in titik]
    return [t[0]] + [C(*t[i], *t[i + 1], *t[i + 2]) for i in (1, 4, 7, 10)]
NOL = [_lingkar(150, 140, 132)]
# glif yang memakai N berongga: kontur pertama tertutup, goresan tipis
RONGGA = {'ba': (TEBAL_RONGGA, (0,)), 'nya': (TEBAL_RONGGA, (0,)), 'i': (TEBAL_RONGGA, (0,)),
          'sa': (34, (0, 1)), 'sya': (34, (0, 1)), 'xa': (34, (0, 1))}

KONS = {
    # nama: (kode, variasi, jalur)
    'ka': (0x1B8A, None, KA), 'ga': (0x1B8C, None, GA), 'nga': (0x1B8D, None, NGA), 'ca': (0x1B8E, None, CA),
    'ja': (0x1B8F, None, JA), 'nya': (0x1B91, None, NYA), 'ta': (0x1B92, None, TA), 'da': (0x1B93, None, DA),
    'na': (0x1B94, None, NA), 'pa': (0x1B95, None, PA), 'ba': (0x1B98, None, BA), 'ma': (0x1B99, None, MA),
    'ya': (0x1B9A, None, YA), 'ra': (0x1B9B, None, RA), 'la': (0x1B9C, None, LA), 'wa': (0x1B9D, None, WA),
    'sa': (0x1B9E, None, SA), 'ha': (0x1BA0, None, HA),
    # huruf serapan Sunda baku (tidak dipakai di naskah Sunda Kuno): huruf dasar + lingkaran kecil
    'qa': (0x1B8B, None, KA + [[(232, 120), C(232, 160, 280, 160, 280, 120), C(280, 80, 232, 80, 232, 120)]]),
    'za': (0x1B90, None, JA + [[(160, 230), C(160, 270, 208, 270, 208, 230), C(208, 190, 160, 190, 160, 230)]]),
    'fa': (0x1B96, None, PA + [[(160, 120), C(160, 160, 208, 160, 208, 120), C(208, 80, 160, 80, 160, 120)]]),
    'va': (0x1B97, None, PA + [[(160, 120), C(160, 160, 208, 160, 208, 120), C(208, 80, 160, 80, 160, 120)], [(150, 230), (220, 230)]]),
    'xa': (0x1B9F, None, SA + [[(236, 120), C(236, 160, 284, 160, 284, 120), C(284, 80, 236, 80, 236, 120)]]),
    # huruf kuno yang sudah ada di Unicode
    'kha': (0x1BAE, None, [tujuh(0), tujuh(110), [(196, H), C(240, H, 250, 230, 214, 210)]]),
    'sya': (0x1BAF, None, SA + [[(0, -50), (190, -50)]]),
    'reu': (0x1BBB, None, RA + [[(70, 60), (110, 150), (150, 0)]]),
    'leu': (0x1BBC, None, [[(0, 120), (40, H), (110, 120)], [(70, 200), C(150, 280, 200, 200, 160, 120), (210, 0)]]),
    'bha': (0x1BBD, None, [N, [(118, H), C(170, H, 190, 230, 150, 200)]]),
    'k-akhir': (0x1BBE, None, KA + geser(KAIT, 46)),
    'm-akhir': (0x1BBF, None, MA + geser(KAIT, 24)),
    'avagraha': (0x1BBA, None, [[(0, H), (60, H), C(110, H, 110, 200, 50, 190), (90, 0)]]),
    # huruf vokal
    'a': (0x1B83, None, A_), 'i': (0x1B84, None, I_), 'u': (0x1B85, None, U_), 'ae': (0x1B86, None, E_),
    'o': (0x1B87, None, O_),
    # angka
    'nol': (0x1BB0, None, NOL),
    'satu': (0x1BB1, None, GA), 'dua': (0x1BB2, None, ANGKA2), 'tiga': (0x1BB3, None, O_),
    'empat': (0x1BB4, None, EMPAT), 'lima': (0x1BB5, None, EMPAT + [[(16, H + 40), C(30, H + 120, 90, H + 120, 108, H + 60)]]),
    'enam': (0x1BB6, None, U_), 'tujuh': (0x1BB7, None, LA), 'delapan': (0x1BB8, None, CA), 'sembilan': (0x1BB9, None, DA),
    # pemilih variasi: huruf Sanskerta
    'gha': (0x1B8C, 0xFE00, GHA), 'tta': (0x1B92, 0xFE00, TRA), 'dda': (0x1B93, 0xFE00, DDA), 'nna': (0x1B94, 0xFE00, NNA),
    'pha': (0x1B95, 0xFE00, PHA), 'sha': (0x1B9E, 0xFE00, SHA), 'ssa': (0x1B9E, 0xFE01, SSA),
}
LIGATUR = {
    # nama: (jalur, urutan kode)
    'n-akhir': (NA + geser(KAIT, 56), ('na', 'pamaeh')),
    'k-akhir.lig': (None, ('ka', 'pamaeh')),          # sama dengan U+1BBE
    'm-akhir.lig': (None, ('ma', 'pamaeh')),          # sama dengan U+1BBF
    'jnya': (JA + geser(KAIT, 40), ('ja', 'virama', 'nya')),
    'tra': (TRA, ('ta', 'panyakra')),
    'ro': (RO, ('ra', 'panolong')),
}


def rapikan(g, jangkar=True, sisi=SISI):
    """Miringkan, geser ke sisi kiri, beri lebar dan jangkar tanda."""
    x0, y0, x1, y1 = g.boundingBox()
    if jangkar:
        cx = (x0 + x1) / 2
        g.addAnchorPoint('atas', 'base', cx, max(y1, H) + 46)
        g.addAnchorPoint('bawah', 'base', cx - 10, min(y0, 0) - 44)
    g.transform(psMat.skew(math.radians(14)))
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(sisi - x0, 0))
    g.width = int(x1 - x0 + 2 * sisi)


def huruf(nama, kode, vs, jalur):
    g = f.createChar(kode if vs is None else -1, 'sk-' + nama)
    if vs is not None:
        g.altuni = ((kode, vs, 0),)
    if nama in RONGGA: gambar(g, jalur, tebal=RONGGA[nama][0], tutup=RONGGA[nama][1])
    else: gambar(g, jalur)
    rapikan(g)
    g.glyphclass = 'baseglyph'
    return g


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')
f.addLookup('tumpuk-atas', 'gpos_mark2mark', (), (('mkmk', SKRIP),))
f.addLookupSubtable('tumpuk-atas', 'tumpuk-atas-1')
f.addAnchorClass('tumpuk-atas-1', 'atas2')
f.addLookup('tumpuk-bawah', 'gpos_mark2mark', (), (('mkmk', SKRIP),), 'tumpuk-atas')
f.addLookupSubtable('tumpuk-bawah', 'tumpuk-bawah-1')
f.addAnchorClass('tumpuk-bawah-1', 'bawah2')

NAMA = {}
for nama, (kode, vs, jalur) in KONS.items():
    NAMA[nama] = huruf(nama, kode, vs, jalur).glyphname


# ---------------- Tanda ----------------
def tanda(kode, nama, jangkar, jalur, titik_=(), tebal=TEBAL * 0.8):
    """Tanda tanpa lebar, menempel di atas atau di bawah huruf."""
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    x0, y0, x1, y1 = g.boundingBox()
    g.addAnchorPoint(jangkar, 'mark', 0, 0)
    if jangkar == 'atas':
        g.addAnchorPoint('atas2', 'mark', 0, 0); g.addAnchorPoint('atas2', 'basemark', 0, y1 + 24)
    else:
        g.addAnchorPoint('bawah2', 'mark', 0, 0); g.addAnchorPoint('bawah2', 'basemark', 0, y0 - 24)
    g.transform(psMat.skew(math.radians(14)))
    g.width = 0
    g.glyphclass = 'mark'
    return g


def berjarak(kode, nama, jalur, titik_=(), tebal=TEBAL, sisi=20):
    """Tanda berlebar: di depan atau di belakang huruf."""
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    rapikan(g, sisi=sisi)
    g.glyphclass = 'baseglyph'
    return g


# tanda vokal di atas: pamepet (e) berupa segitiga terbalik bertangkai, paneuleung (eu) segitiga bertutup
SEGITIGA = [[(-34, 104), (30, 104), (-2, 40)], [(18, 104), (38, 150)]]
tanda(0x1BA4, 'panghulu', 'atas', [[(-40, 40), C(-34, 108, 40, 118, 42, 62), C(44, 30, 8, 26, -6, 50)]])          # i
tanda(0x1BA8, 'pamepet', 'atas', SEGITIGA)                                                                          # e
tanda(0x1BA9, 'paneuleung', 'atas', [[(-34, 96), (30, 96), (-2, 40)], [(-40, 136), (40, 136)]])                     # eu
tanda(0x1B80, 'panyecek', 'atas', [[(-30, 100), C(-30, 40, 30, 40, 30, 100)]])                                      # ng
tanda(0x1B81, 'panglayar', 'atas', [[(-40, 40), (-40, 104), (40, 104)]])                                            # r
# tanda di bawah
tanda(0x1BA5, 'panyuku', 'bawah', [[(-36, -36), (34, -36), (2, -110)]])                                             # u
tanda(0x1BA2, 'panyakra', 'bawah', [[(-52, -40), C(-40, -106, 16, -108, 26, -48), (52, -112)]])                     # -ra-
tanda(0x1BA3, 'panyiku', 'bawah', [[(-40, -34), (-40, -112), (44, -112)]])                                          # -la-
tanda(0x1BAC, 'subjoined-ma', 'bawah', [[(-40, -40), (44, -40), (20, -126)], [(-40, -84), (6, -84)], [(-40, -126), (4, -126)]])
tanda(0x1BAD, 'subjoined-wa', 'bawah', [[(34, -36), (-40, -36), (-40, -130), (34, -130), (34, -84), (-6, -84)]])
# tanda berlebar
berjarak(0x1BA6, 'panaelaeng', [[(96, 250), C(60, 300, -6, 270, 10, 210), C(22, 168, 80, 170, 70, 120), (20, 0)]])   # é, di depan huruf
berjarak(0x1BA7, 'panolong', [[(0, H), (60, H), C(112, H, 116, 196, 62, 184), (20, 0)]])                            # o, di belakang huruf
berjarak(0x1BAA, 'pamaeh', [[(0, 96), (40, H), (104, H)]], sisi=14)                                                 # pamaéh
berjarak(0x1BA1, 'pamingkal', [[(0, 210), (56, 210), (8, -60), (64, -60)]], sisi=12)                                 # -ya-
berjarak(0x1B82, 'pangwisad', [[(0, 220), (56, 220), (16, 110)], [(4, 100), (60, 100), (20, -10)]], sisi=16)        # h
g = f.createChar(0x1BAB, 'virama'); g.width = 0; g.glyphclass = 'mark'                                             # virama tak tampak (penyambung)

# tanda baca: titik dan titik dua (kode Kawi), pengisi ruang, bindu
berjarak(0x11F49, 'titik', [[(0, 150), (30, 200)]], tebal=TEBAL * 1.1, sisi=40)
berjarak(0x11F4A, 'titik-dua', [[(0, 60), (30, 110)], [(14, 190), (44, 240)]], tebal=TEBAL * 1.1, sisi=40)
berjarak(0x11F48, 'pengisi', [[(0, 250), (60, 250), (14, 150), (74, 150), (28, 40)]], sisi=30)
LINGKAR = lambda r, cx=150, cy=150: [(cx + r, cy), C(cx + r, cy + r * 1.1, cx - r, cy + r * 1.1, cx - r, cy), C(cx - r, cy - r * 1.1, cx + r, cy - r * 1.1, cx + r, cy)]
berjarak(0x1CC0, 'bindu-surya', [LINGKAR(110)], titik_=[(150, 150, 30)], tebal=TEBAL * 0.8, sisi=40)
berjarak(0x1CC1, 'bindu-panglong', [[(200, 250), C(70, 270, 70, 30, 200, 50)]], tebal=TEBAL * 0.9, sisi=40)
berjarak(0x1CC2, 'bindu-purnama', [LINGKAR(110)], tebal=TEBAL * 0.8, sisi=40)
berjarak(0x1CC3, 'bindu-cakra', [LINGKAR(110), [(150, 40), (150, 260)], [(40, 150), (260, 150)]], tebal=TEBAL * 0.7, sisi=40)
for kode, nama, isi in [(0x1CC4, 'bindu-leu-satanga', [[(110, 110), (140, 200), (180, 110)]]),
                        (0x1CC5, 'bindu-ka-satanga', [[(110, 200), (150, 200), (130, 100)], [(160, 200), (200, 200), (180, 100)]]),
                        (0x1CC6, 'bindu-da-satanga', [[(170, 200), (115, 200), (115, 100), (150, 100), (165, 150), (190, 100)]]),
                        (0x1CC7, 'bindu-ba-satanga', [[(115, 100), (115, 200), (140, 200), (180, 110), (180, 200)]])]:
    berjarak(kode, nama, [LINGKAR(110)] + isi, tebal=TEBAL * 0.7, sisi=40)

# Huruf vokal e dan eu: huruf a dengan tanda di atasnya
for kode, nama, mark in [(0x1B88, 'e', SEGITIGA), (0x1B89, 'eu', [[(-34, 96), (30, 96), (-2, 40)], [(-40, 136), (40, 136)]])]:
    g = f.createChar(kode, 'sk-' + nama)
    gambar(g, A_ + geser(mark, 40, H + 30), tebal=TEBAL)
    rapikan(g); g.glyphclass = 'baseglyph'

# Ligatur huruf mati dan huruf yang diusulkan
f.addLookup('ligatur', 'gsub_ligature', (), (('ccmp', SKRIP),))
f.addLookupSubtable('ligatur', 'ligatur-1')
KODE_NAMA = {'na': NAMA['na'], 'ka': NAMA['ka'], 'ma': NAMA['ma'], 'ja': NAMA['ja'], 'nya': NAMA['nya'], 'ta': NAMA['ta'],
             'ra': NAMA['ra'], 'pamaeh': 'pamaeh', 'virama': 'virama', 'panyakra': 'panyakra', 'panolong': 'panolong'}
for nama, (jalur, urutan) in LIGATUR.items():
    g = f.createChar(-1, 'sk-' + nama)
    if jalur is None:
        sumber = f[NAMA[nama.split('.')[0]]]
        g.layers['Fore'] = sumber.layers['Fore'].dup()
        g.width = sumber.width
        for a in sumber.anchorPoints:
            g.addAnchorPoint(a[0], a[1], a[2], a[3])
    else:
        gambar(g, jalur); rapikan(g)
    g.glyphclass = 'baseglyph'
    g.addPosSub('ligatur-1', tuple(KODE_NAMA[k] for k in urutan))

# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC')
gambar(g, [], titik_=[(200 + 110 * math.cos(t * 0.5236), 150 + 110 * math.sin(t * 0.5236), 15) for t in range(12)])
g.width = 400; g.glyphclass = 'baseglyph'
g.addAnchorPoint('atas', 'base', 200 + (H + 46) * MIRING, H + 46); g.addAnchorPoint('bawah', 'base', 190 - 44 * MIRING, -44)

for kode, lebar in [(0x20, 280), (0xA0, 280), (0x200B, 0), (0x200C, 0), (0x200D, 0)] + [(v, 0) for v in (0xFE00, 0xFE01)]:
    g = f.createChar(kode); g.width = lebar

# Perbesar semua huruf agar sebanding dengan tinggi huruf Latin
f.selection.all(); f.transform(psMat.scale(1.6))
for kode in (0x20, 0xA0):
    f.createChar(kode).width = 300
f.selection.all(); f.round(); f.canonicalContours(); f.canonicalStart()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'Pakuan-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
