# Deteksi Emosi pada Komentar Media Sosial Berbahasa Indonesia

Proyek UAS Pengantar Kecerdasan Buatan (tema: AI di social network).

## Deskripsi
Klasifikasi emosi (angry, fear, happy, love, sad) dari teks komentar
menggunakan TF-IDF dengan Naive Bayes, Logistic Regression, dan SVM.

## Cara Menjalankan
```bash
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python src/train.py            # melatih model
streamlit run app.py           # demo
```

## Dataset
Lihat `data/README.md`.

## Hasil
(isi tabel perbandingan model dan confusion matrix di sini)

## Etika
Model hanya memperkirakan emosi dari teks, bukan membaca perasaan asli seseorang.

## Anggota Kelompok
- Nama 1 - tugas
- Nama 2 - tugas
