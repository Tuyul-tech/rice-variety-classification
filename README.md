# BNSP Data Scientist Project — Rice Variety Classification

**Project:** Klasifikasi varietas beras Cammeo dan Osmancik menggunakan Machine Learning.

Proyek ini dipilih karena dataset tersedia resmi di UCI Machine Learning Repository, sudah berbentuk fitur numerik hasil ekstraksi citra, memiliki 3.810 observasi, 7 fitur, dan tidak memiliki missing values. Dengan demikian, preprocessing relatif sederhana dan fokus dapat diberikan pada siklus Data Science sampai deployment.

> Batasan penting: model membedakan dua varietas beras yang terdapat pada dataset penelitian di Turki. Model bukan alat untuk mengidentifikasi semua varietas beras Indonesia, bukan sistem grading mutu, dan bukan pengganti pemeriksaan laboratorium/ahli.

## Sumber dataset
- UCI Machine Learning Repository — Rice (Cammeo and Osmancik)
- https://archive.ics.uci.edu/dataset/545/rice%2Bcammeo%2Band%2Bosmancik
- DOI: https://doi.org/10.24432/C5MW4Z
- Lisensi dataset: CC BY 4.0
- Dataset: 3.810 sampel, 7 fitur numerik, target `Class` (Cammeo/Osmancik), tidak ada missing values menurut metadata UCI.

Notebook mengambil data langsung melalui `ucimlrepo` (`fetch_ucirepo(id=545)`). Jadi Anda tidak perlu mencari atau mengunduh CSV secara manual.

## Struktur folder
```text
BNSP_Data_Scientist_Rice_Classification/
├── app.py
├── requirements.txt
├── runtime.txt
├── .gitignore
├── README.md
├── notebooks/
│   └── 01_Rice_Classification_End_to_End.ipynb
├── data/
│   └── README.md
├── models/              # dihasilkan notebook: model.joblib, metadata.json
├── reports/             # dihasilkan notebook: metrics, predictions, figures
└── docs/
    ├── PROJECT_CHARTER.md
    ├── DATA_DICTIONARY.md
    ├── METHODOLOGY.md
    ├── DEPLOYMENT_GUIDE.md
    └── EVIDENCE_CHECKLIST.md
```

## A. Jalankan notebook di Google Colab
1. Ekstrak ZIP.
2. Upload folder proyek ke Google Drive.
3. Buka `notebooks/01_Rice_Classification_End_to_End.ipynb` menggunakan Google Colab.
4. Jalankan sel secara berurutan dari atas sampai bawah.
5. Notebook mengambil dataset dari UCI, melakukan pemeriksaan data, EDA ringkas, membandingkan model, mengevaluasi model terbaik, dan menyimpan artefak.
6. Pastikan file berikut terbentuk:
   - `models/rice_classifier.joblib`
   - `models/metadata.json`
   - `reports/model_comparison.csv`
   - `reports/test_predictions.csv`
   - `reports/confusion_matrix.png`

## B. Jalankan aplikasi secara lokal (opsional)
Buka terminal pada folder proyek:
```bash
pip install -r requirements.txt
streamlit run app.py
```
Aplikasi membaca model dari folder `models/`. Karena itu, jalankan notebook terlebih dahulu.

## C. Deploy ke Streamlit Community Cloud
1. Buat repository GitHub baru, misalnya `bnsp-rice-classification`.
2. Upload isi folder proyek ke repository.
3. Pastikan `app.py`, `requirements.txt`, `runtime.txt`, `models/rice_classifier.joblib`, dan `models/metadata.json` ikut diunggah.
4. Buka https://share.streamlit.io/
5. Login dengan GitHub dan pilih repository.
6. Pilih branch `main`, lalu Main file path `app.py`.
7. Klik Deploy.
8. Setelah aplikasi aktif, uji semua input dan simpan URL serta screenshot sebagai bukti portofolio.

**Penting:** model hasil Colab harus diunggah ke GitHub agar aplikasi online dapat memuat model. Jangan hanya mengunggah notebook. Jika file model terlalu besar untuk GitHub, gunakan penyimpanan artefak yang sesuai.

## D. Apa yang bisa dilakukan aplikasi?
- Memasukkan 7 pengukuran morfologi butir beras.
- Mendapatkan prediksi Cammeo atau Osmancik.
- Melihat probabilitas prediksi (jika model mendukung `predict_proba`).
- Melihat ringkasan performa model.
- Mengunggah CSV untuk prediksi banyak sampel sekaligus.
- Mengunduh hasil prediksi CSV.

## Catatan metodologi
- Ini adalah supervised binary classification.
- Train/test split dilakukan secara stratified.
- Preprocessing berada di dalam `Pipeline` agar tidak terjadi data leakage.
- Model pembanding: Logistic Regression, Random Forest, dan Support Vector Machine.
- Pemilihan model berdasarkan mean cross-validation accuracy pada data training; evaluasi akhir dilaporkan pada hold-out test set.
- Akurasi yang tinggi pada dataset ini tidak otomatis membuktikan performa pada data lapangan/beras lokal. Validasi eksternal dibutuhkan untuk penggunaan nyata.

## Referensi dataset
Cinar, I., & Koklu, M. (2019). Classification of Rice Varieties Using Artificial Intelligence Methods. Rice (Cammeo and Osmancik) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5MW4Z
