# 🔐 CryptoClassic — Simulasi Kriptografi Klasik

> Aplikasi web edukatif untuk mempelajari algoritma kriptografi klasik secara interaktif dan transparan.

## 🌐 Demo Live
[https://kripto-namaMahasiswa.my.id](https://kripto-namaMahasiswa.my.id)

## 📋 Deskripsi
CryptoClassic adalah aplikasi web berbasis Flask yang mensimulasikan **5 algoritma kriptografi klasik** dengan tampilan langkah-langkah perhitungan yang detail, edukatif, dan transparan.

## ✨ Fitur
- 🏛️ **Caesar Cipher** — Enkripsi/Dekripsi dengan shift key (1-25)
- 🔑 **Vigenère Cipher** — Enkripsi/Dekripsi dengan kata kunci polialfabetik
- 📐 **Affine Cipher** — Enkripsi/Dekripsi dengan kunci (a, b) dan invers modular
- 📊 **Hill Cipher** — Enkripsi/Dekripsi dengan matriks 2×2 atau 3×3
- 🎯 **Playfair Cipher** — Enkripsi/Dekripsi dengan tabel 5×5

### 🎓 Fitur Edukatif
- Tampilan langkah-langkah perhitungan **karakter per karakter**
- Visualisasi **matriks** (Hill & Playfair)
- Tampilan **rumus matematis**
- **Riwayat** operasi enkripsi/dekripsi
- Mode **Dark/Light** yang dapat diubah

## 🛠️ Teknologi
- **Backend**: Python 3.10+, Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Libraries**: NumPy (Hill Cipher matrix operations)
- **Font**: Space Mono, Syne (Google Fonts)

## 🚀 Cara Menjalankan

### Prasyarat
- Python 3.10+
- pip

### Instalasi
```bash
# Clone repository
git clone https://github.com/username/cryptoclassic.git
cd cryptoclassic

# Install dependencies
pip install -r requirements.txt

# Jalankan aplikasi
python app.py
```
Buka browser: `http://localhost:5000`

## 📁 Struktur Proyek
```
crypto_app/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── algorithms/
│   ├── __init__.py
│   ├── caesar.py           # Caesar Cipher
│   ├── vigenere.py         # Vigenère Cipher
│   ├── affine.py           # Affine Cipher
│   ├── hill.py             # Hill Cipher
│   └── playfair.py         # Playfair Cipher
├── templates/
│   ├── base.html           # Base template
│   ├── index.html          # Homepage
│   ├── caesar.html
│   ├── vigenere.html
│   ├── affine.html
│   ├── hill.html
│   └── playfair.html
└── static/
    ├── css/main.css        # Main stylesheet
    └── js/main.js          # Main JavaScript
```

## 📐 Algoritma

| Algoritma | Tipe | Kunci | Rumus |
|-----------|------|-------|-------|
| Caesar | Monoalfabetik | k (1-25) | E(x) = (x+k) mod 26 |
| Vigenère | Polialfabetik | Kata kunci | Ci = (Pi+Ki) mod 26 |
| Affine | Matematis | a, b | E(x) = (ax+b) mod 26 |
| Hill | Matriks | Matriks n×n | C = K·P mod 26 |
| Playfair | Digram | Kata kunci | Tabel 5×5 |

## 🎥 Video Demo
[YouTube Demo Link](https://youtube.com/...)

## 👤 Author
**Nama Mahasiswa** — NIM Mahasiswa  
Mata Kuliah: Keamanan Informasi / Kriptografi  
Institusi: Universitas ...
