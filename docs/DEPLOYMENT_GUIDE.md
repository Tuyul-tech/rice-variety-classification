# Deployment Guide — Streamlit Community Cloud

## Sebelum deploy
Pastikan sudah ada:
- `app.py`
- `requirements.txt`
- `runtime.txt`
- `models/rice_classifier.joblib`
- `models/metadata.json`

Model dan metadata dihasilkan oleh notebook Google Colab.

## Langkah deploy
1. Buat repository GitHub baru.
2. Upload seluruh isi folder proyek, termasuk folder `models`.
3. Pastikan repository bersifat public jika menggunakan alur deployment gratis standar.
4. Masuk ke https://share.streamlit.io/
5. Hubungkan akun GitHub.
6. Pilih repository dan branch.
7. Isi `app.py` sebagai Main file path.
8. Deploy.
9. Uji prediksi tunggal dan batch.
10. Simpan URL aplikasi, screenshot, dan tanggal deployment.

## Troubleshooting
- `Model belum ditemukan`: notebook belum dijalankan atau folder models belum diunggah.
- `ModuleNotFoundError`: cek requirements.txt dan lakukan reboot/redeploy.
- `FileNotFoundError`: pastikan struktur folder dan nama file sama persis.
- `Model loading error`: jalankan ulang notebook dengan versi scikit-learn yang sesuai requirements, lalu commit ulang model.
