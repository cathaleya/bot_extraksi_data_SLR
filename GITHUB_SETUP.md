# 🚀 Panduan Push Bot SLR ke GitHub

## 📋 Langkah-langkah Lengkap:

### 1. Install Git
Download dan install Git dari: https://git-scm.com/download/win
- Pilih "Git for Windows"
- Install dengan default settings
- Restart PowerShell/CMD setelah install

### 2. Konfigurasi Git (Pertama Kali)
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 3. Buat Repository di GitHub
1. Buka https://github.com
2. Login ke akun GitHub Anda
3. Klik tombol **"New"** atau **"+"** → **"New repository"**
4. Isi form:
   - **Repository name**: `slr-bot` atau `bot-extract`
   - **Description**: `SLR Bot untuk ekstraksi data PRISMA 2020`
   - **Visibility**: Public atau Private (sesuai keinginan)
   - **JANGAN** centang "Add a README file"
   - **JANGAN** centang "Add .gitignore"
   - **JANGAN** centang "Choose a license"
5. Klik **"Create repository"**

### 4. Push ke GitHub
Buka PowerShell/CMD di folder `C:\bot_extract` dan jalankan:

```bash
# Inisialisasi repository lokal
git init

# Tambahkan semua file
git add .

# Commit pertama
git commit -m "Initial commit: SLR Bot untuk ekstraksi data PRISMA 2020"

# Tambahkan remote repository (ganti USERNAME dan REPO-NAME)
git remote add origin https://github.com/USERNAME/REPO-NAME.git

# Push ke GitHub
git branch -M main
git push -u origin main
```

### 5. File yang Akan di-Push:
✅ **Core Application:**
- `app.py` - Main Flask application
- `config.py` - Configuration settings
- `run_server.py` - Server runner script
- `setup_nltk.py` - NLTK data setup

✅ **Dependencies & Deployment:**
- `requirements.txt` - Python dependencies
- `Dockerfile` - Docker configuration
- `docker-compose.yml` - Docker Compose setup

✅ **UI & Scripts:**
- `templates/index.html` - Web interface
- `start.bat` - Windows startup script
- `start.sh` - Linux startup script

✅ **Documentation:**
- `README.md` - Documentation lengkap
- `INSTRUCTIONS.md` - Instruksi penggunaan
- `GITHUB_SETUP.md` - Panduan GitHub ini

✅ **Test Files:**
- `test_api.py` - API testing script
- `test_data.csv` - Sample CSV data
- `test_data.txt` - Sample TXT data

✅ **Configuration:**
- `.gitignore` - Git ignore rules

### 6. Setelah Push Berhasil:
- Repository akan muncul di GitHub
- Semua file bot SLR akan tersedia online
- Orang lain bisa clone dan menggunakan bot

### 7. Clone dari GitHub (untuk orang lain):
```bash
git clone https://github.com/USERNAME/REPO-NAME.git
cd REPO-NAME
pip install -r requirements.txt
python setup_nltk.py
python run_server.py
```

## 🎯 Contoh Repository Name:
- `slr-bot`
- `bot-extract`
- `prisma-extractor`
- `literature-review-bot`
- `slr-data-extractor`

## ⚠️ Catatan Penting:
- Ganti `USERNAME` dengan username GitHub Anda
- Ganti `REPO-NAME` dengan nama repository yang Anda buat
- Pastikan Git sudah terinstall sebelum menjalankan perintah
- File `uploads/` dan `results/` tidak akan di-push (ada di .gitignore)

## 🔗 Setelah Push:
Repository Anda akan tersedia di:
`https://github.com/USERNAME/REPO-NAME`

Bot SLR siap digunakan oleh siapa saja! 🎉
