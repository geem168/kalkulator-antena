# 🌐 PERTANYAAN TEKNIS PEMBANGUNAN APLIKASI WEB

## **ARSITEKTUR & TEKNOLOGI**

---

### **Q1: Mengapa Memilih Flask sebagai Framework Backend?**

**KONTEKS PERTANYAAN:**
Dosen ingin tahu alasan pemilihan teknologi dan apakah Anda memahami alternatif lain.

**JAWABAN TERSTRUKTUR:**

#### **1. Alasan Utama Pemilihan Flask**

**A. Kesederhanaan (Simplicity)**
```
✓ Micro-framework → minimal boilerplate code
✓ Learning curve rendah → cepat dipelajari
✓ Cocok untuk aplikasi kecil-menengah
✓ Dokumentasi sangat lengkap dan jelas
```

**B. Integrasi dengan Python Scientific Libraries**
```python
# Flask terintegrasi sempurna dengan:
import numpy as np          # Perhitungan numerik
import pandas as pd         # Data processing
import matplotlib.pyplot    # Plotting grafik
```
- Semua library untuk perhitungan antena sudah dalam ekosistem Python
- Tidak perlu konversi data antar bahasa pemrograman

**C. Fleksibilitas**
```
✓ Tidak opinionated → bebas struktur project
✓ Mudah customize sesuai kebutuhan
✓ Banyak extension tersedia (Flask-CORS, Flask-SQLAlchemy, dll)
```

#### **2. Perbandingan dengan Framework Lain**

| Framework | Kelebihan | Kekurangan | Cocok Untuk |
|-----------|-----------|------------|-------------|
| **Flask** ✅ | Simple, flexible, Python | Tidak ada ORM bawaan | Small-medium apps |
| **Django** | Full-featured, ORM, Admin | Terlalu berat, opinionated | Large enterprise apps |
| **FastAPI** | Modern, async, auto docs | Lebih kompleks | High-performance APIs |
| **Express.js** | JavaScript ecosystem | Perlu belajar Node.js | Full-stack JS |

#### **3. Mengapa TIDAK Pilih yang Lain?**

**Django:**
- ❌ Terlalu "heavy" untuk aplikasi sederhana
- ❌ Banyak fitur yang tidak terpakai (ORM, Admin, Auth)
- ❌ Struktur terlalu rigid

**FastAPI:**
- ❌ Async programming lebih kompleks
- ❌ Overkill untuk aplikasi ini (tidak butuh high concurrency)

**Node.js/Express:**
- ❌ Harus belajar JavaScript backend
- ❌ Integrasi dengan NumPy/Matplotlib sulit
- ❌ Ekosistem scientific computing lemah

#### **4. Kesimpulan**
```
Flask adalah pilihan OPTIMAL karena:
1. Sederhana dan cepat dikembangkan
2. Native Python → integrasi sempurna dengan scientific libraries
3. Cukup powerful untuk kebutuhan aplikasi ini
4. Mudah di-maintain dan di-extend
```

---

### **Q2: Jelaskan Arsitektur Aplikasi Anda! Bagaimana Alur Data dari User ke Database?**

**KONTEKS PERTANYAAN:**
Dosen ingin tahu apakah Anda memahami arsitektur sistem secara menyeluruh.

**JAWABAN TERSTRUKTUR:**

#### **1. Arsitektur Umum (High-Level)**

```
┌─────────────┐
│   BROWSER   │ ← User Interface (HTML/CSS/JS)
│  (Client)   │
└──────┬──────┘
       │ HTTP Request (AJAX)
       ▼
┌─────────────┐
│ FLASK SERVER│ ← Backend (Python)
│  (app.py)   │
└──────┬──────┘
       │
       ├─→ Perhitungan (NumPy)
       ├─→ Plotting (Matplotlib)
       └─→ File System (Data Grafik)
```

#### **2. Arsitektur Detail (3-Tier Architecture)**

**TIER 1: PRESENTATION LAYER (Frontend)**
```
┌─────────────────────────────────────┐
│         BROWSER (Client)            │
├─────────────────────────────────────┤
│ • HTML (templates/index.html)       │
│ • CSS (static/css/style.css)        │
│ • JavaScript (static/js/calculator.js)│
│ • Chart.js (visualisasi grafik)    │
└─────────────────────────────────────┘
```

**TIER 2: APPLICATION LAYER (Backend)**
```
┌─────────────────────────────────────┐
│       FLASK APPLICATION             │
├─────────────────────────────────────┤
│ • Routes (/, /calculator, /api/*)   │
│ • Business Logic (calc function)    │
│ • Data Processing (pandas, numpy)  │
│ • Graph Generation (matplotlib)     │
└─────────────────────────────────────┘
```

**TIER 3: DATA LAYER**
```
┌─────────────────────────────────────┐
│         FILE SYSTEM                 │
├─────────────────────────────────────┤
│ • /static/File Grafik/AWR/*.txt     │
│ • /static/File Grafik/CST/*.txt     │
│ • /awr/*/Data Gain.txt              │
└─────────────────────────────────────┘
```

#### **3. Alur Data Lengkap (Step-by-Step)**

**SCENARIO: User Melakukan Perhitungan**

```
STEP 1: USER INPUT
┌─────────────────────────────────────┐
│ User mengisi form:                  │
│ • Frekuensi: 2.4 GHz               │
│ • er: 4.4                           │
│ • h: 1.6 mm                         │
│ • Klik "HITUNG"                     │
└─────────────────────────────────────┘
         │
         ▼
STEP 2: JAVASCRIPT (calculator.js)
┌─────────────────────────────────────┐
│ calcForm.addEventListener('submit') │
│ • Ambil data dari form              │
│ • Buat FormData object              │
│ • Kirim AJAX POST ke /api/calculator│
└─────────────────────────────────────┘
         │
         ▼ HTTP POST Request
STEP 3: FLASK ROUTE (@app.route)
┌─────────────────────────────────────┐
│ @app.route("/api/calculator")       │
│ • Terima request.form               │
│ • Extract: freq, er, h, wf          │
│ • Validasi input                    │
└─────────────────────────────────────┘
         │
         ▼
STEP 4: BUSINESS LOGIC (calc function)
┌─────────────────────────────────────┐
│ def calc(f_ghz, er, h_mm, wf_mm):  │
│ • Konversi unit (GHz→Hz, mm→m)     │
│ • Hitung εeff                       │
│ • Hitung λg                         │
│ • Hitung a, wg, lg, Ht, lf         │
│ • Return dictionary hasil           │
└─────────────────────────────────────┘
         │
         ▼
STEP 5: RESPONSE
┌─────────────────────────────────────┐
│ return jsonify({                    │
│   "ok": True,                       │
│   "hasil": {                        │
│     "wf": 3.00,                     │
│     "lf_mm": 31.25,                 │
│     "a_mm": 45.67, ...              │
│   }                                 │
│ })                                  │
└─────────────────────────────────────┘
         │
         ▼ HTTP Response (JSON)
STEP 6: JAVASCRIPT (Render)
┌─────────────────────────────────────┐
│ renderResults(data.hasil)           │
│ • Update DOM dengan hasil           │
│ • Tampilkan di Panel B              │
└─────────────────────────────────────┘
         │
         ▼
STEP 7: USER SEES RESULT
┌─────────────────────────────────────┐
│ Browser menampilkan:                │
│ • Wf: 3.00 mm                       │
│ • lf: 31.25 mm                      │
│ • a: 45.67 mm                       │
│ • ... (6 hasil)                     │
└─────────────────────────────────────┘
```

#### **4. Alur Data untuk Grafik**

```
STEP 1: User Pilih Frekuensi
         │
         ▼
STEP 2: JavaScript Event Listener
         │ freqSelect.addEventListener('change')
         ▼
STEP 3: Parallel AJAX Requests
         ├─→ /api/graph-data?source=awr&kind=rl&freq=2.4
         ├─→ /api/graph-data?source=awr&kind=vswr&freq=2.4
         ├─→ /api/graph-data?source=cst&kind=rl&freq=2.4
         ├─→ /api/graph-data?source=cst&kind=vswr&freq=2.4
         ├─→ /api/awr-polar-data?freq=2.4
         └─→ /api/cst-polar-plot?freq=2.4
         │
         ▼
STEP 4: Flask Baca File
         │ _graph_file() → Path ke file .txt
         │ _parse_graph_file() → Parse data
         ▼
STEP 5: Return JSON
         │ {"ok": true, "series": [[x1,y1], [x2,y2], ...]}
         ▼
STEP 6: JavaScript Render Chart
         │ Chart.js / SVG rendering
         ▼
STEP 7: User Sees Interactive Graph
```

#### **5. Catatan Penting**

**TIDAK ADA DATABASE:**
```
❌ Tidak menggunakan MySQL/PostgreSQL/MongoDB
✅ Menggunakan FILE SYSTEM sebagai data storage
```

**Alasan:**
- Data statis (hasil simulasi AWR/CST)
- Tidak ada user authentication
- Tidak ada data yang perlu di-update
- File system lebih simple dan cukup

**Jika Ditanya "Mengapa Tidak Pakai Database?"**
```
Jawaban:
"Untuk aplikasi ini, database tidak diperlukan karena:
1. Data bersifat READ-ONLY (hasil simulasi)
2. Tidak ada user management
3. Tidak ada transaksi atau concurrent writes
4. File system lebih simple dan performant untuk use case ini
5. Deployment lebih mudah (tidak perlu setup database server)"
```

---

### **Q3: Bagaimana Cara Kerja AJAX? Mengapa Tidak Pakai Form Submit Biasa?**

**KONTEKS PERTANYAAN:**
Dosen ingin tahu pemahaman Anda tentang asynchronous programming dan UX.

**JAWABAN TERSTRUKTUR:**

#### **1. Perbedaan Form Submit vs AJAX**

**FORM SUBMIT TRADISIONAL:**
```
User klik "HITUNG"
    ↓
Browser kirim POST request
    ↓
Server process
    ↓
Server return FULL HTML PAGE
    ↓
Browser RELOAD seluruh halaman ← SLOW, BAD UX
    ↓
User lihat hasil
```

**AJAX (Asynchronous JavaScript and XML):**
```
User klik "HITUNG"
    ↓
JavaScript kirim request (background)
    ↓
Server process
    ↓
Server return JSON data only ← FAST
    ↓
JavaScript update DOM (tanpa reload) ← SMOOTH UX
    ↓
User lihat hasil (instant)
```

#### **2. Implementasi AJAX di Aplikasi**

**CODE EXAMPLE:**
```javascript
// File: static/js/calculator.js

calcForm.addEventListener("submit", async (event) => {
  event.preventDefault();  // ← PENTING! Stop form submit default
  
  const formData = new FormData(calcForm);
  
  try {
    // AJAX Request menggunakan Fetch API
    const response = await fetch(appConfig.calculatorApi, {
      method: "POST",
      body: formData,
    });
    
    const data = await response.json();
    
    if (!response.ok || !data.ok) {
      setResultMessage(data.message || "Gagal menghitung.");
      return;
    }
    
    // Update UI tanpa reload
    renderResults(data.hasil);
    await refreshOutputs(freqSelect?.value);
    
  } catch (error) {
    setResultMessage("Gagal menghubungi server.");
  }
});
```

#### **3. Keuntungan AJAX**

**A. User Experience (UX)**
```
✓ Tidak ada page reload → smooth
✓ Faster response → instant feedback
✓ Loading state bisa ditampilkan
✓ Error handling lebih baik
```

**B. Performance**
```
✓ Hanya transfer data (JSON) bukan full HTML
✓ Bandwidth lebih hemat
✓ Server load lebih ringan
✓ Multiple requests parallel (grafik)
```

**C. Interactivity**
```
✓ Real-time updates
✓ Progressive enhancement
✓ Better error handling
✓ Dapat update sebagian halaman saja
```

#### **4. Contoh Konkret di Aplikasi**

**SCENARIO: User Ubah Frekuensi**
```javascript
freqSelect.addEventListener("change", async () => {
  // Grafik auto-update tanpa reload halaman
  await updateLineCharts(freqSelect.value);
  await updateAwrPolarPlotForFreq(freqSelect.value);
  updateCstPolarPlotForFreq(freqSelect.value);
});
```

**Tanpa AJAX:**
- User ubah frekuensi → halaman reload → semua grafik hilang → load ulang semua

**Dengan AJAX:**
- User ubah frekuensi → grafik update smooth → UX bagus

#### **5. Teknologi yang Digunakan**

**Fetch API (Modern JavaScript):**
```javascript
// Lebih modern dari XMLHttpRequest
const response = await fetch(url, {
  method: "POST",
  body: formData,
});
const data = await response.json();
```

**Async/Await (ES2017):**
```javascript
// Lebih readable dari callback hell
async function fetchData() {
  try {
    const result = await fetch(url);
    return await result.json();
  } catch (error) {
    console.error(error);
  }
}
```

---

### **Q4: Bagaimana Cara Anda Menangani Data dari File Simulasi (AWR/CST)?**

**KONTEKS PERTANYAAN:**
Dosen ingin tahu kemampuan data processing dan file handling.

**JAWABAN TERSTRUKTUR:**

#### **1. Struktur Data File**

**LOKASI FILE:**
```
/static/File Grafik/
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

**FORMAT FILE (Contoh RETURN LOSS.txt):**
```
Freq(GHz)    S11(dB)
2.0          -5.234
2.1          -8.456
2.2          -12.789
2.3          -15.234
2.4          -18.567  ← Resonansi
2.5          -14.234
2.6          -10.123
```

#### **2. Proses Parsing Data**

**STEP-BY-STEP:**

**STEP 1: Tentukan Path File**
```python
def _graph_file(tool, freq, kind):
    """
    tool: "awr" atau "cst"
    freq: 2.4
    kind: "return_loss" atau "vswr"
    """
    base = STATIC_ROOT / "File Grafik" / ("AWR" if tool == "awr" else "CST")
    
    # Handle perbedaan naming convention
    folder = _freq_folder(tool, freq)  # "2,4" untuk AWR, "2.4" untuk CST
    
    dirp = base / folder
    if not dirp.exists():
        return None
    
    # Cari file dengan berbagai nama possible
    if kind == "return_loss":
        candidates = ["RETURN LOSS.txt", "RETRUN LOSS.txt", "RL.txt"]
    elif kind == "vswr":
        candidates = ["VSWR.txt"]
    
    for name in candidates:
        p = dirp / name
        if p.exists():
            return p
    
    return None
```

**STEP 2: Baca dan Parse File**
```python
def _parse_graph_file(path):
    """
    Parse file .txt menjadi array [[x1, y1], [x2, y2], ...]
    """
    raw = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    data = []
    
    for i, line in enumerate(raw):
        line = line.strip()
        
        # Skip empty lines
        if not line:
            continue
        
        # Skip header (baris pertama)
        if i == 0:
            continue
        
        # Skip separator rows (-----)
        if set(line) <= set("- "):
            continue
        
        # Split by tab or space
        if "\t" in line:
            parts = line.split("\t")
        else:
            parts = line.split()
        
        if len(parts) < 2:
            continue
        
        try:
            # Handle comma decimal separator (European format)
            x = float(parts[0].replace(",", "."))
            y = float(parts[1].replace(",", "."))
        except ValueError:
            continue
        
        data.append([x, y])
    
    return data
```

**STEP 3: Return sebagai JSON**
```python
@app.route("/api/graph-data", methods=["GET"])
def graph_data():
    source = request.args.get("source", "cst").lower()  # awr/cst
    kind = request.args.get("kind", "rl").lower()       # rl/vswr
    freq = float(request.args.get("freq", "2.4"))
    
    # Get file path
    p = _graph_file(source, freq, kind_norm)
    if not p:
        return jsonify({"ok": False, "message": "Data tidak ditemukan."}), 404
    
    # Parse file
    series = _parse_graph_file(p)
    
    # Return JSON
    return jsonify({
        "ok": True,
        "series": series,  # [[2.0, -5.234], [2.1, -8.456], ...]
        "xLabel": "GHz",
        "yLabel": "dB" if kind_norm == "return_loss" else "VSWR",
        "title": f"{source.upper()} {kind_norm}"
    })
```

#### **3. Handling Pola Radiasi (Lebih Kompleks)**

**FORMAT FILE POLA RADIASI CST:**
```
Theta(deg)  Phi(deg)  Gain(dBi)
0           90        5.234
10          90        5.123
20          90        4.890
...
0           270       5.234
10          270       5.123
20          270       4.890
```

**PARSING LOGIC:**
```python
def _cst_polar_payload(freq):
    file_path = _cst_polar_file(freq)
    if not file_path:
        return None, "Data CST tidak ditemukan.", 404
    
    # Separate data by Phi angle
    data_phi90_theta = []
    data_phi90_gain = []
    data_phi270_theta = []
    data_phi270_gain = []
    
    with file_path.open("r", encoding="utf-8", errors="ignore") as file:
        lines = file.readlines()
    
    for i, line in enumerate(lines):
        if i < 2:  # Skip header
            continue
        
        parts = line.split()
        if len(parts) < 3:
            continue
        
        try:
            theta = float(parts[0])
            phi = float(parts[1])
            gain = float(parts[2])
        except ValueError:
            continue
        
        # Classify by Phi angle
        if abs(phi - 90.0) < 1.0:
            data_phi90_theta.append(theta)
            data_phi90_gain.append(gain)
        elif abs(phi - 270.0) < 1.0:
            data_phi270_theta.append(theta)
            data_phi270_gain.append(gain)
    
    # Combine and transform data
    # (Complex logic untuk membuat pola radiasi 360°)
    ...
    
    return payload, None, 200
```

#### **4. Error Handling**

**ROBUST ERROR HANDLING:**
```python
try:
    # Parse file
    data = _parse_graph_file(path)
    
    if not data:
        return jsonify({"ok": False, "message": "File kosong"}), 422
    
    return jsonify({"ok": True, "series": data})
    
except FileNotFoundError:
    return jsonify({"ok": False, "message": "File tidak ditemukan"}), 404
    
except UnicodeDecodeError:
    return jsonify({"ok": False, "message": "Encoding error"}), 500
    
except Exception as e:
    return jsonify({"ok": False, "message": str(e)}), 500
```

#### **5. Optimasi dengan Caching**

**MENGGUNAKAN LRU CACHE:**
```python
import functools

@functools.lru_cache(maxsize=10)
def _cst_polar_payload(freq):
    """
    Cache hasil parsing untuk 10 frekuensi terakhir
    Menghindari parsing ulang file yang sama
    """
    # ... parsing logic ...
    return payload, None, 200
```

**KEUNTUNGAN:**
- Request kedua untuk frekuensi yang sama → instant (dari cache)
- Mengurangi I/O disk
- Meningkatkan response time

---

**[Lanjut ke halaman berikutnya...]**
