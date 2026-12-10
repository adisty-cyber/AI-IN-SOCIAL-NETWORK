# Deteksi Emosi pada Komentar Media Sosial Berbahasa Indonesia

Proyek UAS Pengantar Kecerdasan Buatan (tema: AI in social network).

## Deskripsi
Proyek ini bertujuan untuk mengklasifikasikan teks komentar media sosial berbahasa Indonesia ke dalam kategori emosi (`angry`, `fear`, `happy`, `love`, `sad`) serta klasifikasi kategori komentar **netral** dan **buruk** menggunakan pendekatan *Natural Language Processing* (TF-IDF) dengan algoritma **Naive Bayes**, **Logistic Regression**, dan **Support Vector Machine (SVM)**.

## Struktur Proyek
* `app.py` — Aplikasi antarmuka web interaktif berbasis Streamlit untuk demo prediksi.
* `src/train.py` — Skrip utama pelatihan dan evaluasi model deteksi emosi.
* `klasifikasi_netral_buruk.py` — Skrip pemrosesan dan klasifikasi komentar kategori netral dan buruk *(sesuaikan dengan nama file aslimu)*.
* `data/deteksi_emosi.csv` — Dataset komentar media sosial berbahasa Indonesia.
* `requirements.txt` — Daftar pustaka (*library*) Python yang dibutuhkan.

## Cara Menjalankan
## Cara Menjalankan
```bash
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python src/train.py            # melatih model
streamlit run app.py           # demo
```

## Dataset
Dataset utama tersimpan pada `data/deteksi_emosi.csv` yang terdiri dari kumpulan teks/komentar media sosial berbahasa Indonesia beserta kategori label emosi (`angry`, `fear`, `happy`, `love`, `sad`) serta identifikasi komentar **netral** dan **buruk**.

**Sumber & Pembuatan Data:**
* **Generasi Awal (Sintetis):** Sebagian besar data awal dihasilkan menggunakan bantuan AI (Claude AI) untuk mencakup berbagai variasi ekspresi emosi dan sentimen.
* **Pengayaan Manual:** Dataset kemudian ditambahkan dan disesuaikan secara manual dengan kosakata, gaya bahasa sehari-hari, serta ungkapan populer berbahasa Indonesia agar model lebih akurat mengenali konteks percakapan lokal.

## Hasil Evaluasi Model
Berikut adalah perbandingan performa pengujian model pada dataset utama:

| Model | Accuracy | Macro F1 |
| :--- | :---: | :---: |
| Naive Bayes | 0.467 | 0.449 |
| Logistic Regression | 0.467 | 0.449 |
| SVM | 0.467 | 0.449 |

## Etika & Batasan
Model ini hanya memperkirakan kecenderungan emosi dan kategori komentar berdasarkan pola teks, bukan membaca perasaan atau maksud asli seseorang secara mutlak. Hasil prediksinya memiliki kemungkinan meleset.

## Anggota Kelompok
* **Adistya Trias Romadhona** (21108052610001)
* **Amel Galuh Lukhita** (21108052610012)
* **Aziz Sugiyantoro Putro** (21108052610022)
* **Chelsea Novita Aulia** (21108052610029)
 




