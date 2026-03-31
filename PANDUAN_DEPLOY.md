# JOHAN Project Tracker — Panduan Deploy Manual

## 🚀 Opsi A: PWA via Vercel (GRATIS, 5 menit)

### Langkah 1 — Siapkan akun
1. Buka **vercel.com** → Sign up gratis dengan Google
2. Buka **github.com** → Sign up gratis (jika belum punya)

### Langkah 2 — Upload ke GitHub
1. Buka github.com → klik **"New repository"**
2. Nama: `johan-project-tracker` → klik **Create repository**
3. Upload semua file dari folder `public/` ke repository tersebut
   - index.html
   - app.js
   - manifest.json
   - sw.js
   - folder icons/

### Langkah 3 — Deploy ke Vercel
1. Buka vercel.com → **"New Project"**
2. **Import** repository GitHub yang baru dibuat
3. Settings:
   - Framework Preset: **Other**
   - Root Directory: *(kosong)*
   - Build Command: *(kosong)*
   - Output Directory: *(kosong)*
4. Klik **Deploy** → tunggu 1-2 menit
5. ✅ App langsung live! URL otomatis: `https://johan-project-tracker.vercel.app`

### Langkah 4 — Install di HP
**Android:**
1. Buka URL di Chrome
2. Tap menu (⋮) → **"Add to Home screen"**
3. App muncul di homescreen seperti app biasa ✅

**iPhone:**
1. Buka URL di Safari (WAJIB Safari, bukan Chrome)
2. Tap ikon Share (□↑) → **"Add to Home Screen"**
3. App muncul di homescreen ✅

---

## 📱 Opsi B: APK Android (Install langsung, tanpa Play Store)

### Langkah 1 — Install tools (sekali saja)
```bash
# Install Node.js dari nodejs.org terlebih dahulu, lalu:
npm install -g @bubblewrap/cli
```

### Langkah 2 — Generate APK dari PWA
```bash
bubblewrap init --manifest https://johan-project-tracker.vercel.app/manifest.json
bubblewrap build
```
File `app-release-signed.apk` akan terbuat.

### Langkah 3 — Kirim ke tim
1. Upload `app-release-signed.apk` ke **Google Drive**
2. Kirim link ke tim via WhatsApp
3. Tim download → install (aktifkan "Unknown sources" di Settings dulu)
4. ✅ App terinstall langsung!

---

## 🔧 Opsi B2: APK via PWABuilder (Tanpa terminal, GUI)

1. Buka **pwabuilder.com**
2. Masukkan URL app Vercel Anda
3. Klik **"Package for stores"**
4. Pilih **Android** → Download APK
5. Kirim file APK ke tim via WhatsApp/Drive ✅

---

## 📋 Checklist Sebelum Deploy

- [ ] Ganti nama tim di `app.js` (cari `TEAM_MASTER`)
- [ ] Ganti data event awal sesuai project real di `app.js` (cari `const events=`)
- [ ] Update nama brand di `index.html` jika perlu
- [ ] Test di browser HP sebelum share ke tim

---

## 🔗 Tools yang digunakan (semua gratis)

| Tool | Fungsi | Link |
|------|--------|------|
| Vercel | Hosting PWA | vercel.com |
| GitHub | Simpan kode | github.com |
| PWABuilder | Generate APK | pwabuilder.com |
| Bubblewrap | Generate APK (advanced) | github.com/GoogleChromeLabs/bubblewrap |

---

## 📞 Butuh bantuan?

Hubungi developer atau tanyakan langsung ke Claude AI untuk langkah spesifik.
