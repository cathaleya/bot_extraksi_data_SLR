# Instruksi Push ke GitHub

## Langkah-langkah untuk push bot SLR ke GitHub:

### 1. Install Git (jika belum ada)
Download dan install Git dari: https://git-scm.com/download/win

### 2. Konfigurasi Git (pertama kali)
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 3. Buat Repository di GitHub
1. Buka https://github.com
2. Klik "New repository"
3. Nama repository: `slr-bot` atau `bot-extract`
4. Pilih "Public" atau "Private"
5. JANGAN centang "Initialize with README"
6. Klik "Create repository"

### 4. Push ke GitHub
```bash
# Inisialisasi repository lokal
git init

# Tambahkan semua file
git add .

# Commit pertama
git commit -m "Initial commit: SLR Bot untuk ekstraksi data PRISMA 2020"

# Tambahkan remote repository
git remote add origin https://github.com/USERNAME/REPOSITORY-NAME.git

# Push ke GitHub
git branch -M main
git push -u origin main
```

### 5. File yang akan di-push:
- `app.py` - Main Flask application
- `config.py` - Configuration settings
- `run_server.py` - Server runner script
- `requirements.txt` - Python dependencies
- `Dockerfile` - Docker configuration
- `docker-compose.yml` - Docker Compose setup
- `templates/index.html` - Web interface
- `start.bat` - Windows startup script
- `start.sh` - Linux startup script
- `README.md` - Documentation
- `.gitignore` - Git ignore rules

### 6. Setelah push, repository akan berisi:
- ✅ Bot SLR lengkap dengan UI modern
- ✅ Support upload CSV, TXT, RIS, PDF
- ✅ Filter PRISMA 2020
- ✅ Download hasil CSV
- ✅ Docker deployment ready
- ✅ Documentation lengkap

### 7. Deploy dari GitHub:
```bash
# Clone repository
git clone https://github.com/USERNAME/REPOSITORY-NAME.git
cd REPOSITORY-NAME

# Install dependencies
pip install -r requirements.txt

# Run aplikasi
python run_server.py
```

## Catatan:
- Ganti `USERNAME` dan `REPOSITORY-NAME` dengan akun GitHub Anda
- Pastikan Git sudah terinstall sebelum menjalankan perintah di atas
- File `uploads/` dan `results/` tidak akan di-push karena ada di `.gitignore`
