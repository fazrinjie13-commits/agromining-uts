# AGROMINING - Platform Prediksi Tanaman (Data Mining)

Proyek ini adalah aplikasi web monitoring pertanian yang menggunakan algoritma **Naive Bayes** untuk memberikan rekomendasi tanaman berdasarkan kondisi tanah dan cuaca.

## Fitur Utama
- **Prediksi Akurat**: Menggunakan model Naive Bayes (Akurasi ~98%).
- **Multi-Bahasa**: Mendukung Bahasa Indonesia dan Inggris.
- **Admin Dashboard**: Portal rahasia untuk manajemen data dan monitoring sistem.
- **Print Report**: Fitur cetak laporan hasil analisis otomatis dalam format A4.

## Persyaratan Sistem
Pastikan Anda telah menginstal **Python 3.8+** di komputer Anda.

## Cara Menjalankan Project

1. **Persiapkan Virtual Environment (Opsional tapi disarankan):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Untuk Linux/Mac
   venv\Scripts\activate     # Untuk Windows
   ```

2. **Instal Dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Aplikasi:**
   ```bash
   python app.py
   ```

4. **Akses Website:**
   Buka browser dan akses ke alamat: `http://127.0.0.1:5000`

## Akses Admin
Untuk mengakses panel kontrol admin, buka URL berikut secara manual:
- **URL**: `http://127.0.0.1:5000/login`
- **Username**: `maritani`
- **Password**: `maritani123`

## Struktur File Penting
- `app.py`: Program utama Flask.
- `model_trainer.py`: Script untuk melatih model AI.
- `crop_model.pkl`: Model AI yang sudah terlatih.
- `instance/agromining.db`: Database SQLite untuk riwayat data.

## Deployment (Online)
Jika ingin membuat website ini online agar bisa diakses lewat link PDF:
1. Upload folder ini ke **GitHub**.
2. Hubungkan akun GitHub ke **Render.com**.
3. Pilih "New Web Service" dan hubungkan ke repository proyek ini.
4. Pada bagian **Start Command**, masukkan: `gunicorn app:app`
5. Website akan otomatis online dan Anda akan mendapatkan link publik.
