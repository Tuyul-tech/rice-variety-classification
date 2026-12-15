# Metodologi

## Jenis masalah
Supervised learning — binary classification.

## Target
`Class`, terdiri dari Cammeo dan Osmancik.

## Fitur
Tujuh fitur numerik morfologi butir beras.

## Rencana eksperimen
- Split stratified 80:20.
- Pipeline preprocessing: StandardScaler untuk Logistic Regression dan SVM; Random Forest tidak memerlukan standardisasi, tetapi tetap menggunakan pipeline.
- Cross-validation 5-fold pada data training untuk memilih kandidat model.
- Evaluasi final pada hold-out test set.
- Metrik: accuracy, precision, recall, F1-score, confusion matrix, ROC-AUC bila tersedia.

## Pencegahan data leakage
Scaler dipasang di dalam pipeline dan hanya dipelajari dari fold training. Test set tidak digunakan untuk memilih model.

## Batasan
Dataset berasal dari dua varietas beras tertentu di Turki. Kinerja pada populasi, alat pencitraan, kondisi pengambilan gambar, atau varietas lain dapat berbeda.
