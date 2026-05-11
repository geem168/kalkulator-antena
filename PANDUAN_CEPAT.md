# 🚀 PANDUAN CEPAT - KALKULATOR ANTENA MIKROSTRIP

## 📖 APA INI?

Aplikasi web untuk menghitung dimensi antena mikrostrip patch segitiga dan melihat grafik hasil simulasi AWR & CST.

**Analogi Sederhana:**  
Seperti kalkulator BMI, tapi untuk antena! Masukkan spesifikasi → Dapat ukuran antena + grafik performanya.

---

## ⚡ QUICK START (5 MENIT)

### 1. Install Python
- Download: https://python.org/downloads
- ⚠️ **PENTING**: Centang "Add Python to PATH"

### 2. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 3. Jalankan Aplikasi
```bash
python app.py
```

### 4. Buka Browser
```
http://127.0.0.1:5000
```

---

## 🎮 CARA PAKAI (3 LANGKAH)

### Langkah 1: Pilih Frekuensi
Pilih dari dropdown: **1.8, 2.2, 2.3, 2.4, atau 3.3 GHz**

**Contoh Penggunaan:**
- 2.4 GHz → WiFi, Bluetooth
- 1.8 GHz → GSM 1800
- 3.3 GHz → WiMAX

### Langkah 2: Isi Parameter (Opsional)
Biarkan default atau ubah:
- **er** (Konstanta Dielektrik): 4.4 untuk FR-4
- **h** (Tebal Substrat): 1.6 mm
- **Wf** (Lebar Feedline): 3.0 mm

### Langkah 3: Klik "HITUNG"
Tunggu 1-2 detik, hasil akan muncul!

---

## 📊 HASIL YANG DIDAPAT

### ✅ Dimensi Antena (6 Ukuran)
- **Wf** - Lebar feedline
- **lf** - Panjang feedline
- **a** - Panjang sisi segitiga
- **wg** - Lebar ground plane
- **lg** - Panjang ground plane
- **Ht** - Tinggi segitiga

### ✅ Grafik Performa (6 Grafik)
1. **Return Loss AWR** - Seberapa baik antena menerima sinyal
2. **VSWR AWR** - Impedansi matching
3. **Pola Radiasi AWR** - Arah pancaran sinyal
4. **Return Loss CST** - Versi CST
5. **VSWR CST** - Versi CST
6. **Pola Radiasi CST** - Versi CST

### ✅ Visualisasi 3D
Gambar bentuk antena mikrostrip segitiga

---

## 💡 TIPS INTERPRETASI HASIL

### Return Loss (RL)
```
< -10 dB  = ✅ BAGUS (antena bekerja baik)
-5 to -10 = ⚠️ CUKUP (masih bisa dipakai)
> -5 dB   = ❌ BURUK (antena tidak efisien)
```

### VSWR (Voltage Standing Wave Ratio)
```
1.0 - 1.5 = ✅ EXCELLENT
1.5 - 2.0 = ✅ GOOD
2.0 - 3.0 = ⚠️ FAIR
> 3.0     = ❌ POOR
```

### Gain (Pola Radiasi)
```
> 5 dBi   = ✅ HIGH GAIN (penguatan tinggi)
2 - 5 dBi = ✅ MEDIUM GAIN
0 - 2 dBi = ⚠️ LOW GAIN
< 0 dBi   = ❌ LOSS (rugi-rugi)
```

---

## 🧪 TEST CEPAT (5 MENIT)

### Test 1: Perhitungan Default
1. Buka `http://127.0.0.1:5000/calculator`
2. Klik "HITUNG" (tanpa ubah apapun)
3. ✅ Hasil muncul dalam 2 detik
4. ✅ 6 grafik muncul

### Test 2: Ubah Frekuensi
1. Pilih frekuensi: 1.8 GHz
2. Klik "HITUNG"
3. ✅ Dimensi berubah (lebih besar dari 2.4 GHz)
4. ✅ Grafik berubah

### Test 3: Hover Grafik
1. Arahkan mouse ke grafik Return Loss
2. ✅ Tooltip muncul dengan nilai X dan Y

### Test 4: Grafik Polar
1. Scroll ke Pola Radiasi AWR
2. Hover di grafik polar
3. ✅ Tooltip muncul dengan sudut dan gain

### Test 5: Responsive
1. Tekan F12 (Developer Tools)
2. Klik icon mobile (Ctrl+Shift+M)
3. ✅ Layout berubah jadi 1 kolom

**Jika 5 test ini PASS → Aplikasi berfungsi dengan baik! ✅**

---

## 🔍 TROUBLESHOOTING

### ❌ Error: "Python not found"
**Solusi:** Install Python dan centang "Add to PATH"

### ❌ Error: "Module not found"
**Solusi:** 
```bash
python -m pip install -r requirements.txt
```

### ❌ Error: "Address already in use"
**Solusi:** Port 5000 sudah dipakai, ubah di `app.py`:
```python
app.run(debug=True, port=5001)  # Ganti 5000 jadi 5001
```

### ❌ Grafik tidak muncul
**Solusi:** 
1. Cek koneksi internet (Chart.js dari CDN)
2. Cek console browser (F12) untuk error
3. Pastikan file data ada di folder `/static/File Grafik/`

### ❌ Hasil perhitungan tidak muncul
**Solusi:**
1. Cek console browser (F12)
2. Pastikan frekuensi yang dipilih ada datanya
3. Refresh halaman (F5)

---

## 📁 STRUKTUR FILE PENTING

```
TA-RISWAN/
├── app.py                    ← OTAK APLIKASI (jangan hapus!)
├── requirements.txt          ← Daftar library
├── templates/
│   ├── landing.html         ← Halaman depan
│   └── index.html           ← Halaman kalkulator
├── static/
│   ├── css/style.css        ← Desain
│   ├── js/calculator.js     ← Logika frontend
│   └── File Grafik/         ← DATA GRAFIK (penting!)
│       ├── AWR/
│       └── CST/
└── awr/                      ← DATA GAIN AWR (penting!)
```

**⚠️ JANGAN HAPUS:**
- Folder `static/File Grafik/`
- Folder `awr/`
- File `app.py`
- File `requirements.txt`

---

## 🎯 FITUR UNGGULAN

### 1. Auto-Update Grafik
Ubah frekuensi → Grafik otomatis update (tanpa klik HITUNG lagi)

### 2. Interaktif
Hover di grafik → Lihat nilai detail

### 3. Responsive
Bisa dibuka di HP, tablet, laptop

### 4. Dual Simulation
Bandingkan hasil AWR vs CST

### 5. Real-time Calculation
Perhitungan cepat tanpa reload halaman

---

## 📚 REFERENSI CEPAT

### Frekuensi yang Tersedia
| Frekuensi | Aplikasi |
|-----------|----------|
| 1.8 GHz   | GSM 1800 |
| 2.2 GHz   | Bluetooth, ZigBee |
| 2.3 GHz   | WiMAX |
| 2.4 GHz   | WiFi, Bluetooth |
| 3.3 GHz   | WiMAX |

### Bahan Substrat Default
| Parameter | Nilai | Keterangan |
|-----------|-------|------------|
| Bahan     | FR-4  | Fiberglass |
| er        | 4.4   | Konstanta dielektrik |
| h         | 1.6 mm | Tebal substrat |
| t         | 0.035 mm | Tebal tembaga |
| Z0        | 50 Ohm | Impedansi |

### Rumus Utama
```
a = (2c) / (3f√εr)     → Panjang sisi segitiga
lf = λg / 2            → Panjang feedline
wg = a + 6h            → Lebar ground plane
Ht = (√3/2) × a        → Tinggi segitiga
lg = Ht + 6h           → Panjang ground plane
```

---

## 🎓 UNTUK PRESENTASI

### Poin-poin Penting:
1. **Tujuan:** Mempermudah desain antena mikrostrip
2. **Input:** Frekuensi, er, h → **Output:** 6 dimensi + 6 grafik
3. **Keunggulan:** 
   - Perhitungan otomatis
   - Visualisasi interaktif
   - Perbandingan AWR vs CST
4. **Teknologi:** Python Flask + JavaScript + Chart.js
5. **Hasil:** Aplikasi web yang user-friendly

### Demo Flow:
1. Buka landing page → Jelaskan fitur
2. Klik "Buka Kalkulator"
3. Pilih frekuensi 2.4 GHz → Klik "HITUNG"
4. Tunjukkan hasil dimensi
5. Hover di grafik → Tunjukkan interaktivitas
6. Ubah frekuensi → Tunjukkan auto-update
7. Buka di mobile view → Tunjukkan responsive

---

## 📞 KONTAK

**Pembuat:** Riswan Amin Sitorus  
**NIM:** 190402005  
**Proyek:** Tugas Akhir - Kalkulator Antena Mikrostrip Patch Segitiga

---

## ✅ CHECKLIST SEBELUM PRESENTASI

- [ ] Python terinstall
- [ ] Dependencies terinstall
- [ ] Server berjalan tanpa error
- [ ] Semua grafik muncul
- [ ] Test di browser Chrome/Firefox/Edge
- [ ] Test responsive (mobile view)
- [ ] Siapkan backup (screenshot hasil)
- [ ] Koneksi internet stabil (untuk Chart.js CDN)

---

## 🎉 SELAMAT!

Aplikasi Anda sudah siap digunakan!

**Next Steps:**
1. ✅ Testing manual (lihat `TEST_SCENARIO_MANUAL.md`)
2. ✅ Dokumentasi lengkap (lihat `DOKUMENTASI_PROYEK.md`)
3. ✅ Presentasi/Demo
4. ✅ Deployment (opsional: Vercel, Heroku, dll)

**Good luck! 🚀**
