/*!
 * Alih aksara Sunda Kuno: mesin alih aksara Latin ⇄ aksara Sunda Kuno
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/sunda-kuno
 */
// Sunda Kuno memakai kode Unicode Sunda (U+1B80–U+1BBF). Bentuknya ditampilkan oleh font Pakuan.
// Ejaan mengikuti naskah Sunda Kuno (lihat L2/26-195):
//  - tidak ada pasangan; konsonan mati diberi pamaéh ᮪, kecuali konsonan akhir yang punya tanda sendiri:
//    ng = panyecek ᮀ, r = panglayar ᮁ, h = pangwisad ᮂ, k = k akhir ᮾ, m = m akhir ᮿ;
//    n akhir ditulis na + pamaéh, yang di font Pakuan tampil sebagai huruf n akhir (na berkait bawah);
//  - gugus -ya-, -ra-, -la-, -ma-, -wa- memakai tanda sisipan; ta + panyakra tampil sebagai huruf tra;
//  - jny ditulis ja + virama + nya dan tampil sebagai huruf jnya (ja berkait bawah);
//  - ra + panolong tampil sebagai huruf ro;
//  - suku kata reu dan leu memakai huruf ᮻ dan ᮼ;
//  - huruf Sanskerta: kh ᮮ, sy ᮯ, bh ᮽ, dan dengan pemilih variasi gh ṭ ḍ ṇ ph ś ṣ;
//  - angka diapit titik (KAWI PUNCTUATION DOT 𑽉), koma = 𑽉, titik dan tanda akhir kalimat = 𑽊.
(function (root) {
  const VS1 = '\uFE00', VS2 = '\uFE01';
  const KONS = {
    k: 'ᮊ', g: 'ᮌ', ng: 'ᮍ', c: 'ᮎ', j: 'ᮏ', ny: 'ᮑ', t: 'ᮒ', d: 'ᮓ', n: 'ᮔ', p: 'ᮕ', b: 'ᮘ', m: 'ᮙ',
    y: 'ᮚ', r: 'ᮛ', l: 'ᮜ', w: 'ᮝ', s: 'ᮞ', h: 'ᮠ',
    kh: 'ᮮ', sy: 'ᮯ', bh: 'ᮽ',
    gh: 'ᮌ' + VS1, 'ṭ': 'ᮒ' + VS1, 'ḍ': 'ᮓ' + VS1, 'ṇ': 'ᮔ' + VS1, ph: 'ᮕ' + VS1, 'ś': 'ᮞ' + VS1, 'ṣ': 'ᮞ' + VS2
  };
  const SANSKERTA = { kh: 'kha', sy: 'sya', bh: 'bha', gh: 'gha', 'ṭ': 'ṭa', 'ḍ': 'ḍa', 'ṇ': 'ṇa', ph: 'pha', 'ś': 'śa', 'ṣ': 'ṣa' };
  const SWARA = { a: 'ᮃ', i: 'ᮄ', u: 'ᮅ', 'é': 'ᮆ', o: 'ᮇ', e: 'ᮈ', eu: 'ᮉ' };
  const VOKAL = { a: '', i: 'ᮤ', u: 'ᮥ', 'é': 'ᮦ', o: 'ᮧ', e: 'ᮨ', eu: 'ᮩ' };
  const PAMAEH = '᮪', VIRAMA = '᮫';
  const AKHIR = { ng: 'ᮀ', r: 'ᮁ', h: 'ᮂ', k: 'ᮾ', m: 'ᮿ', n: 'ᮔ' + PAMAEH };
  const SISIP = { y: 'ᮡ', r: 'ᮢ', l: 'ᮣ', m: 'ᮬ', w: 'ᮭ' };
  const REU = 'ᮻ', LEU = 'ᮼ';
  const ANGKA = '᮰᮱᮲᮳᮴᮵᮶᮷᮸᮹';
  const TITIK = '\u{11F49}', TITIK2 = '\u{11F4A}';
  const BINDU = { surya: '᳀', panglong: '᳁', purnama: '᳂', cakra: '᳃' };

  const NAMA_VOKAL = { i: 'panghulu (i)', u: 'panyuku (u)', 'é': 'panéléng (é)', o: 'panolong (o)', e: 'pamepet (e)', eu: 'paneuleung (eu)' };
  const NAMA_AKHIR = { ng: 'panyecek (ng)', r: 'panglayar (r)', h: 'pangwisad (h)', k: 'huruf k akhir', m: 'huruf m akhir', n: 'huruf n akhir (na + pamaéh)' };
  const NAMA_SISIP = { y: 'pamingkal (-ya-)', r: 'panyakra (-ra-)', l: 'panyiku (-la-)', m: 'sisipan -ma-', w: 'sisipan -wa-' };
  const namaKons = x => SANSKERTA[x] || ({ ng: 'nga', ny: 'nya' })[x] || x + 'a';

  const TOKEN = /\^|eu|ng|ny|kh|sy|bh|gh|ph|[aiuéoe]|[bcdfghjklmnpqrstvwxyzṭḍṇśṣṛḷ]|[0-9]+|[.,;:!?]+|[\s\S]/g;

  function siapkan(teks) {
    return String(teks).normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')
      .replace(/è/g, 'é').replace(/[êëĕə]/g, 'e').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i')
      .replace(/[ūùû]/g, 'u').replace(/[ōôò]/g, 'o').replace(/ṅ/g, 'ng').replace(/ñ/g, 'ny').replace(/[ṁṃ]/g, 'ng')
      .replace(/ḥ/g, 'h').replace(/[’‘`]/g, "'")
      .replace(/q/g, 'k').replace(/[fv]/g, 'p').replace(/z/g, 'j').replace(/x/g, 'ks');
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisisInti(teks, { spasi = true } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === '\u00A0' || x === '-'));
    // ṛ dan ḷ (Sanskerta) = reu dan leu
    t = t.flatMap(x => (x === 'ṛ' ? ['r', 'eu'] : x === 'ḷ' ? ['l', 'eu'] : [x]));
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false, putus = false, akhirK = '';
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const tutup = () => { if (mati) { tambah(PAMAEH, '', 'pamaéh'); mati = false; } };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (x === '^') continue;
      const lanjutVokal = lanjut in VOKAL;

      if (x in VOKAL) {
        if (mati) {
          tambah(VOKAL[x], x, x === 'a' ? '' : NAMA_VOKAL[x]);
          if (x === 'o' && akhirK === 'r') cur.k.push('ra + panolong tampil sebagai huruf ro');
        } else baru(SWARA[x], x, `huruf vokal ${x}`);
        mati = false; sesudahVokal = true; putus = false; akhirK = '';
        continue;
      }

      if (x in KONS) {
        if (mati) {
          if (akhirK === 'j' && x === 'ny' && lanjutVokal) {                       // ajnya → jnya
            tambah(VIRAMA + KONS.ny, x, 'virama + nya, tampil sebagai huruf jnya');
          } else if (x in SISIP && lanjutVokal && !putus) {
            tambah(SISIP[x], x, NAMA_SISIP[x] + (x === 'r' && akhirK === 't' ? ', ta + panyakra tampil sebagai huruf tra' : ''));
          } else {
            tutup();
            baru(KONS[x], x, namaKons(x));
            akhirK = x; mati = true; sesudahVokal = false; putus = false;
            continue;
          }
          akhirK = x; mati = true; sesudahVokal = false; putus = false;
          continue;
        }
        if (x in AKHIR && sesudahVokal && cur && !lanjutVokal) {                   // konsonan akhir suku kata
          tambah(AKHIR[x], x, NAMA_AKHIR[x]);
          sesudahVokal = false; putus = false;
          continue;
        }
        if ((x === 'r' || x === 'l') && lanjut === 'eu') {                         // reu, leu
          baru(x === 'r' ? REU : LEU, x + 'eu', `huruf ${x}eu`);
          i++; sesudahVokal = true; mati = false; akhirK = '';
          continue;
        }
        baru(KONS[x], x, namaKons(x));
        akhirK = x; mati = true; sesudahVokal = false; putus = false;
        continue;
      }

      // Bukan huruf: tutup konsonan yang masih mati.
      if (x === "'" && mati) { putus = true; continue; }                           // pemisah suku kata
      tutup();
      sesudahVokal = false; putus = false; akhirK = '';
      if (/^[0-9]+$/.test(x)) seg.push({ a: TITIK + [...x].map(d => ANGKA[d]).join('') + TITIK, l: x, k: ['angka, diapit titik'] });
      else if (x === ',') seg.push({ a: TITIK, l: x, k: ['titik (tanda baca)'] });
      else if (/^[.,;:!?]+$/.test(x)) seg.push({ a: TITIK2, l: x, k: ['titik dua (tanda baca)'] });
      else if (x !== "'") seg.push({ a: x, l: x, k: [] });
      cur = null;
    }
    tutup();
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara Sunda (Kuno maupun baku) → Latin
  const BALIK_K = Object.fromEntries(Object.entries(KONS).map(([l, a]) => [a, l]));
  Object.assign(BALIK_K, { 'ᮋ': 'q', 'ᮐ': 'z', 'ᮖ': 'f', 'ᮗ': 'v', 'ᮟ': 'x' });
  const BALIK_SWARA = Object.fromEntries(Object.entries(SWARA).map(([l, a]) => [a, l]));
  const BALIK_VOKAL = Object.fromEntries(Object.entries(VOKAL).filter(([l]) => l !== 'a').map(([l, a]) => [a, l]));
  const BALIK_AKHIR = { 'ᮀ': 'ng', 'ᮁ': 'r', 'ᮂ': 'h' };
  const BALIK_SISIP = { 'ᮡ': 'y', 'ᮢ': 'r', 'ᮣ': 'l', 'ᮬ': 'm', 'ᮭ': 'w' };
  const KUNA = { 'ᮻ': ['r', 'eu'], 'ᮼ': ['l', 'eu'] };
  const MATI_KUNA = { 'ᮾ': 'k', 'ᮿ': 'm' };

  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v + suku.f; suku = null; } };
    for (const c of String(teks).normalize('NFC').match(/[\s\S][\uFE00-\uFE0F]?/gu) || []) {
      if (c in BALIK_K) { tutup(); suku = { c: BALIK_K[c], v: 'a', f: '' }; }
      else if (c in KUNA) { tutup(); suku = { c: KUNA[c][0], v: KUNA[c][1], f: '' }; }
      else if (suku && c in BALIK_SISIP) suku.c += BALIK_SISIP[c];
      else if (suku && c in BALIK_VOKAL) suku.v = BALIK_VOKAL[c];
      else if (suku && (c === PAMAEH || c === VIRAMA)) suku.v = '';
      else if (c in BALIK_AKHIR) { if (suku) suku.f += BALIK_AKHIR[c]; else out += BALIK_AKHIR[c]; }
      else if (c in MATI_KUNA) { tutup(); out += MATI_KUNA[c]; }
      else if (c in BALIK_SWARA) { tutup(); out += BALIK_SWARA[c]; }
      else if (ANGKA.includes(c)) { tutup(); out += ANGKA.indexOf(c); }
      else if (c === TITIK) { tutup(); out += '\u0001'; }
      else if (c === TITIK2) { tutup(); out += '.'; }
      else if (c === 'ᮺ') { tutup(); out += "'"; }
      else if (Object.values(BINDU).includes(c) || '᳄᳅᳆᳇'.includes(c)) { tutup(); out += '§'; }
      else { tutup(); out += c; }
    }
    tutup();
    // Angka diapit titik: 𑽉᮱᮵᮳᮳𑽉 → 1533; titik lain menjadi koma
    out = out.replace(/\u0001(\d+)\u0001/g, '$1').replace(/\u0001/g, ',');
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Sunda Kuno',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/sunda-kuno',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraSundaKuno = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, KONS, SWARA, VOKAL, AKHIR, SISIP, SANSKERTA, PAMAEH, VIRAMA, REU, LEU, ANGKA, TITIK, TITIK2, BINDU, NAMA_VOKAL, NAMA_AKHIR, NAMA_SISIP, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraSundaKuno;
})(typeof window !== 'undefined' ? window : globalThis);
