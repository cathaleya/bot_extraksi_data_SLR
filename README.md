# SLR Bot - Systematic Literature Review Extractor

Bot untuk ekstraksi data SLR (Systematic Literature Review) sesuai dengan standar PRISMA 2020. Aplikasi ini memungkinkan pengguna untuk mengupload file penelitian dalam berbagai format dan mendapatkan hasil ekstraksi yang terstruktur.

## Fitur Utama

- **Upload File Multi-format**: Mendukung CSV, TXT, RIS, dan PDF (hingga 200 file PDF)
- **Input Kata Kunci**: Form untuk memasukkan kata kunci dan pertanyaan penelitian
- **Filter PRISMA 2020**: Penerapan kriteria inklusi dan eksklusi sesuai standar PRISMA 2020
- **Preview Hasil**: Tampilan preview hasil filter sebelum disimpan
- **Download CSV**: Download hasil ekstraksi dalam format CSV
- **Interface Modern**: UI/UX yang user-friendly dengan Bootstrap 5

## Teknologi yang Digunakan

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **File Processing**: PyPDF2, pandas, rispy
- **Text Analysis**: NLTK, scikit-learn
- **Deployment**: Docker, Gunicorn

## Instalasi dan Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd bot_extract
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Download NLTK Data
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

### 4. Run Application
```bash
python app.py
```

Aplikasi akan berjalan di `http://localhost:5000`

## Deployment dengan Docker

### 1. Build Docker Image
```bash
docker build -t slr-bot .
```

### 2. Run dengan Docker Compose
```bash
docker-compose up -d
```

### 3. Akses Aplikasi
Aplikasi akan tersedia di `http://localhost:5000`

## Cara Penggunaan

1. **Input Data Penelitian**
   - Masukkan pertanyaan penelitian utama
   - Tambahkan kata kunci yang relevan
   - Tentukan kriteria inklusi dan eksklusi (opsional)

2. **Upload File**
   - Drag & drop atau pilih file (CSV, TXT, RIS, PDF)
   - Maksimal 200 file PDF
   - Total ukuran file maksimal 200MB

3. **Proses Ekstraksi**
   - Sistem akan memproses file dan menerapkan filter PRISMA 2020
   - Hasil akan ditampilkan dengan skor relevansi

4. **Download Hasil**
   - Preview hasil ekstraksi
   - Download dalam format CSV

## Struktur File

```
bot_extract/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose configuration
├── templates/
│   └── index.html        # Main HTML template
├── static/               # Static files (CSS, JS, images)
├── uploads/              # Uploaded files storage
└── results/              # Extracted results storage
```

## API Endpoints

- `GET /` - Halaman utama
- `POST /upload` - Upload file
- `POST /extract` - Ekstraksi data
- `GET /download/<result_id>` - Download hasil CSV
- `GET /preview/<result_id>` - Preview hasil

## Konfigurasi Server

### Environment Variables
```bash
FLASK_ENV=production
SECRET_KEY=your-secret-key
HOST=0.0.0.0
PORT=5000
MAX_CONTENT_LENGTH=209715200
```

### Nginx Configuration (Opsional)
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

## Troubleshooting

### Masalah Umum

1. **File tidak bisa diupload**
   - Pastikan ukuran file tidak melebihi 200MB
   - Cek format file yang didukung

2. **Error saat ekstraksi PDF**
   - Pastikan file PDF tidak terproteksi
   - Cek encoding file

3. **Memory error**
   - Kurangi jumlah file yang diupload sekaligus
   - Tingkatkan memory server

## Kontribusi

1. Fork repository
2. Buat feature branch
3. Commit perubahan
4. Push ke branch
5. Buat Pull Request

## Lisensi

MIT License - lihat file LICENSE untuk detail

## Support

Untuk pertanyaan atau bantuan, silakan buat issue di repository ini.
