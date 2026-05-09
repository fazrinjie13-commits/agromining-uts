from flask import Flask, render_template, request, redirect, url_for, session, flash
from database import db, Prediction
import pickle
import numpy as np
import os
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = 'agromining_super_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///agromining.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# Admin credentials
ADMIN_USERNAME = 'maritani'
ADMIN_PASSWORD = 'maritani123'

# Login decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Translations
TRANSLATIONS = {
    'id': {
        'brand': 'AGROMINING',
        'nav_overview': 'Ringkasan',
        'nav_predict': 'Prediksi',
        'nav_history': 'Riwayat Log',
        'nav_admin': 'Kontrol Admin',
        'status': 'Status Sistem',
        'status_active': 'Aktif',
        'hero_title': 'Ikhtisar Pertanian',
        'hero_subtitle': 'Dashboard data mining pertanian dan rekomendasi tanaman real-time.',
        'new_analysis': 'Analisis Baru',
        'stat_total': 'TOTAL ANALISIS',
        'stat_accuracy': 'AKURASI RATA-RATA',
        'stat_crops': 'TANAMAN AKTIF',
        'stat_health': 'KESEHATAN SISTEM',
        'stat_growth': 'dari bulan lalu',
        'stat_based': 'Berdasarkan Model Naive Bayes',
        'stat_varieties': 'Varietas dipantau',
        'stat_stable': 'Stabil',
        'insight_title': 'Wawasan Strategis',
        'insight_p': 'Platform kami menggunakan data sensor presisi tinggi untuk memetakan kesuburan tanah dan kondisi mikro-klimat. Dengan algoritma Machine Learning, kami memberikan rekomendasi yang meminimalkan risiko gagal panen.',
        'insight_1': 'Optimasi Penggunaan Pupuk NPK',
        'insight_2': 'Analisis Curah Hujan Real-time',
        'insight_3': 'Prediksi Hasil Panen Akurat',
        'launch_btn': 'Luncurkan Prediktor',
        'predict_title': 'Analisis Prediktif',
        'predict_subtitle': 'Masukkan data lapangan untuk menghasilkan rekomendasi tanaman yang paling sesuai.',
        'soil_params': 'Parameter Tanah & Iklim',
        'execute_btn': 'Jalankan Algoritma Data Mining',
        'result_badge': 'HASIL PREDIKSI',
        'result_p': 'Algoritma menyarankan bahwa <strong>{}</strong> adalah tanaman optimal untuk kondisi yang diberikan.',
        'print_btn': 'Cetak Laporan (A4)',
        'view_log_btn': 'Lihat Log',
        'history_title': 'Log Data Historis',
        'history_subtitle': 'Catatan komprehensif dari semua analisis prediktif yang dilakukan oleh sistem.',
        'table_time': 'Waktu',
        'table_recommendation': 'Rekomendasi',
        'no_data': 'Data tidak ditemukan. Mulai analisis baru untuk melihat log.',
        'auth_title': 'Akses Portal Admin',
        'auth_subtitle': 'Autentikasi aman diperlukan untuk mengakses kontrol sistem.',
        'login_btn': 'Autentikasi & Masuk',
        'return_site': 'Kembali ke Situs Publik',
        'admin_title': 'Administrasi Sistem',
        'admin_subtitle': 'Kontrol lanjutan dan manajemen data seluruh sistem.',
        'logout': 'Keluar',
        'admin_entries': 'ENTRI DATABASE',
        'admin_uptime': 'UPTIME SERVER',
        'admin_security': 'STATUS KEAMANAN',
        'admin_encrypted': 'TERENKRIPSI',
        'recent_activity': 'Aktivitas Prediksi Terbaru',
        'showing_last': 'Menampilkan 10 catatan terakhir',
        'actions': 'Aksi',
        'delete': 'Hapus',
        'confirm_delete': 'Silahkan konfirmasi penghapusan data ini?',
        'print_header_p': 'Analisis Data Mining untuk Optimasi Pertanian',
        'print_context': 'Konteks Analisis:',
        'print_footer': 'Dokumen ini adalah analisis otomatis dari Platform AGROMINING.',
        'soil_n': 'Nitrogen Tanah (N)',
        'soil_p': 'Fosfor Tanah (P)',
        'soil_k': 'Kalium Tanah (K)',
        'temp': 'Suhu',
        'hum': 'Kelembapan',
        'rain': 'Curah Hujan'
    },
    'en': {
        'brand': 'AGROMINING',
        'nav_overview': 'Overview',
        'nav_predict': 'Prediction',
        'nav_history': 'History Log',
        'nav_admin': 'Admin Control',
        'status': 'System Status',
        'status_active': 'Active',
        'hero_title': 'Farm Overview',
        'hero_subtitle': 'Real-time agricultural data mining and crop recommendation dashboard.',
        'new_analysis': 'New Analysis',
        'stat_total': 'TOTAL ANALYSES',
        'stat_accuracy': 'AVG. ACCURACY',
        'stat_crops': 'ACTIVE CROPS',
        'stat_health': 'SYSTEM HEALTH',
        'stat_growth': 'from last month',
        'stat_based': 'Based on Naive Bayes Model',
        'stat_varieties': 'Varieties monitored',
        'stat_stable': 'Stable',
        'insight_title': 'Strategic Insights',
        'insight_p': 'Our platform uses high-precision sensor data to map soil fertility and micro-climate conditions. With Machine Learning algorithms, we provide recommendations that minimize the risk of crop failure.',
        'insight_1': 'NPK Fertilizer Use Optimization',
        'insight_2': 'Real-time Rainfall Analysis',
        'insight_3': 'Accurate Crop Yield Prediction',
        'launch_btn': 'Launch Predictor',
        'predict_title': 'Predictive Analysis',
        'predict_subtitle': 'Input field data to generate the most suitable crop recommendation.',
        'soil_params': 'Soil & Climate Parameters',
        'execute_btn': 'Execute Data Mining Algorithm',
        'result_badge': 'PREDICTION RESULT',
        'result_p': 'The algorithm suggests that <strong>{}</strong> is the optimal crop for the provided conditions.',
        'print_btn': 'Print Report (A4)',
        'view_log_btn': 'View Log',
        'history_title': 'Historical Data Logs',
        'history_subtitle': 'Comprehensive record of all predictive analysis performed by the system.',
        'table_time': 'Timestamp',
        'table_recommendation': 'Recommendation',
        'no_data': 'No historical data found. Start a new analysis to see logs.',
        'auth_title': 'Access Admin Portal',
        'auth_subtitle': 'Secure authentication required to access system controls.',
        'login_btn': 'Authenticate & Log In',
        'return_site': 'Return to Public Site',
        'admin_title': 'System Administration',
        'admin_subtitle': 'Advanced controls and system-wide data management.',
        'logout': 'Logout',
        'admin_entries': 'DATABASE ENTRIES',
        'admin_uptime': 'SERVER UPTIME',
        'admin_security': 'SECURITY STATUS',
        'admin_encrypted': 'ENCRYPTED',
        'recent_activity': 'Recent Prediction Activity',
        'showing_last': 'Showing last 10 records',
        'actions': 'Actions',
        'delete': 'Delete',
        'confirm_delete': 'Please confirm deletion of this data?',
        'print_header_p': 'Data Mining Analysis for Agricultural Optimization',
        'print_context': 'Analysis Context:',
        'print_footer': 'This document is an automated analysis from the AGROMINING Platform.',
        'soil_n': 'Soil Nitrogen (N)',
        'soil_p': 'Soil Phosphorus (P)',
        'soil_k': 'Soil Potassium (K)',
        'temp': 'Temperature',
        'hum': 'Humidity',
        'rain': 'Rainfall'
    }
}

@app.context_processor
def inject_translations():
    lang = session.get('lang', 'id')
    return {'t': TRANSLATIONS.get(lang, TRANSLATIONS['id']), 'current_lang': lang}

@app.route('/set-lang/<lang>')
def set_lang(lang):
    if lang in TRANSLATIONS:
        session['lang'] = lang
    return redirect(request.referrer or url_for('index'))
MODEL_PATH = 'crop_model.pkl'
model = None
if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)

# Create database
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        try:
            # Get input data
            n = float(request.form['n'])
            p = float(request.form['p'])
            k = float(request.form['k'])
            temp = float(request.form['temp'])
            hum = float(request.form['hum'])
            ph = float(request.form['ph'])
            rain = float(request.form['rain'])

            # Predict
            features = np.array([[n, p, k, temp, hum, ph, rain]])
            prediction = model.predict(features)[0]

            # Save to database
            new_pred = Prediction(
                n_value=n, p_value=p, k_value=k,
                temperature=temp, humidity=hum, ph=ph,
                rainfall=rain, prediction_result=prediction
            )
            db.session.add(new_pred)
            db.session.commit()

            return render_template('predict.html', 
                                result=prediction, 
                                inputs=request.form)
        except Exception as e:
            return f"Error: {e}"
            
    return render_template('predict.html')

@app.route('/history')
@login_required
def history():
    predictions = Prediction.query.order_by(Prediction.created_at.desc()).all()
    return render_template('history.html', predictions=predictions)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == ADMIN_USERNAME and request.form['password'] == ADMIN_PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('admin'))
        else:
            flash('Invalid credentials, please try again.')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('index'))

@app.route('/admin')
@login_required
def admin():
    stats = {
        'total_predictions': Prediction.query.count(),
        'recent_activity': Prediction.query.order_by(Prediction.created_at.desc()).limit(10).all()
    }
    return render_template('admin.html', stats=stats)

@app.route('/admin/delete/<int:id>')
@login_required
def delete_prediction(id):
    pred = Prediction.query.get(id)
    if pred:
        db.session.delete(pred)
        db.session.commit()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)
