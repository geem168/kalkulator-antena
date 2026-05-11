# 📡 Kalkulator Antena Mikrostrip Patch Segitiga

> Aplikasi web untuk menghitung dimensi antena mikrostrip dan visualisasi hasil simulasi AWR & CST

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.1.2-green.svg)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 Tentang Proyek

Aplikasi web interaktif untuk membantu mahasiswa, dosen, dan engineer dalam mendesain antena mikrostrip patch segitiga. Aplikasi ini menyediakan:

- ✅ **Kalkulator Otomatis** - Hitung 6 dimensi antena secara instan
- ✅ **Visualisasi Grafik** - Return Loss, VSWR, dan Pola Radiasi
- ✅ **Dual Simulation** - Perbandingan hasil AWR dan CST
- ✅ **Interaktif** - Grafik dengan tooltip dan hover effects
- ✅ **Responsive** - Bisa diakses dari desktop, tablet, dan mobile

**Pembuat:** Riswan Amin Sitorus (NIM 190402005)  
**Institusi:** [Nama Universitas]  
**Tahun:** 2025

---

## 🚀 Quick Start

### 1. Install Python
Download dan install Python 3.8+ dari [python.org](https://python.org/downloads)

⚠️ **Penting:** Centang "Add Python to PATH" saat instalasi

### 2. Clone/Download Proyek
```bash
git clone https://github.com/username/TA-RISWAN.git
cd TA-RISWAN
```

### 3. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Jalankan Aplikasi
```bash
python app.py
```

### 5. Buka Browser
```
http://127.0.0.1:5000
```

---

## 📸 Screenshot

### Landing Page
![Landing Page](docs/screenshot-landing.png)

### Kalkulator
![Kalkulator](docs/screenshot-calculator.png)

### Grafik Interaktif
![Grafik](docs/screenshot-graphs.png)

---

## 🎮 Cara Penggunaan

### Langkah 1: Pilih Frekuensi
Pilih dari 5 opsi: **1.8, 2.2, 2.3, 2.4, atau 3.3 GHz**

### Langkah 2: Isi Parameter
- **er** (Konstanta Dielektrik): Default 4.4 untuk FR-4
- **h** (Tebal Substrat): Default 1.6 mm
- **Wf** (Lebar Feedline): Default 3.0 mm

### Langkah 3: Klik "HITUNG"
Hasil akan muncul dalam 1-2 detik!

### Output yang Didapat:
- **6 Dimensi Antena:** Wf, lf, a, wg, lg, Ht
- **6 Grafik Performa:** Return Loss, VSWR, Pola Radiasi (AWR & CST)
- **Visualisasi 3D:** Gambar bentuk antena

---

## 🛠️ Teknologi

### Backend
- **Python 3.14** - Bahasa pemrograman
- **Flask 3.1.2** - Web framework
- **Matplotlib 3.10.8** - Plotting library
- **NumPy 2.4.3** - Numerical computing
- **Pandas 2.3.3** - Data manipulation

### Frontend
- **HTML5** - Struktur
- **CSS3** - Styling dengan animasi
- **JavaScript (ES6+)** - Interaktivitas
- **Chart.js 4.4.6** - Grafik interaktif

---

## 📁 Struktur Proyek

```
TA-RISWAN/
├── 📄 app.py                      # Backend Flask
├── 📄 requirements.txt            # Dependencies
├── 📄 vercel.json                 # Config deployment
│
├── 📁 templates/                  # HTML templates
│   ├── landing.html              # Halaman intro
│   └── index.html                # Halaman kalkulator
│
├── 📁 static/                     # Static files
│   ├── css/style.css             # Styling
│   ├── js/calculator.js          # Frontend logic
│   ├── img/                      # Images
│   └── File Grafik/              # Data simulasi
│       ├── AWR/                  # Data AWR
│       └── CST/                  # Data CST
│
├── 📁 awr/                        # Data gain AWR
│   ├── 1,8/
│   ├── 2,2/
│   ├── 2,3/
│   ├── 2,4/
│   └── 3,3/
│
├── 📁 api/                        # Vercel deployment
│   └── index.py
│
└── 📁 docs/                       # Dokumentasi
    ├── DOKUMENTASI_PROYEK.md     # Dokumentasi lengkap
    ├── TEST_SCENARIO_MANUAL.md   # Test cases
    ├── PANDUAN_CEPAT.md          # Quick guide
    └── CHECKLIST_PRESENTASI.md   # Presentation checklist
```

---

## 🧮 Rumus Perhitungan

Aplikasi menggunakan rumus standar antena mikrostrip:

```
1. a = (2c) / (3f√εr)              # Panjang sisi segitiga
2. εeff = (εr+1)/2 + (εr-1)/2 × (1/√(1+12h/Wf))  # Konstanta efektif
3. λg = c / (f√εeff)               # Panjang gelombang
4. lf = λg / 2                     # Panjang feedline
5. wg = a + 6h                     # Lebar ground plane
6. Ht = (√3/2) × a                 # Tinggi segitiga
7. lg = Ht + 6h                    # Panjang ground plane
```

**Referensi:**
- Balanis, C. A. (2016). *Antenna Theory: Analysis and Design*
- Garg, R., et al. (2001). *Microstrip Antenna Design Handbook*

---

## 🌐 API Endpoints

| Endpoint | Method | Deskripsi |
|----------|--------|-----------|
| `/` | GET | Landing page |
| `/calculator` | GET/POST | Halaman kalkulator |
| `/api/calculator` | POST | API perhitungan |
| `/api/graph-data` | GET | Data grafik RL/VSWR |
| `/api/awr-polar-data` | GET | Data pola radiasi AWR |
| `/api/awr-polar-plot` | GET | Gambar pola radiasi AWR |
| `/api/cst-polar-data` | GET | Data pola radiasi CST |
| `/api/cst-polar-plot` | GET | Gambar pola radiasi CST |

---

## 🧪 Testing

### Quick Test (5 Menit)
```bash
# 1. Jalankan aplikasi
python app.py

# 2. Buka browser
http://127.0.0.1:5000/calculator

# 3. Klik "HITUNG" (tanpa ubah apapun)
# ✅ Hasil muncul dalam 2 detik

# 4. Hover di grafik
# ✅ Tooltip muncul

# 5. Ubah frekuensi
# ✅ Grafik auto-update
```

### Full Testing
Lihat dokumentasi lengkap di [`TEST_SCENARIO_MANUAL.md`](TEST_SCENARIO_MANUAL.md)

**20 Test Cases** mencakup:
- Akses halaman
- Perhitungan dengan berbagai input
- Interaksi grafik
- Responsive design
- Browser compatibility
- Error handling
- Performance

---

## 📚 Dokumentasi

| File | Deskripsi |
|------|-----------|
| [`DOKUMENTASI_PROYEK.md`](DOKUMENTASI_PROYEK.md) | Dokumentasi lengkap proyek |
| [`TEST_SCENARIO_MANUAL.md`](TEST_SCENARIO_MANUAL.md) | 20 test cases detail |
| [`PANDUAN_CEPAT.md`](PANDUAN_CEPAT.md) | Quick start guide |
| [`CHECKLIST_PRESENTASI.md`](CHECKLIST_PRESENTASI.md) | Checklist untuk presentasi |

---

## 💡 Fitur Unggulan

### 1. Auto-Update Grafik
Ubah frekuensi → Grafik otomatis update tanpa reload

### 2. Interaktif
Hover di grafik → Lihat nilai detail dengan tooltip

### 3. Responsive Design
Tampilan otomatis menyesuaikan layar (desktop/tablet/mobile)

### 4. Dual Simulation
Bandingkan hasil simulasi AWR vs CST

### 5. Real-time Calculation
Perhitungan cepat tanpa reload halaman (AJAX)

---

## 🎓 Aplikasi Frekuensi

| Frekuensi | Aplikasi |
|-----------|----------|
| 1.8 GHz   | GSM 1800, DCS |
| 2.2 GHz   | Bluetooth, ZigBee |
| 2.3 GHz   | WiMAX, LTE |
| 2.4 GHz   | WiFi (802.11b/g/n), Bluetooth |
| 3.3 GHz   | WiMAX, 5G |

---

## 🔧 Troubleshooting

### ❌ Error: "Python not found"
**Solusi:** Install Python dan centang "Add to PATH"

### ❌ Error: "Module not found"
**Solusi:** 
```bash
python -m pip install -r requirements.txt
```

### ❌ Grafik tidak muncul
**Solusi:** 
1. Cek koneksi internet (Chart.js dari CDN)
2. Cek console browser (F12) untuk error
3. Pastikan file data ada di `/static/File Grafik/`

### ❌ Port 5000 sudah dipakai
**Solusi:** Ubah port di `app.py`:
```python
app.run(debug=True, port=5001)
```

---

## 🚀 Deployment

### Vercel (Recommended)
```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel
```

### Heroku
```bash
# Install Heroku CLI
# Buat Procfile:
echo "web: gunicorn app:app" > Procfile

# Deploy
heroku create
git push heroku main
```

### PythonAnywhere
1. Upload folder proyek
2. Setup virtual environment
3. Configure WSGI file
4. Reload web app

---

## 📊 Interpretasi Hasil

### Return Loss (RL)
```
< -10 dB  = ✅ BAGUS (antena bekerja baik)
-5 to -10 = ⚠️ CUKUP (masih bisa dipakai)
> -5 dB   = ❌ BURUK (antena tidak efisien)
```

### VSWR
```
1.0 - 1.5 = ✅ EXCELLENT
1.5 - 2.0 = ✅ GOOD
2.0 - 3.0 = ⚠️ FAIR
> 3.0     = ❌ POOR
```

### Gain
```
> 5 dBi   = ✅ HIGH GAIN
2 - 5 dBi = ✅ MEDIUM GAIN
0 - 2 dBi = ⚠️ LOW GAIN
< 0 dBi   = ❌ LOSS
```

---

## 🤝 Kontribusi

Kontribusi sangat diterima! Silakan:

1. Fork repository
2. Buat branch baru (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

---

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Kontak

**Riswan Amin Sitorus**  
NIM: 190402005  
Email: [email@example.com]  
LinkedIn: [linkedin.com/in/riswan-sitorus]  
GitHub: [github.com/riswan-sitorus]

---

## 🙏 Acknowledgments

- Dosen Pembimbing: [Nama Dosen]
- Universitas: [Nama Universitas]
- Referensi: Balanis, Garg, et al.
- Tools: AWR Microwave Office, CST Studio Suite
- Libraries: Flask, Matplotlib, Chart.js

---

## 📈 Roadmap

### Version 1.0 (Current) ✅
- [x] Kalkulator dimensi antena
- [x] Visualisasi grafik AWR & CST
- [x] Responsive design
- [x] Interaktif grafik

### Version 1.1 (Planned)
- [ ] Export hasil ke PDF
- [ ] Tambah frekuensi lain
- [ ] Database material substrat
- [ ] Optimasi otomatis

### Version 2.0 (Future)
- [ ] Support array antena
- [ ] Bentuk patch lain (circular, rectangular)
- [ ] Integrasi dengan simulator online
- [ ] User authentication

---

## ⭐ Star History

Jika proyek ini membantu Anda, berikan ⭐ di GitHub!

---

## 📞 Support

Jika ada pertanyaan atau masalah:

1. Baca dokumentasi di folder `docs/`
2. Cek [Issues](https://github.com/username/TA-RISWAN/issues)
3. Buat issue baru jika belum ada
4. Atau hubungi via email

---

**Made with ❤️ by Riswan Amin Sitorus**

**© 2025 - Kalkulator Antena Mikrostrip Patch Segitiga**
