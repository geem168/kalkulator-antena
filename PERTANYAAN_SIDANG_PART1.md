# 🎓 PERTANYAAN SIDANG - PERSPEKTIF DOSEN ELEKTRO (PART 1)

## **KATEGORI 1: DASAR TEORI ANTENA MIKROSTRIP**

### **Pertanyaan 1: Prinsip Kerja Antena Mikrostrip**
**Dosen:** "Saudara Riswan, jelaskan bagaimana prinsip kerja antena mikrostrip patch segitiga ini meradiasikan gelombang elektromagnetik?"

**Jawaban yang Diharapkan:**
- Antena mikrostrip bekerja berdasarkan **cavity model** atau **transmission line model**
- Patch konduktor di atas substrat dielektrik menciptakan **resonansi** pada frekuensi tertentu
- Medan elektromagnetik terbentuk antara patch dan ground plane
- **Fringing fields** di tepi patch meradiasikan gelombang ke ruang bebas
- Untuk patch segitiga, radiasi utama dari **tepi-tepi segitiga** yang bertindak sebagai slot radiator
- Pola radiasi broadside (tegak lurus terhadap patch)

---

### **Pertanyaan 2: Mengapa Memilih Bentuk Segitiga?**
**Dosen:** "Apa keunggulan patch segitiga dibanding rectangular atau circular? Mengapa tidak pakai rectangular saja yang lebih umum?"

**Jawaban yang Diharapkan:**
- **Bandwidth lebih lebar** dibanding rectangular pada dimensi yang sama
- **Pola radiasi lebih terarah** karena geometri segitiga
- **Impedansi matching lebih mudah** dengan pemilihan titik feed yang tepat
- **Ukuran lebih kompak** untuk frekuensi yang sama
- **Cross-polarization lebih rendah**
- Cocok untuk aplikasi yang membutuhkan **circular polarization** (dengan modifikasi)
- Namun kekurangannya: **fabrikasi lebih sulit** dan **gain sedikit lebih rendah**

---

### **Pertanyaan 3: Konstanta Dielektrik Efektif**
**Dosen:** "Saya lihat di rumus Anda ada εeff (epsilon efektif). Mengapa tidak langsung pakai εr substrat? Apa bedanya?"

**Jawaban yang Diharapkan:**
```
εeff = (εr + 1)/2 + (εr - 1)/2 × (1/√(1 + 12h/Wf))
```

- **εr** adalah konstanta dielektrik substrat (FR-4 = 4.4)
- **εeff** adalah konstanta dielektrik efektif yang **lebih kecil** dari εr
- Perbedaan karena medan elektromagnetik **tidak sepenuhnya** berada di dalam substrat
- Sebagian medan berada di **udara** (εr = 1) di atas patch
- εeff memperhitungkan **fringing effect** ini
- Nilai εeff biasanya antara 1 dan εr
- Untuk FR-4 (εr=4.4), εeff ≈ 3.2 - 3.8 tergantung geometri
- εeff mempengaruhi **panjang gelombang guided** (λg) dan dimensi patch

---

### **Pertanyaan 4: Rumus Panjang Sisi Segitiga**
**Dosen:** "Dari mana rumus a = (2c)/(3f√εr) ini? Jelaskan derivasinya!"

**Jawaban yang Diharapkan:**
- Untuk patch segitiga equilateral, **keliling efektif** ≈ 3a
- Kondisi resonansi: keliling ≈ **1 panjang gelombang** dalam substrat
- λ₀ = c/f (panjang gelombang di ruang bebas)
- λg = λ₀/√εr (panjang gelombang dalam substrat)
- Untuk resonansi: 3a ≈ 2λg (faktor 2 karena mode resonansi)
- 3a = 2 × (c/f)/√εr
- a = (2c)/(3f√εr)
- Ini adalah **pendekatan first-order**, dalam praktik perlu **koreksi** karena fringing effect
- Rumus lebih akurat menggunakan εeff, bukan εr

---

### **Pertanyaan 5: Feedline dan Impedansi**
**Dosen:** "Mengapa lebar feedline (Wf) 3 mm? Bagaimana menghitung impedansi karakteristik feedline?"

**Jawaban yang Diharapkan:**

**Impedansi Karakteristik Microstrip:**
```
Untuk W/h < 1:
Z0 = (60/√εeff) × ln(8h/W + W/4h)

Untuk W/h > 1:
Z0 = (120π)/(√εeff × [W/h + 1.393 + 0.667×ln(W/h + 1.444)])
```

**Untuk Wf = 3 mm, h = 1.6 mm:**
- W/h = 3/1.6 = 1.875 > 1
- εeff ≈ 3.2 (untuk microstrip line)
- Z0 ≈ **50 Ohm** (target impedansi)

**Pemilihan Wf:**
- Target: **50 Ohm** (standar RF system)
- Wf terlalu kecil → impedansi tinggi, losses tinggi
- Wf terlalu besar → impedansi rendah, radiasi spurious
- Wf = 3 mm adalah **optimal** untuk FR-4 1.6 mm

---

## **KATEGORI 2: PARAMETER PERFORMA ANTENA**

### **Pertanyaan 6: Return Loss dan VSWR**
**Dosen:** "Jelaskan hubungan antara Return Loss dan VSWR! Mengapa kita perlu dua parameter ini?"

**Jawaban yang Diharapkan:**

**Return Loss (RL):**
- RL = -20 log₁₀|Γ| (dalam dB)
- Γ = koefisien refleksi = (ZL - Z0)/(ZL + Z0)
- Mengukur **seberapa banyak daya yang dipantulkan**
- RL < -10 dB → **bagus** (90% daya diterima)
- RL < -20 dB → **excellent** (99% daya diterima)

**VSWR:**
- VSWR = (1 + |Γ|)/(1 - |Γ|)
- Mengukur **rasio tegangan maksimum dan minimum** pada transmission line
- VSWR = 1 → **perfect match** (tidak ada refleksi)
- VSWR < 2 → **acceptable** untuk kebanyakan aplikasi

**Hubungan:**
- RL = -10 dB → VSWR = 1.92
- RL = -15 dB → VSWR = 1.43
- RL = -20 dB → VSWR = 1.22

**Mengapa dua parameter?**
- RL lebih sensitif untuk **matching yang baik** (nilai besar)
- VSWR lebih intuitif untuk **engineer** (mendekati 1 = bagus)
- Keduanya memberikan **perspektif berbeda** pada impedance matching

---

### **Pertanyaan 7: Bandwidth Antena**
**Dosen:** "Berapa bandwidth antena Anda? Bagaimana cara menghitung atau mengukurnya?"

**Jawaban yang Diharapkan:**

**Definisi Bandwidth:**
- Bandwidth = rentang frekuensi dimana **RL < -10 dB** (atau VSWR < 2)
- Biasanya dinyatakan dalam **persentase** dari frekuensi tengah

**Cara Menghitung:**
```
BW% = (f_high - f_low) / f_center × 100%
```

**Dari Grafik:**
- Lihat grafik Return Loss
- Tentukan f_low dan f_high dimana RL = -10 dB
- Contoh: f_low = 2.35 GHz, f_high = 2.45 GHz, f_center = 2.4 GHz
- BW = (2.45 - 2.35)/2.4 × 100% = **4.17%**

**Faktor yang Mempengaruhi:**
- **Tebal substrat (h)** → h lebih besar = BW lebih lebar
- **Konstanta dielektrik (εr)** → εr lebih kecil = BW lebih lebar
- **Bentuk patch** → segitiga > rectangular
- **Teknik feeding** → aperture coupling > microstrip feed

**Typical:**
- Antena mikrostrip: **2-5%** (narrowband)
- Untuk wideband: perlu teknik khusus (stacked patch, parasitic elements)

---

### **Pertanyaan 8: Gain dan Directivity**
**Dosen:** "Saya lihat di grafik pola radiasi ada nilai gain dalam dBi. Apa bedanya gain dengan directivity? Berapa efisiensi antena Anda?"

**Jawaban yang Diharapkan:**

**Directivity (D):**
- Kemampuan antena **mengarahkan** radiasi ke arah tertentu
- Tidak memperhitungkan **losses**
- D = 4π × (radiasi maksimum) / (total radiasi)

**Gain (G):**
- Gain = Directivity × Efisiensi
- G = η × D
- Memperhitungkan **semua losses** (conductor, dielectric, mismatch)
- Dinyatakan dalam **dBi** (relatif terhadap isotropic)

**Efisiensi (η):**
```
η = P_radiated / P_input
η = G / D
```

**Dari Data:**
- Jika gain = 5 dBi (linear: 3.16)
- Directivity ≈ 6-7 dBi (estimasi untuk patch)
- Efisiensi η ≈ 70-80% (typical untuk mikrostrip)

**Losses:**
- **Conductor loss** (tembaga tidak perfect conductor)
- **Dielectric loss** (tan δ dari FR-4 ≈ 0.02)
- **Surface wave loss** (sebagian daya terperangkap dalam substrat)
- **Mismatch loss** (dari impedance mismatch)

---

### **Pertanyaan 9: Pola Radiasi**
**Dosen:** "Jelaskan pola radiasi antena Anda! Apa itu main lobe, side lobe, dan HPBW?"

**Jawaban yang Diharapkan:**

**Main Lobe:**
- Lobus utama dengan **radiasi maksimum**
- Untuk patch: arah **broadside** (θ = 0°, tegak lurus patch)
- Main lobe magnitude = **gain maksimum** (dBi)
- Main lobe direction = arah gain maksimum

**Side Lobe:**
- Lobus samping dengan radiasi **lebih kecil**
- **Tidak diinginkan** (interferensi, waste power)
- Side Lobe Level (SLL) = perbedaan antara main lobe dan side lobe terbesar
- SLL < -10 dB → acceptable
- SLL < -20 dB → good

**HPBW (Half Power Beamwidth):**
- Lebar sudut dimana gain turun **3 dB** dari maksimum
- Disebut juga **3-dB beamwidth**
- Mengukur **seberapa terarah** antena
- HPBW kecil → antena sangat directional
- Untuk patch: HPBW ≈ **70-90°** (E-plane dan H-plane)

**Front-to-Back Ratio:**
- Rasio radiasi ke depan vs ke belakang
- F/B > 10 dB → good
- Patch dengan ground plane: F/B ≈ 15-25 dB

---

**[Lanjut ke PART 2...]**
