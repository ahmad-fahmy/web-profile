# ahmadfah.my — Personal Profile Website

Website profile [Ahmad Fahmy](https://www.linkedin.com/in/ahmadfahmy) — Fullstack Software Engineer di Eka Hospital. Bilingual (Indonesia & English), statis penuh, dan dibangun **tanpa Node.js**.

**Live:** https://ahmadfah.my (ID) · https://ahmadfah.my/en/ (EN)

## Konsep

*"Quiet Confidence"* — editorial minimal premium bertema terang. Prinsip animasinya *restraint over spectacle*: hero WebGL yang bergerak sangat pelan, scroll reveal halus sekali per elemen, tanpa custom cursor, tanpa parallax berat, tanpa loading screen. Semua animasi mati total saat `prefers-reduced-motion`, dan seluruh konten tetap tampil tanpa JavaScript.

## Teknologi

| Bagian | Teknologi |
|---|---|
| Generator halaman | Python 3 (stdlib saja) — `build/build.py` |
| Styling | Tailwind CSS v4 **standalone CLI** (binary tunggal, tanpa npm) |
| Hero ambient | Three.js 0.170.0 via CDN import map, fallback gradient CSS |
| Interaksi | Vanilla JS (`assets/main.js`) |
| Font | Fraunces + Inter, self-hosted woff2, `font-display: swap` |
| OG image & favicon | Script Pillow sekali-jalan (`build/make_og.py`, `build/make_icons.py`) |

## Struktur

```
├── build/
│   ├── content.py      # SEMUA konten (ID+EN) + SITE_URL — satu-satunya file untuk edit copy
│   ├── template.html   # template tunggal kedua bahasa ({{TOKEN}})
│   ├── build.py        # render index.html, en/index.html, sitemap.xml, robots.txt
│   └── test_build.py   # 16 unit test untuk output yang dihasilkan
├── src/input.css       # sumber Tailwind: token warna, font, komponen kustom
├── assets/             # style.css (hasil compile), main.js, hero-gl.js, fonts, gambar
├── index.html          # output ID (di-commit, siap hosting)
├── en/index.html       # output EN
├── build.sh            # pipeline build lengkap
└── bin/tailwindcss     # binary Tailwind (gitignored — lihat Setup)
```

## Setup (sekali saja)

Butuh binary Tailwind v4 standalone di `bin/`:

```sh
ARCH=$(uname -m); [ "$ARCH" = "arm64" ] && T=macos-arm64 || T=macos-x64
curl -sL -o bin/tailwindcss "https://github.com/tailwindlabs/tailwindcss/releases/latest/download/tailwindcss-$T"
chmod +x bin/tailwindcss
```

## Mengubah konten

1. Edit `build/content.py` — teks kedua bahasa, pengalaman, skills, semuanya di sana. Domain diatur lewat `SITE_URL` di file yang sama. Angka "12+ tahun pengalaman" dihitung otomatis dari `CAREER_START` setiap build.
2. Jalankan build:

```sh
./build.sh
```

3. (Opsional) jalankan test:

```sh
python3 -m unittest discover -s build -p "test_*.py" -v
```

Preview lokal: `python3 -m http.server 8080` lalu buka http://localhost:8080.

## Deploy

Upload seluruh isi repo **kecuali** `build/`, `bin/`, `src/`, `docs/`, `materials/` ke hosting statis apa pun (GitHub Pages, Netlify, Cloudflare Pages). Tidak ada proses server-side.

## SEO

Sudah terpasang: JSON-LD `schema.org/Person`, canonical + hreflang (id/en/x-default), Open Graph + Twitter Card, `sitemap.xml`, `robots.txt`, heading semantik, dan kontras teks lolos WCAG AA. Setelah deploy: daftarkan di Google Search Console, submit sitemap, dan tautkan website dari profil LinkedIn.