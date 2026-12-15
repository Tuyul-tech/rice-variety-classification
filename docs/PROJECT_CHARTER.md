# Project Charter

## Nama
Rice Variety Classification System — Cammeo vs Osmancik.

## Latar belakang
Klasifikasi varietas beras merupakan salah satu contoh penerapan computer vision dan machine learning pada rantai pasok pangan. Dataset UCI menyediakan pengukuran morfologi butir beras yang telah diekstrak dari citra.

## Tujuan bisnis
Mendemonstrasikan bagaimana pengukuran morfologi dapat digunakan untuk mengklasifikasikan dua varietas beras yang menjadi cakupan dataset.

## Tujuan teknis
Membangun model supervised learning untuk memprediksi label `Class` (Cammeo atau Osmancik) berdasarkan tujuh fitur numerik.

## Pengguna sasaran
Mahasiswa, peneliti, analis data, dan pembelajar Data Science.

## Ruang lingkup
1. Mengambil dataset resmi.
2. Memahami dan memvalidasi data.
3. Melakukan EDA ringkas.
4. Membandingkan beberapa algoritma klasifikasi.
5. Mengevaluasi model terbaik.
6. Menyimpan model.
7. Membuat aplikasi Streamlit.
8. Deploy aplikasi dan dokumentasi.

## Di luar ruang lingkup
- Identifikasi semua varietas beras.
- Penentuan kualitas, kadar air, atau mutu beras.
- Klasifikasi dari foto mentah secara langsung.
- Penggunaan komersial tanpa validasi eksternal.

## Kriteria keberhasilan
Notebook dapat dijalankan ulang, model dievaluasi secara benar, artefak tersimpan, aplikasi dapat melakukan prediksi tunggal dan batch, serta aplikasi berhasil diakses melalui URL publik.
