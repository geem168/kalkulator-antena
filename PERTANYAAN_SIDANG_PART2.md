# 🎓 PERTANYAAN SIDANG - PERSPEKTIF DOSEN ELEKTRO (PART 2)

## **KATEGORI 3: DESAIN DAN SIMULASI**

### **Pertanyaan 10: Pemilihan Substrat FR-4**
**Dosen:** "Mengapa memilih FR-4? Apa kelebihan dan kekurangannya? Apakah ada substrat yang lebih baik?"

**Jawaban yang Diharapkan:**

**Kelebihan FR-4:**
- **Murah** dan mudah didapat
- **Proses fabrikasi** mudah (PCB standard)
- **Mechanical strength** baik
- εr = 4.4 (cukup tinggi untuk miniaturisasi)
- Tersedia dalam berbagai ketebalan

**Kekurangan FR-4:**
- **Loss tangent** (tan δ ≈ 0.02) cukup tinggi → losses besar di frekuensi tinggi
- **Efisiensi** lebih rendah (70-80%)
- **Bandwidth** terbatas
- Tidak cocok untuk **frekuensi > 10 GHz**
- Variasi εr cukup besar (4.2 - 4.6)

**Substrat Alternatif:**

| Substrat | εr | tan δ | Kelebihan | Kekurangan |
|----------|-----|-------|-----------|------------|
| **Rogers RT/duroid 5880** | 2.2 | 0.0009 | Loss sangat rendah, stabil | Sangat mahal |
| **Rogers RO4003** | 3.38 | 0.0027 | Loss rendah, affordable | Lebih mahal dari FR-4 |
| **Taconic TLY** | 2.2 | 0.0009 | Performance tinggi | Mahal |
| **Arlon AD1000** | 10.2 | 0.0023 | εr tinggi (miniaturisasi) | Mahal, loss sedang |

**Kesimpulan:**
- FR-4 cocok untuk **prototype** dan **aplikasi low-cost**
- Untuk **production** atau **high-performance**: gunakan Rogers atau Taconic

---

### **Pertanyaan 11: Teknik Feeding**
**Dosen:** "Anda menggunakan microstrip line feed. Mengapa? Apa teknik feeding lain dan perbandingannya?"

**Jawaban yang Diharapkan:**

**1. Microstrip Line Feed (yang digunakan):**
- **Kelebihan:**
  - Sederhana dan mudah difabrikasi
  - Biaya rendah
  - Mudah impedance matching (dengan mengatur posisi feed)
- **Kekurangan:**
  - Bandwidth terbatas
  - Spurious radiation dari feedline
  - Cross-polarization lebih tinggi

**2. Coaxial Probe Feed:**
- **Kelebihan:**
  - Bandwidth lebih lebar
  - Spurious radiation minimal
  - Mudah matching
- **Kekurangan:**
  - Fabrikasi lebih sulit (perlu drilling)
  - Inductance dari probe

**3. Aperture Coupled Feed:**
- **Kelebihan:**
  - Bandwidth sangat lebar (10-20%)
  - Isolasi baik antara feed dan patch
  - Spurious radiation minimal
- **Kekurangan:**
  - Fabrikasi kompleks (multilayer)
  - Biaya tinggi
  - Alignment critical

**4. Proximity Coupled Feed:**
- **Kelebihan:**
  - Bandwidth lebar
  - Spurious radiation rendah
- **Kekurangan:**
  - Fabrikasi kompleks
  - Toleransi ketat

**Pemilihan:**
- Untuk **prototype** dan **low-cost**: microstrip line feed ✅
- Untuk **wideband**: aperture atau proximity coupled
- Untuk **array**: corporate feed network

---

### **Pertanyaan 12: Perbandingan AWR vs CST**
**Dosen:** "Anda membandingkan hasil AWR dan CST. Apa perbedaan metode simulasi keduanya? Mengapa hasilnya berbeda?"

**Jawaban yang Diharapkan:**

**AWR Microwave Office:**
- Menggunakan **Method of Moments (MoM)**
- **Frequency domain** analysis
- Cocok untuk **planar structures** (mikrostrip, stripline)
- **Cepat** untuk struktur 2.5D
- Akurasi tinggi untuk **transmission line** dan **matching network**

**CST Studio Suite:**
- Menggunakan **Finite Integration Technique (FIT)** atau **Finite Element Method (FEM)**
- **Time domain** atau **frequency domain**
- Cocok untuk **arbitrary 3D structures**
- Lebih **akurat** untuk struktur kompleks
- Lebih **lambat** (computational intensive)

**Perbedaan Hasil:**
1. **Metode numerik berbeda** → diskretisasi berbeda
2. **Mesh/grid** berbeda → resolusi berbeda
3. **Boundary conditions** berbeda
4. **Port definition** berbeda
5. **Convergence criteria** berbeda

**Acceptable Difference:**
- Frekuensi resonansi: **< 2%**
- Return Loss: **< 2 dB**
- Gain: **< 1 dB**
- Pola radiasi: **< 3 dB** di main lobe

**Validasi:**
- Jika perbedaan **< 5%** → hasil valid
- Jika perbedaan **> 10%** → perlu investigasi (mesh, boundary, dll)
- **Measurement** adalah ultimate validation

---

### **Pertanyaan 13: Ground Plane**
**Dosen:** "Mengapa ground plane harus 6h lebih besar dari patch? Apa yang terjadi jika ground plane terlalu kecil?"

**Jawaban yang Diharapkan:**

**Aturan 6h:**
- Ground plane minimal **6h dari tepi patch** di semua sisi
- h = tebal substrat
- Contoh: h = 1.6 mm → ground plane minimal 9.6 mm lebih besar dari patch

**Alasan:**
- **Surface waves** merambat dalam substrat
- Surface wave decay exponentially dengan jarak
- Pada jarak **6h**, surface wave sudah **< 1%** dari nilai awal
- Ground plane bertindak sebagai **reflektor**

**Jika Ground Plane Terlalu Kecil:**
1. **Frekuensi resonansi bergeser** (biasanya naik)
2. **Impedance berubah** (matching terganggu)
3. **Pola radiasi terdistorsi** (back lobe meningkat)
4. **Gain menurun** (radiasi ke belakang)
5. **Efisiensi turun** (edge diffraction)
6. **Cross-polarization meningkat**

**Praktis:**
- Untuk **prototype**: ground plane besar (> 10h) untuk safety
- Untuk **production**: minimize untuk size constraint
- Untuk **array**: ground plane shared

---

### **Pertanyaan 14: Mode Resonansi**
**Dosen:** "Apa mode resonansi yang digunakan pada antena ini? Apakah ada mode lain?"

**Jawaban yang Diharapkan:**

**Mode Fundamental (TM₁₀):**
- Mode yang digunakan pada desain ini
- **Frekuensi paling rendah** (fundamental mode)
- Pola radiasi **broadside** (tegak lurus patch)
- **Single main lobe**
- Paling efisien untuk komunikasi

**Mode Higher Order:**

**TM₂₀ Mode:**
- Frekuensi ≈ **2× fundamental**
- **Dua lobus** pada pola radiasi
- Gain lebih rendah
- Tidak diinginkan (interferensi)

**TM₃₀ Mode:**
- Frekuensi ≈ **3× fundamental**
- **Tiga lobus**
- Jarang digunakan

**Cara Identifikasi Mode:**
- Dari **pola radiasi** (jumlah lobus)
- Dari **distribusi arus** pada patch
- Dari **frekuensi resonansi**

**Suppression Mode Tidak Diinginkan:**
- Desain dimensi yang tepat
- Posisi feed yang optimal
- Ground plane yang cukup besar

---

## **KATEGORI 4: IMPLEMENTASI DAN APLIKASI**

### **Pertanyaan 15: Fabrikasi**
**Dosen:** "Bagaimana cara fabrikasi antena ini? Apa toleransi yang harus diperhatikan?"

**Jawaban yang Diharapkan:**

**Proses Fabrikasi:**
1. **Desain PCB** (Altium, Eagle, KiCad)
2. **Export Gerber files**
3. **Fabrikasi PCB:**
   - **Photolithography** (untuk production)
   - **CNC milling** (untuk prototype)
   - **Chemical etching** (manual)
4. **Soldering konektor** (SMA connector)
5. **Testing dan tuning**

**Toleransi Critical:**
- **Dimensi patch:** ± 0.1 mm (± 0.2% frekuensi)
- **Posisi feed:** ± 0.2 mm (impedance matching)
- **Tebal substrat:** ± 0.05 mm (± 3% frekuensi)
- **Konstanta dielektrik:** ± 0.2 (± 2.5% frekuensi)
- **Tebal tembaga:** standard 35 μm (1 oz)

**Tuning:**
- Jika frekuensi **terlalu tinggi** → **perbesar** patch (tambah copper tape)
- Jika frekuensi **terlalu rendah** → **perkecil** patch (grinding)
- Jika **mismatch** → adjust posisi feed atau tambah matching network

**Quality Control:**
- **Visual inspection** (short, open, alignment)
- **VNA measurement** (S11, frekuensi resonansi)
- **Anechoic chamber** (pola radiasi, gain)

---

### **Pertanyaan 16: Aplikasi Praktis**
**Dosen:** "Untuk aplikasi apa antena ini cocok? Berikan contoh konkret!"

**Jawaban yang Diharapkan:**

**Frekuensi 1.8 GHz:**
- **GSM 1800** (DCS)
- **LTE Band 3**
- Base station antenna

**Frekuensi 2.2 GHz:**
- **Bluetooth**
- **ZigBee**
- **ISM band**
- IoT devices

**Frekuensi 2.3 GHz:**
- **WiMAX**
- **LTE Band 40**
- Broadband wireless

**Frekuensi 2.4 GHz (paling umum):**
- **WiFi** (802.11 b/g/n)
- **Bluetooth**
- **Wireless mouse/keyboard**
- **Drone communication**
- **Smart home devices**
- **Medical devices** (ISM band)

**Frekuensi 3.3 GHz:**
- **WiMAX**
- **5G NR** (n78 band)
- **Satellite communication**

**Karakteristik Cocok Untuk:**
- **Portable devices** (compact, lightweight)
- **Low-cost applications** (FR-4)
- **Moderate gain** requirements (5-7 dBi)
- **Narrowband** applications (2-5% BW)
- **PCB integration** (easy manufacturing)

**Tidak Cocok Untuk:**
- **Wideband** (perlu teknik khusus)
- **High gain** (perlu array)
- **High power** (power handling terbatas)
- **Millimeter wave** (losses tinggi di FR-4)

---

### **Pertanyaan 17: Matching Network**
**Dosen:** "Bagaimana cara matching impedance antena ke 50 Ohm? Apakah perlu matching network tambahan?"

**Jawaban yang Diharapkan:**

**Impedance Antena:**
- Impedance patch antenna: **complex** (R + jX)
- Tergantung: frekuensi, dimensi, posisi feed
- Target: **50 Ohm** (standard untuk RF systems)

**Teknik Matching:**

**1. Inset Feed (yang umum digunakan):**
- Feed tidak di tepi, tapi **inset** ke dalam patch
- Semakin dalam inset → impedance semakin tinggi
- Posisi optimal: impedance = 50 Ohm
- **Keuntungan:** tidak perlu matching network eksternal
- **Kekurangan:** bandwidth berkurang sedikit

**2. Quarter-Wave Transformer:**
```
Z_transformer = √(Z_antenna × Z_line)
```
- Jika Z_antenna = 100 Ohm, Z_line = 50 Ohm
- Z_transformer = √(100 × 50) = 70.7 Ohm
- Panjang = λg/4
- **Keuntungan:** simple
- **Kekurangan:** narrowband

**3. Stub Matching:**
- Single stub atau double stub
- **Keuntungan:** adjustable
- **Kekurangan:** memakan space

**4. Lumped Element Matching:**
- L-network, Pi-network, T-network
- **Keuntungan:** compact
- **Kekurangan:** losses, narrowband

**Verifikasi Matching:**
- **Smith Chart** analysis
- **S11 < -10 dB** di frekuensi operasi
- **VSWR < 2**

---

**[Lanjut ke PART 3...]**
