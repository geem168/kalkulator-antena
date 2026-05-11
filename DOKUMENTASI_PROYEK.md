# 📡 DOKUMENTASI PROYEK KALKULATOR ANTENA MIKROSTRIP PATCH SEGITIGA

## 🎯 APA ITU PROYEK INI?

Proyek ini adalah **aplikasi web kalkulator** yang membantu mahasiswa, dosen, dan engineer untuk menghitung dimensi antena mikrostrip berbentuk segitiga. Aplikasi ini juga menampilkan grafik-grafik hasil simulasi dari software AWR dan CST untuk melihat performa antena.

### 🤔 Analogi Sederhana:
Bayangkan Anda ingin membuat antena WiFi sendiri. Anda perlu tahu:
- Berapa panjangnya?
- Berapa lebarnya?
- Bahan apa yang dipakai?

Aplikasi ini seperti **kalkulator pintar** yang:
1. Anda masukkan spesifikasi yang diinginkan (frekuensi, bahan)
2. Aplikasi menghitung semua ukuran yang diperlukan
3. Aplikasi menampilkan grafik performa antena

---

## 🏗️ STRUKTUR PROYEK

```
TA-RISWAN/
│
├── 📄 app.py                    # Otak aplikasi (backend Flask)
├── 📄 requirements.txt          # Daftar library yang dibutuhkan
├── 📄 plot_cst_interactive.py   # Script untuk plot grafik CST (opsional)
│
├── 📁 templates/                # Halaman web (HTML)
│   ├── landing.html            # Halaman depan/intro
│   └── index.html              # Halaman kalkulator utama
│
├── 📁 static/                   # File statis (CSS, JS, gambar, data)
│   ├── css/style.css           # Desain tampilan
│   ├── js/calculator.js        # Logika interaksi pengguna
│   ├── img/                    # Gambar visualisasi antena
│   └── File Grafik/            # Data grafik simulasi
│       ├── AWR/                # Data dari software AWR
│       └── CST/                # Data dari software CST
│
├── 📁 awr/                      # Data gain AWR
│   ├── 1,8/
│   ├── 2,2/
│   ├── 2,3/
│   ├── 2,4/
│   └── 3,3/
│
└── 📁 api/                      # Untuk deployment Vercel
    └── index.py
```

---

## 🔧 TEKNOLOGI YANG DIGUNAKAN

### Backend (Server):
- **Python 3.14** - Bahasa pemrograman
- **Flask** - Framework web untuk membuat server
- **Matplotlib** - Library untuk membuat grafik
- **NumPy** - Library untuk perhitungan matematika
- **Pandas** - Library untuk mengolah data

### Frontend (Tampilan):
- **HTML** - Struktur halaman web
- **CSS** - Desain dan styling
- **JavaScript** - Interaksi dinamis
- **Chart.js** - Library untuk grafik interaktif

---

## 🎨 FITUR-FITUR APLIKASI

### 1️⃣ **Halaman Landing (Intro)**
- Penjelasan singkat tentang aplikasi
- Statistik fitur (5 opsi frekuensi, 3 input utama, 7 output ukuran)
- Tombol untuk masuk ke kalkulator

### 2️⃣ **Kalkulator Antena**
**Input yang bisa dimasukkan:**
- **Frekuensi** (1.8, 2.2, 2.3, 2.4, 3.3 GHz) - Pilih frekuensi kerja antena
- **Konstanta Dielektrik (er)** - Nilai bahan substrat (default: 4.4 untuk FR-4)
- **Tebal Substrat (h)** - Ketebalan bahan dalam mm (default: 1.6 mm)
- **Lebar Feedline (Wf)** - Lebar jalur penghantar (default: 3.0 mm)

**Output yang dihasilkan:**
- **Wf** - Lebar feedline (mm)
- **lf** - Panjang feedline (mm)
- **a** - Panjang sisi segitiga (mm)
- **wg** - Lebar ground plane (mm)
- **lg** - Panjang ground plane (mm)
- **Ht** - Tinggi segitiga (mm)

### 3️⃣ **Visualisasi Grafik**

**Grafik Return Loss (AWR & CST)**
- Menunjukkan seberapa baik antena menerima sinyal
- Nilai bagus: di bawah -10 dB
- Semakin rendah = semakin bagus

**Grafik VSWR (AWR & CST)**
- Menunjukkan impedansi matching antena
- Nilai bagus: mendekati 1
- Nilai ideal: 1.0 - 2.0

**Pola Radiasi Polar (AWR & CST)**
- Menunjukkan arah pancaran sinyal antena
- Bentuk seperti radar
- Menunjukkan gain (penguatan) antena dalam dBi

### 4️⃣ **Visualisasi 3D Antena**
- Gambar ilustrasi bentuk antena mikrostrip segitiga
- Membantu memahami struktur fisik antena

---

## 🧮 RUMUS PERHITUNGAN

Aplikasi menggunakan rumus-rumus berikut:

```
1. a = (2 × c) / (3 × f × √εr)
   - a: panjang sisi segitiga
   - c: kecepatan cahaya (3×10⁸ m/s)
   - f: frekuensi (Hz)
   - εr: konstanta dielektrik

2. εeff = (εr + 1)/2 + (εr - 1)/2 × (1/√(1 + 12h/Wf))
   - εeff: konstanta dielektrik efektif

3. λg = c / (f × √εeff)
   - λg: panjang gelombang pada substrat

4. lf = λg / 2
   - lf: panjang feedline

5. wg = a + 6h
   - wg: lebar ground plane

6. Ht = (√3/2) × a
   - Ht: tinggi segitiga

7. lg = Ht + 6h
   - lg: panjang ground plane
```

---

## 🔄 ALUR KERJA APLIKASI

```
┌─────────────────┐
│  User membuka   │
│  browser        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Landing Page   │ ← Halaman intro
│  (/)            │
└────────┬────────┘
         │ Klik "Buka Kalkulator"
         ▼
┌─────────────────┐
│  Halaman        │
│  Kalkulator     │ ← Form input
│  (/calculator)  │
└────────┬────────┘
         │
         │ User mengisi form:
         │ - Pilih frekuensi
         │ - Isi er, h, wf
         │
         ▼
┌─────────────────┐
│  Klik "HITUNG"  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  JavaScript     │
│  kirim data ke  │ ← AJAX Request
│  server         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Flask Server   │
│  (app.py)       │ ← Proses perhitungan
│  - Terima data  │
│  - Hitung rumus │
│  - Kirim hasil  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  JavaScript     │
│  tampilkan:     │
│  - Hasil hitung │ ← Update UI
│  - Grafik RL    │
│  - Grafik VSWR  │
│  - Pola Radiasi │
└─────────────────┘
```

---

## 📊 SUMBER DATA GRAFIK

### Data AWR (Advanced Wave Research)
- Lokasi: `/awr/` dan `/static/File Grafik/AWR/`
- Format: File `.txt` dengan kolom data terpisah tab/spasi
- Berisi: Data Return Loss, VSWR, dan Pola Radiasi

### Data CST (Computer Simulation Technology)
- Lokasi: `/static/File Grafik/CST/`
- Format: File `.txt` dengan kolom data terpisah tab/spasi
- Berisi: Data Return Loss, VSWR, dan Pola Radiasi

**Struktur Folder Data:**
```
static/File Grafik/
├── AWR/
│   ├── 1,8/
│   │   ├── RETURN LOSS.txt
│   │   ├── VSWR.txt
│   │   └── POLA RADIASI DAN GAIN.txt
│   ├── 2,2/
│   ├── 2,3/
│   ├── 2,4/
│   └── 3,3/
└── CST/
    ├── 1.8/
    ├── 2.2/
    ├── 2.3/
    ├── 2.4/
    └── 3,3/
```

---

## 🌐 API ENDPOINTS

Aplikasi menyediakan beberapa endpoint API:

### 1. **GET /** - Landing Page
- Menampilkan halaman intro

### 2. **GET/POST /calculator** - Halaman Kalkulator
- GET: Menampilkan form
- POST: Menghitung dan menampilkan hasil

### 3. **POST /api/calculator** - API Perhitungan
- Input: freq, er, h, wf (form data)
- Output: JSON dengan hasil perhitungan

### 4. **GET /api/graph-data** - Data Grafik RL/VSWR
- Parameter: source (awr/cst), kind (rl/vswr), freq
- Output: JSON dengan array data [x, y]

### 5. **GET /api/awr-polar-data** - Data Pola Radiasi AWR
- Parameter: freq
- Output: JSON dengan data polar dan statistik

### 6. **GET /api/awr-polar-plot** - Gambar Pola Radiasi AWR
- Parameter: freq
- Output: SVG image

### 7. **GET /api/cst-polar-data** - Data Pola Radiasi CST
- Parameter: freq
- Output: JSON dengan data polar dan statistik

### 8. **GET /api/cst-polar-plot** - Gambar Pola Radiasi CST
- Parameter: freq
- Output: SVG image

---

## 🎓 KONTEKS AKADEMIK

**Pembuat:** Riswan Amin Sitorus (NIM 190402005)

**Tujuan Proyek:**
- Tugas Akhir (TA) untuk mendesain antena mikrostrip
- Memudahkan perhitungan dimensi antena
- Visualisasi hasil simulasi AWR dan CST
- Membandingkan hasil simulasi dari dua software

**Manfaat:**
- Mempercepat proses desain antena
- Mengurangi kesalahan perhitungan manual
- Visualisasi interaktif untuk presentasi
- Dokumentasi hasil simulasi

---

## 💡 TIPS PENGGUNAAN

1. **Pilih Frekuensi Sesuai Kebutuhan:**
   - 1.8 GHz: GSM 1800
   - 2.2 GHz: Bluetooth, ZigBee
   - 2.3 GHz: WiMAX
   - 2.4 GHz: WiFi, Bluetooth
   - 3.3 GHz: WiMAX

2. **Gunakan Nilai Default untuk FR-4:**
   - er = 4.4
   - h = 1.6 mm
   - Wf = 3.0 mm

3. **Interpretasi Grafik:**
   - Return Loss < -10 dB = Bagus
   - VSWR 1.0 - 2.0 = Ideal
   - Gain > 0 dBi = Antena memiliki penguatan

4. **Bandingkan AWR vs CST:**
   - Lihat perbedaan hasil simulasi
   - Validasi desain dengan dua software

---

## 🚀 CARA MENJALANKAN

### Langkah 1: Install Python
- Download dari python.org
- Versi minimal: Python 3.8+

### Langkah 2: Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### Langkah 3: Jalankan Aplikasi
```bash
python app.py
```

### Langkah 4: Buka Browser
```
http://127.0.0.1:5000
```

---

## 🔒 KEAMANAN & BATASAN

**Mode Development:**
- Aplikasi berjalan dalam mode debug
- Tidak untuk production/deployment publik
- Hanya untuk testing lokal

**Batasan:**
- Frekuensi terbatas pada 5 pilihan
- Data grafik harus tersedia di folder
- Tidak ada validasi input yang kompleks

---

## 📝 CATATAN TEKNIS

### Caching
- Grafik CST polar di-cache untuk performa
- Menggunakan `@functools.lru_cache`

### Error Handling
- File tidak ditemukan → Tampilkan pesan error
- Input tidak valid → Kembalikan error 400
- Data kosong → Tampilkan placeholder

### Responsiveness
- Desain responsive untuk mobile dan desktop
- Menggunakan CSS Grid dan Flexbox
- Breakpoint: 860px, 640px, 520px

---

## 🎨 DESAIN UI/UX

**Warna Utama:**
- Accent: #1f7a8c (Biru tosca)
- Accent Deep: #0d3b66 (Biru tua)
- Sun: #f4d35e (Kuning)
- Paper: #f7f8fb (Abu-abu terang)

**Tipografi:**
- Font: Futura, Century Gothic, Franklin Gothic

**Animasi:**
- Float in, Rise, Fade up
- Durasi: 600-700ms
- Easing: ease-out

---

## 📚 REFERENSI

- Balanis, C. A. (2016). Antenna Theory: Analysis and Design
- Garg, R., et al. (2001). Microstrip Antenna Design Handbook
- AWR Microwave Office Documentation
- CST Studio Suite Documentation

---

**Terakhir diupdate:** 2025
**Versi:** 1.0.0
