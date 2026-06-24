# 🍵 Mima Matcha — AI Inventory Dashboard

Prototype dashboard AI Inventory Management untuk Mima Matcha,
menggabungkan Rekomendasi 1 (AI Platform) dan Rekomendasi 3 (Human-in-the-Loop).

## Cara menjalankan

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Jalankan app
```bash
streamlit run app.py
```

### 3. Buka di browser
App akan otomatis terbuka di `http://localhost:8501`

---

## Fitur

- **Overview** — Alert AI harian, stats stok, review pagi (Human-in-the-Loop), grafik tren
- **Inventori** — Semua bahan baku + approve/edit/tolak rekomendasi AI
- **Planner Bazar** — Prediksi stok per event, tambah bazar baru
- **Supplier** — Manajemen kontak + lead time (kunci untuk matcha Jepang)

## Deploy ke Streamlit Cloud (gratis)

1. Upload ke GitHub (repo public/private)
2. Buka [share.streamlit.io](https://share.streamlit.io)
3. Hubungkan repo, pilih `app.py` → Deploy

---
*Data saat ini masih dummy/statis. Langkah selanjutnya: koneksi ke Google Sheets atau Grab API.*
