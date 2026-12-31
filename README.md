# Happy New Year 2027 — Rivero Workspace Surabaya

Website ucapan interaktif bergaya **Quiet Luxury** untuk menyambut tahun baru **2027** dari **Rivero Workspace Surabaya (PT Aliran Berkat Abadi)**, dirancang untuk di-host di repository GitHub terpisah melalui **GitHub Pages** pada domain **`https://www.riveroworkspace.online/`** (tanpa menimpa `riveroworkspace.com`).

## Struktur Folder

```text
rivero-hny-2027/
├── index.html               # Halaman utama single-file (HTML, CSS & JS terintegrasi)
├── assets/
│   ├── og-hny-2027.svg      # Master vektor Open Graph (1200x630, safe zone >= 64px)
│   └── og-hny-2027.jpg      # Aset pratinjau sosial JPEG (1200x630 px, < 300 KB)
├── scripts/
│   └── export-og.py         # Skrip ekspor otomatis SVG -> JPG 1200x630 px
├── .nojekyll                # Menonaktifkan pemrosesan Jekyll di GitHub Pages
├── CNAME                    # Konfigurasi custom domain www.riveroworkspace.online
└── README.md                # Panduan deploy & perintah Git ringkas
```

## Fitur Utama

- **5 Babak Storytelling Interaktif (Dual-Mode Navigation):**
  1. **Kota Surabaya** — Siluet hairline SVG Surabaya (Tugu Pahlawan, skyline, dan Jembatan Suramadu) + partikel emas lembut.
  2. **Menuju Lokasi** — Garis rute SVG (`stroke-dashoffset`) menuju pin emas **Jl. Manyar Rejo III No. 15, Surabaya** dengan *pulse ring* dan *zoom-in* halus.
  3. **Ekosistem Ruang** — *Staggered pop-up card* (`scale(0.96) -> 1`, jeda 105ms) untuk **Working Space**, **Ruang Meeting**, **Private Office**, **Virtual Office**, dan **Ballroom**.
  4. **Bertumbuh Bersama** — Narasi ekosistem bisnis termasuk **promosi produk di website**, dihiasi sapuan garis *champagne gold*.
  5. **Finale 2027** — Kembang api partikel emas halus di canvas (membingkai tanpa menutupi teks), tombol **Share ke WhatsApp**, **Salin Tautan / Share**, **Replay**, serta tautan ke `www.riveroworkspace.com` dan Instagram `@rivero.workspace`.
- **Navigasi lengkap:** Scroll mouse/trackpad, swipe vertikal (mobile), tombol **Lanjut / Kembali**, **Progress Dots**, serta tombol keyboard panah / `Home` / `End`.
- **Aksesibilitas & Performa:** Mobile-first, 60fps (`transform`/`opacity` + canvas DPR terbatas), dan menghormati `@media (prefers-reduced-motion: reduce)`.
- **SEO & Social Preview:** Metadata Open Graph & Twitter Card lengkap mengarah ke `https://www.riveroworkspace.online/assets/og-hny-2027.jpg`.

## Regenerasi Gambar Open Graph (`assets/og-hny-2027.jpg`)

File `assets/og-hny-2027.jpg` sudah disertakan dalam ukuran tepat **`1200x630 px`**. Jika Anda mengubah `assets/og-hny-2027.svg`, jalankan ulang:

```bash
pip install pillow
python3 scripts/export-og.py
```

Skrip akan mendeteksi rasterizer SVG yang tersedia secara otomatis (**Google Chrome/Chromium**, `rsvg-convert`, `inkscape`, atau `cairosvg`), lalu mengoptimalkan JPEG agar tetap di bawah 300 KB.

## Perintah Git Singkat (Push ke Repository Terpisah)

Buat repository baru yang kosong di GitHub (misalnya `rivero-hny-2027`), lalu jalankan dari dalam folder proyek ini:

```bash
git init -b main
git add .
git commit -m "feat: release Happy New Year 2027 interactive microsite"
git remote add origin https://github.com/<USERNAME_ATAU_ORG>/rivero-hny-2027.git
git push -u origin main
```

> Jika Anda mengunggah manual lewat browser GitHub: buka repository baru -> **Add file** -> **Upload files** -> drag seluruh **isi folder** (`index.html`, `assets/`, `scripts/`, `.nojekyll`, `CNAME`, `README.md`), lalu klik **Commit changes**. Pastikan `.nojekyll` ikut terunggah.

## Cara Deploy GitHub Pages + Custom Domain

1. Buka repository di GitHub -> **Settings** -> **Pages**.
2. Pada bagian **Build and deployment**:
   - **Source:** `Deploy from a branch`
   - **Branch:** `main` dan folder `/ (root)` -> klik **Save**.
3. Di bagian **Custom domain**, pastikan terisi:
   ```text
   www.riveroworkspace.online
   ```
   (Sudah otomatis terbaca dari file `CNAME`.)
4. Atur DNS pada penyedia domain `riveroworkspace.online`:
   - **CNAME record:**
     - Host/Name: `www`
     - Target/Value: `<USERNAME_ATAU_ORG>.github.io`
   - *(Opsional, untuk apex `riveroworkspace.online` redirect ke `www`)* **A records** untuk `@` mengarah ke IP GitHub Pages:
     - `185.199.108.153`
     - `185.199.109.153`
     - `185.199.110.153`
     - `185.199.111.153`
5. Setelah propagasi DNS selesai (biasanya beberapa menit hingga beberapa jam), centang **Enforce HTTPS** di **Settings** -> **Pages**.
6. Verifikasi pratinjau link WhatsApp/Facebook/LinkedIn setelah situs aktif dengan membuka URL `https://www.riveroworkspace.online/` dan `https://www.riveroworkspace.online/assets/og-hny-2027.jpg`.

---

&copy; 2027 **Rivero Workspace Surabaya** — **PT Aliran Berkat Abadi**  
Jl. Manyar Rejo III No. 15, Surabaya &middot; [www.riveroworkspace.com](https://www.riveroworkspace.com) &middot; [@rivero.workspace](https://www.instagram.com/rivero.workspace/)
