# Alih Aksara Sunda Kuno

Kode sumber situs **[aksara.terus.in/sunda-kuno](https://aksara.terus.in/sunda-kuno/)**: alat gratis untuk menulis aksara Sunda Kuno (Sunda Kuna), aksara naskah lontar, gebang, dan prasasti Kerajaan Sunda seperti Prasasti Kawali, Prasasti Batutulis, dan Sanghyang Siksa Kandang Karesian.

Huruf Sunda Kuno memakai **kode Unicode Sunda** (U+1B80–U+1BBF, U+1CC0–U+1CC7); bentuknya saja yang berbeda dari aksara Sunda baku. Font **Pakuan** buatan situs ini menampilkan kode itu dengan bentuk Sunda Kuno: miring dan bersudut seperti goresan di naskah.

- **Alih aksara** Latin ⇄ Sunda Kuno, dengan uraian tiap suku kata.
- **Huruf khas Sunda Kuno**: n akhir, k akhir, m akhir, jnya, tra, ro, reu, leu, dan huruf Sanskerta.
- **Angka Sunda Kuno** yang mirip huruf, diapit titik.
- **Kutipan prasasti dan naskah**: Batutulis, Kawali, Amanat Galunggung, Siksa Kandang Karesian.
- **Editor gambar** dan **Dokumen** (tulis, sisipkan gambar, cetak).

## Font Pakuan

Huruf yang diusulkan dalam [L2/26-195](https://www.unicode.org/L2/L2026/26195-old-sundanese-additions.pdf) tetapi belum masuk Unicode ditulis dengan urutan kode yang sudah ada. Font Pakuan menggantinya dengan bentuk Sunda Kuno (ligatur), sehingga di tempat lain teksnya tetap terbaca benar:

| Urutan kode | Tampil sebagai |
|---|---|
| na + pamaéh (U+1B94 U+1BAA) | **n akhir** (na berkait bawah) |
| ka + pamaéh (U+1B8A U+1BAA) | **k akhir**, sama dengan U+1BBE |
| ja + virama + nya (U+1B8F U+1BAB U+1B91) | **jnya** |
| ta + panyakra (U+1B92 U+1BA2) | **tra** |
| ra + panolong (U+1B9B U+1BA7) | **ro** |

Huruf Sanskerta yang belum diusulkan memakai huruf dasar + pemilih variasi: ga+FE00 = gha, ta+FE00 = ṭa, da+FE00 = ḍa, na+FE00 = ṇa, pa+FE00 = pha, sa+FE00 = śa, sa+FE01 = ṣa. Titik dan titik dua memakai U+11F49 dan U+11F4A, sesuai usulan L2/26-195.

## Pengembangan

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraSundaKuno.alihAksara(teks)`, `AksaraSundaKuno.analisis(teks)`, `AksaraSundaKuno.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-sunda-kuno.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Font dibangun oleh `_alat/buat-font.py` (FontForge). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode**: MIT
- **Tulisan**: CC BY-NC-SA 4.0
- **Font Pakuan**: SIL Open Font License 1.1

Lihat [LICENSE](LICENSE).
