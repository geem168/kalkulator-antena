# 🧪 TEST SCENARIO MANUAL - KALKULATOR ANTENA MIKROSTRIP

## 📋 INFORMASI TESTING

**Tujuan:** Memastikan semua fitur aplikasi berfungsi dengan baik  
**Tester:** [Nama Anda]  
**Tanggal:** [Tanggal Testing]  
**Browser:** Chrome / Firefox / Edge  
**Versi Aplikasi:** 1.0.0

---

## ✅ CHECKLIST PERSIAPAN

Sebelum memulai testing, pastikan:
- [ ] Python sudah terinstall
- [ ] Dependencies sudah terinstall (`pip install -r requirements.txt`)
- [ ] Server Flask sudah berjalan (`python app.py`)
- [ ] Browser sudah terbuka
- [ ] Koneksi internet stabil (untuk load library Chart.js dari CDN)

---

## 🎯 TEST CASE 1: AKSES LANDING PAGE

### Tujuan:
Memastikan halaman landing dapat diakses dan ditampilkan dengan benar

### Langkah-langkah:
1. Buka browser (Chrome/Firefox/Edge)
2. Ketik URL: `http://127.0.0.1:5000/`
3. Tekan Enter

### Hasil yang Diharapkan:
- ✅ Halaman landing muncul tanpa error
- ✅ Judul "Kalkulator Antena Mikrostrip Patch Segitiga" terlihat
- ✅ Ada section "Preview Perhitungan" dengan data contoh
- ✅ Ada 3 feature cards (Form Terstruktur, Hasil Rapi, Visual Responsif)
- ✅ Ada 3 steps (01, 02, 03)
- ✅ Tombol "Buka Kalkulator" terlihat dan berwarna biru
- ✅ Footer menampilkan nama pembuat: Riswan Amin Sitorus (NIM 190402005)

### Cara Verifikasi:
- [ ] **PASS** - Semua elemen terlihat dengan baik
- [ ] **FAIL** - Ada elemen yang tidak muncul atau error

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 2: NAVIGASI KE HALAMAN KALKULATOR

### Tujuan:
Memastikan tombol navigasi berfungsi dengan baik

### Langkah-langkah:
1. Dari halaman landing
2. Klik tombol "Buka Kalkulator" di bagian bawah

### Hasil yang Diharapkan:
- ✅ Halaman berpindah ke `/calculator`
- ✅ URL berubah menjadi `http://127.0.0.1:5000/calculator`
- ✅ Halaman kalkulator muncul dengan form input

### Cara Verifikasi:
- [ ] **PASS** - Navigasi berhasil
- [ ] **FAIL** - Navigasi gagal atau error

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 3: TAMPILAN HALAMAN KALKULATOR

### Tujuan:
Memastikan semua elemen di halaman kalkulator tampil dengan benar

### Langkah-langkah:
1. Berada di halaman `/calculator`
2. Perhatikan semua elemen yang ada

### Hasil yang Diharapkan:

**Header:**
- ✅ Judul "KALKULATOR ANTENA MIKROSTRIP PATCH SEGITIGA" di bagian atas
- ✅ 3 chip tags: "Patch Triangle", "Microstrip", "Calculator"

**Panel A - Parameter Masukan (Kiri Atas):**
- ✅ Dropdown "FREKUENSI" dengan 5 opsi (1.8, 2.2, 2.3, 2.4, 3.3 GHz)
- ✅ Input "Bahan substrat" (disabled, value: FR-4)
- ✅ Input "Tebal substrat (h)" (editable, default: 1.6)
- ✅ Input "Konstanta dielektrik (er)" (editable, default: 4.4)
- ✅ Input "Impedansi konduktor" (disabled, value: 50 Ohm)
- ✅ Input "Tebal konduktor (t)" (disabled, value: 0.035 mm)
- ✅ Tombol "HITUNG" berwarna biru

**Panel B - Hasil Perhitungan (Kiri Bawah):**
- ✅ Placeholder text: "Hasil perhitungan (Wf, lf, a, wg, lg, Ht) muncul di sini"

**Panel C - Return Loss AWR (Kiri):**
- ✅ Judul "Return Loss (AWR)"
- ✅ Area grafik kosong atau loading

**Panel D - VSWR AWR (Kiri):**
- ✅ Judul "VSWR (AWR)"
- ✅ Area grafik kosong atau loading

**Panel H - Pola Radiasi AWR (Kiri Bawah):**
- ✅ Judul "Pola Radiasi ( AWR )"
- ✅ Area grafik polar

**Panel E - Visualisasi Antena (Kanan Atas):**
- ✅ Judul "Visualisasi Antena"
- ✅ Gambar antena mikrostrip segitiga

**Panel F - Return Loss CST (Kanan):**
- ✅ Judul "Return Loss (CST)"
- ✅ Area grafik

**Panel G - VSWR CST (Kanan):**
- ✅ Judul "VSWR (CST)"
- ✅ Area grafik

**Panel I - Pola Radiasi CST (Kanan Bawah):**
- ✅ Judul "Pola Radiasi ( CST )"
- ✅ Area grafik polar

**Footer:**
- ✅ Nama pembuat: Riswan Amin Sitorus (NIM 190402005)

### Cara Verifikasi:
- [ ] **PASS** - Semua elemen terlihat
- [ ] **FAIL** - Ada elemen yang hilang

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 4: PERHITUNGAN DENGAN NILAI DEFAULT

### Tujuan:
Memastikan perhitungan berfungsi dengan nilai default

### Langkah-langkah:
1. Berada di halaman `/calculator`
2. Pastikan nilai default:
   - Frekuensi: 2.4 GHz
   - h: 1.6 mm
   - er: 4.4
3. Klik tombol "HITUNG"
4. Tunggu beberapa detik

### Hasil yang Diharapkan:

**Panel B - Hasil Perhitungan:**
- ✅ Placeholder hilang
- ✅ Muncul 6 baris hasil:
  - Wf: ~3.00 mm
  - lf: ~30-35 mm (nilai pasti tergantung rumus)
  - a: ~40-50 mm
  - wg: ~50-60 mm
  - lg: ~50-60 mm
  - Ht: ~35-45 mm
- ✅ Semua nilai dalam format desimal 2 digit (contoh: 45.23 mm)

**Grafik-grafik:**
- ✅ Grafik Return Loss AWR muncul (garis biru)
- ✅ Grafik VSWR AWR muncul (garis biru)
- ✅ Grafik Return Loss CST muncul (garis kuning)
- ✅ Grafik VSWR CST muncul (garis kuning)
- ✅ Pola Radiasi AWR muncul (grafik polar biru)
- ✅ Pola Radiasi CST muncul (gambar SVG dengan statistik)

### Cara Verifikasi:
- [ ] **PASS** - Hasil muncul dengan benar
- [ ] **FAIL** - Hasil tidak muncul atau error

**Screenshot Hasil:**
```
Wf: _____ mm
lf: _____ mm
a: _____ mm
wg: _____ mm
lg: _____ mm
Ht: _____ mm
```

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 5: PERHITUNGAN DENGAN FREKUENSI BERBEDA

### Tujuan:
Memastikan perhitungan bekerja untuk semua frekuensi

### Langkah-langkah:
**Test 5.1 - Frekuensi 1.8 GHz:**
1. Pilih frekuensi: 1.8 GHz
2. Klik "HITUNG"
3. Catat hasil

**Test 5.2 - Frekuensi 2.2 GHz:**
1. Pilih frekuensi: 2.2 GHz
2. Klik "HITUNG"
3. Catat hasil

**Test 5.3 - Frekuensi 2.3 GHz:**
1. Pilih frekuensi: 2.3 GHz
2. Klik "HITUNG"
3. Catat hasil

**Test 5.4 - Frekuensi 3.3 GHz:**
1. Pilih frekuensi: 3.3 GHz
2. Klik "HITUNG"
3. Catat hasil

### Hasil yang Diharapkan:
- ✅ Setiap frekuensi menghasilkan nilai yang berbeda
- ✅ Frekuensi lebih tinggi → dimensi lebih kecil
- ✅ Grafik berubah sesuai frekuensi
- ✅ Tidak ada error

### Cara Verifikasi:
| Frekuensi | Wf (mm) | lf (mm) | a (mm) | Status |
|-----------|---------|---------|--------|--------|
| 1.8 GHz   |         |         |        | ☐ PASS ☐ FAIL |
| 2.2 GHz   |         |         |        | ☐ PASS ☐ FAIL |
| 2.3 GHz   |         |         |        | ☐ PASS ☐ FAIL |
| 2.4 GHz   |         |         |        | ☐ PASS ☐ FAIL |
| 3.3 GHz   |         |         |        | ☐ PASS ☐ FAIL |

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 6: VALIDASI INPUT CUSTOM

### Tujuan:
Memastikan aplikasi dapat menerima input custom

### Langkah-langkah:
1. Ubah nilai h menjadi: 2.0
2. Ubah nilai er menjadi: 5.0
3. Klik "HITUNG"

### Hasil yang Diharapkan:
- ✅ Perhitungan berhasil
- ✅ Hasil berbeda dari nilai default
- ✅ Tidak ada error

### Cara Verifikasi:
- [ ] **PASS** - Input custom diterima
- [ ] **FAIL** - Error atau hasil tidak berubah

**Hasil dengan h=2.0, er=5.0:**
```
Wf: _____ mm
lf: _____ mm
a: _____ mm
```

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 7: INTERAKSI GRAFIK LINE CHART

### Tujuan:
Memastikan grafik interaktif berfungsi

### Langkah-langkah:
1. Setelah perhitungan selesai
2. Arahkan mouse ke grafik Return Loss AWR
3. Hover di atas garis grafik

### Hasil yang Diharapkan:
- ✅ Muncul tooltip saat hover
- ✅ Tooltip menampilkan nilai X (GHz) dan Y (dB)
- ✅ Tooltip mengikuti posisi mouse
- ✅ Grafik responsif terhadap hover

### Cara Verifikasi:
- [ ] **PASS** - Tooltip muncul dan akurat
- [ ] **FAIL** - Tooltip tidak muncul

**Contoh Tooltip:**
```
X: 2.400 GHz | Y: -15.234 dB
```

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 8: INTERAKSI GRAFIK POLAR

### Tujuan:
Memastikan grafik polar interaktif

### Langkah-langkah:
1. Scroll ke grafik Pola Radiasi AWR
2. Hover mouse di atas titik-titik pada grafik polar

### Hasil yang Diharapkan:
- ✅ Muncul tooltip saat hover
- ✅ Tooltip menampilkan:
  - Sudut (deg)
  - Gain (dB)
- ✅ Tooltip mengikuti mouse

### Cara Verifikasi:
- [ ] **PASS** - Tooltip polar berfungsi
- [ ] **FAIL** - Tooltip tidak muncul

**Contoh Tooltip:**
```
Sudut: 90 deg | Gain: 5.234 dB
```

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 9: GRAFIK CST POLAR

### Tujuan:
Memastikan grafik CST polar ditampilkan dengan benar

### Langkah-langkah:
1. Scroll ke grafik Pola Radiasi CST (Panel I)
2. Perhatikan grafik yang muncul

### Hasil yang Diharapkan:
- ✅ Gambar SVG muncul
- ✅ Ada grafik polar dengan garis merah
- ✅ Ada garis biru (main lobe direction)
- ✅ Ada statistik di kanan bawah:
  - Frequency
  - Main lobe mag. (dBi)
  - Main lobe dir. (deg)
  - Ang. width (3 dB)
  - Side lobe level
- ✅ Ada label "Phi= 90" dan "Phi=270"
- ✅ Ada label sumbu "Theta / Degree vs. dBi"

### Cara Verifikasi:
- [ ] **PASS** - Grafik CST lengkap
- [ ] **FAIL** - Grafik tidak muncul atau tidak lengkap

**Statistik yang Terlihat:**
```
Frequency: _____ GHz
Main lobe mag.: _____ dBi
Main lobe dir.: _____ deg.
Ang. width (3 dB): _____ deg.
Side lobe level: _____ dB
```

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 10: PERUBAHAN FREKUENSI TANPA HITUNG ULANG

### Tujuan:
Memastikan grafik update otomatis saat frekuensi berubah

### Langkah-langkah:
1. Setelah melakukan perhitungan dengan frekuensi 2.4 GHz
2. Ubah dropdown frekuensi menjadi 1.8 GHz
3. **JANGAN** klik tombol "HITUNG"
4. Tunggu beberapa detik

### Hasil yang Diharapkan:
- ✅ Grafik-grafik otomatis update
- ✅ Return Loss AWR berubah
- ✅ VSWR AWR berubah
- ✅ Return Loss CST berubah
- ✅ VSWR CST berubah
- ✅ Pola Radiasi AWR berubah
- ✅ Pola Radiasi CST berubah
- ✅ Hasil perhitungan (Panel B) TIDAK berubah

### Cara Verifikasi:
- [ ] **PASS** - Grafik update otomatis
- [ ] **FAIL** - Grafik tidak berubah

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 11: RESPONSIVE DESIGN - MOBILE VIEW

### Tujuan:
Memastikan aplikasi responsive di layar kecil

### Langkah-langkah:
1. Buka Developer Tools (F12)
2. Klik icon "Toggle device toolbar" (Ctrl+Shift+M)
3. Pilih device: iPhone 12 Pro atau Samsung Galaxy S20
4. Refresh halaman

### Hasil yang Diharapkan:
- ✅ Layout berubah menjadi 1 kolom
- ✅ Semua elemen masih terlihat
- ✅ Tidak ada horizontal scroll
- ✅ Tombol dan input masih bisa diklik
- ✅ Grafik menyesuaikan lebar layar

### Cara Verifikasi:
- [ ] **PASS** - Responsive bekerja
- [ ] **FAIL** - Layout rusak

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 12: VALIDASI DATA GRAFIK TIDAK ADA

### Tujuan:
Memastikan error handling saat data tidak ditemukan

### Langkah-langkah:
1. Pilih frekuensi yang datanya mungkin tidak lengkap
2. Klik "HITUNG"
3. Perhatikan grafik yang tidak memiliki data

### Hasil yang Diharapkan:
- ✅ Grafik yang tidak ada datanya menampilkan pesan error
- ✅ Pesan: "Data tidak ditemukan" atau sejenisnya
- ✅ Aplikasi tidak crash
- ✅ Grafik lain yang ada datanya tetap muncul

### Cara Verifikasi:
- [ ] **PASS** - Error handling bekerja
- [ ] **FAIL** - Aplikasi crash atau blank

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 13: PERFORMA LOADING

### Tujuan:
Memastikan aplikasi load dengan cepat

### Langkah-langkah:
1. Refresh halaman kalkulator (F5)
2. Hitung waktu dari refresh sampai semua elemen muncul
3. Klik "HITUNG"
4. Hitung waktu dari klik sampai hasil muncul

### Hasil yang Diharapkan:
- ✅ Halaman load dalam < 3 detik
- ✅ Hasil perhitungan muncul dalam < 2 detik
- ✅ Grafik muncul dalam < 3 detik
- ✅ Tidak ada lag saat interaksi

### Cara Verifikasi:
- [ ] **PASS** - Performa bagus
- [ ] **FAIL** - Terlalu lambat

**Waktu Loading:**
```
Page load: _____ detik
Perhitungan: _____ detik
Grafik: _____ detik
```

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 14: BROWSER COMPATIBILITY

### Tujuan:
Memastikan aplikasi bekerja di berbagai browser

### Langkah-langkah:
Ulangi Test Case 4 (Perhitungan Default) di browser berikut:

**Test 14.1 - Google Chrome:**
- [ ] **PASS** - Berfungsi normal
- [ ] **FAIL** - Ada masalah

**Test 14.2 - Mozilla Firefox:**
- [ ] **PASS** - Berfungsi normal
- [ ] **FAIL** - Ada masalah

**Test 14.3 - Microsoft Edge:**
- [ ] **PASS** - Berfungsi normal
- [ ] **FAIL** - Ada masalah

### Hasil yang Diharapkan:
- ✅ Aplikasi berfungsi di semua browser
- ✅ Tampilan konsisten
- ✅ Tidak ada error console

**Catatan:**
```
[Tulis catatan per browser jika ada masalah]
```

---

## 🎯 TEST CASE 15: CONSOLE ERROR CHECK

### Tujuan:
Memastikan tidak ada error di console browser

### Langkah-langkah:
1. Buka Developer Tools (F12)
2. Pilih tab "Console"
3. Refresh halaman
4. Lakukan perhitungan
5. Perhatikan console

### Hasil yang Diharapkan:
- ✅ Tidak ada error merah
- ✅ Tidak ada warning kuning (atau minimal)
- ✅ Hanya ada log informasi biasa

### Cara Verifikasi:
- [ ] **PASS** - Console bersih
- [ ] **FAIL** - Ada error

**Error yang Ditemukan:**
```
[Copy paste error dari console jika ada]
```

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 16: NETWORK REQUEST CHECK

### Tujuan:
Memastikan semua API request berhasil

### Langkah-langkah:
1. Buka Developer Tools (F12)
2. Pilih tab "Network"
3. Refresh halaman
4. Pilih frekuensi 2.4 GHz
5. Klik "HITUNG"
6. Perhatikan request yang muncul

### Hasil yang Diharapkan:
- ✅ Request ke `/api/calculator` → Status 200
- ✅ Request ke `/api/graph-data?source=awr&kind=rl&freq=2.4` → Status 200
- ✅ Request ke `/api/graph-data?source=awr&kind=vswr&freq=2.4` → Status 200
- ✅ Request ke `/api/graph-data?source=cst&kind=rl&freq=2.4` → Status 200
- ✅ Request ke `/api/graph-data?source=cst&kind=vswr&freq=2.4` → Status 200
- ✅ Request ke `/api/awr-polar-data?freq=2.4` → Status 200
- ✅ Request ke `/api/cst-polar-plot?freq=2.4` → Status 200

### Cara Verifikasi:
- [ ] **PASS** - Semua request 200 OK
- [ ] **FAIL** - Ada request yang gagal (404, 500, dll)

**Request yang Gagal:**
```
URL: _____
Status: _____
Error: _____
```

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 17: VISUALISASI ANTENA IMAGE

### Tujuan:
Memastikan gambar visualisasi antena muncul

### Langkah-langkah:
1. Perhatikan Panel E (Visualisasi Antena)
2. Pastikan gambar muncul

### Hasil yang Diharapkan:
- ✅ Gambar antena mikrostrip segitiga muncul
- ✅ Gambar tidak broken (tidak ada icon broken image)
- ✅ Gambar jelas dan tidak blur
- ✅ Gambar responsive (menyesuaikan ukuran panel)

### Cara Verifikasi:
- [ ] **PASS** - Gambar muncul dengan baik
- [ ] **FAIL** - Gambar tidak muncul atau broken

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 18: MULTIPLE CALCULATION

### Tujuan:
Memastikan aplikasi stabil saat melakukan banyak perhitungan

### Langkah-langkah:
1. Lakukan perhitungan dengan frekuensi 1.8 GHz
2. Tunggu hasil muncul
3. Ubah frekuensi ke 2.2 GHz
4. Klik "HITUNG" lagi
5. Ulangi untuk frekuensi 2.3, 2.4, 3.3 GHz
6. Kembali ke 2.4 GHz
7. Ubah h menjadi 2.0
8. Klik "HITUNG" lagi

### Hasil yang Diharapkan:
- ✅ Setiap perhitungan berhasil
- ✅ Hasil selalu update dengan benar
- ✅ Tidak ada memory leak
- ✅ Aplikasi tetap responsif
- ✅ Tidak ada grafik yang stuck

### Cara Verifikasi:
- [ ] **PASS** - Multiple calculation stabil
- [ ] **FAIL** - Ada masalah setelah beberapa kali hitung

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 19: BACK BUTTON BROWSER

### Tujuan:
Memastikan navigasi browser bekerja

### Langkah-langkah:
1. Dari halaman landing, klik "Buka Kalkulator"
2. Lakukan perhitungan
3. Klik tombol "Back" di browser
4. Klik tombol "Forward" di browser

### Hasil yang Diharapkan:
- ✅ Back button kembali ke landing page
- ✅ Forward button kembali ke kalkulator
- ✅ State form tetap tersimpan (nilai input tidak hilang)
- ✅ Tidak ada error

### Cara Verifikasi:
- [ ] **PASS** - Navigasi browser bekerja
- [ ] **FAIL** - Ada masalah

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 🎯 TEST CASE 20: DIRECT URL ACCESS

### Tujuan:
Memastikan halaman bisa diakses langsung via URL

### Langkah-langkah:
1. Tutup semua tab browser
2. Buka tab baru
3. Ketik langsung: `http://127.0.0.1:5000/calculator`
4. Tekan Enter

### Hasil yang Diharapkan:
- ✅ Halaman kalkulator langsung muncul
- ✅ Form dengan nilai default muncul
- ✅ Tidak ada redirect ke landing page
- ✅ Grafik default (frekuensi 2.4 GHz) langsung load

### Cara Verifikasi:
- [ ] **PASS** - Direct access bekerja
- [ ] **FAIL** - Error atau redirect

**Catatan:**
```
[Tulis catatan jika ada masalah]
```

---

## 📊 SUMMARY TESTING

### Total Test Cases: 20

**Hasil Testing:**
- ✅ **PASS**: _____ / 20
- ❌ **FAIL**: _____ / 20
- ⚠️ **PARTIAL**: _____ / 20

### Tingkat Keberhasilan:
```
( PASS / 20 ) × 100% = _____%
```

### Kategori Hasil:
- [ ] **EXCELLENT** (95-100%) - Siap production
- [ ] **GOOD** (80-94%) - Perlu perbaikan minor
- [ ] **FAIR** (60-79%) - Perlu perbaikan signifikan
- [ ] **POOR** (<60%) - Perlu perbaikan major

---

## 🐛 BUG REPORT

Jika menemukan bug, catat di sini:

### Bug #1:
**Severity:** ☐ Critical ☐ High ☐ Medium ☐ Low  
**Test Case:** _____  
**Deskripsi:** _____  
**Langkah Reproduksi:**
1. _____
2. _____
3. _____

**Expected:** _____  
**Actual:** _____  
**Screenshot:** [Attach jika ada]

---

### Bug #2:
**Severity:** ☐ Critical ☐ High ☐ Medium ☐ Low  
**Test Case:** _____  
**Deskripsi:** _____  
**Langkah Reproduksi:**
1. _____
2. _____
3. _____

**Expected:** _____  
**Actual:** _____  
**Screenshot:** [Attach jika ada]

---

## 💡 SARAN IMPROVEMENT

Catat saran perbaikan di sini:

1. _____
2. _____
3. _____

---

## ✍️ KESIMPULAN

**Apakah aplikasi siap digunakan?**
- [ ] **YA** - Semua fitur berfungsi dengan baik
- [ ] **TIDAK** - Masih ada bug critical yang harus diperbaiki
- [ ] **DENGAN CATATAN** - Bisa digunakan dengan beberapa limitasi

**Catatan Akhir:**
```
[Tulis kesimpulan testing Anda]
```

---

**Tester:** _____________________  
**Tanggal:** _____________________  
**Tanda Tangan:** _____________________

---

## 📚 LAMPIRAN

### Lampiran A: Nilai Referensi untuk Validasi

**Frekuensi 2.4 GHz, er=4.4, h=1.6mm, Wf=3.0mm:**
- Wf: 3.00 mm
- lf: ≈ 30-35 mm
- a: ≈ 40-50 mm
- wg: ≈ 50-60 mm
- lg: ≈ 50-60 mm
- Ht: ≈ 35-45 mm

### Lampiran B: Browser Versions Tested
- Chrome: _____
- Firefox: _____
- Edge: _____

### Lampiran C: System Specifications
- OS: Windows ___
- RAM: ___ GB
- Processor: _____
- Screen Resolution: _____

---

**END OF TEST SCENARIO**
