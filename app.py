import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Rice Variety Classifier",
    page_icon="🌾",
    layout="wide"
)

ROOT = Path(__file__).parent
MODEL_PATH = ROOT / "models" / "rice_classifier.joblib"
META_PATH = ROOT / "models" / "metadata.json"

FEATURE_INFO = {
    "Area": "Jumlah piksel di dalam batas butir",
    "Perimeter": "Keliling batas butir",
    "Major_Axis_Length": "Panjang sumbu utama",
    "Minor_Axis_Length": "Panjang sumbu minor",
    "Eccentricity": "Ukuran kelonjongan bentuk",
    "Convex_Area": "Luas convex hull dalam piksel",
    "Extent": "Rasio area objek terhadap bounding box",
}

st.title("🌾 Rice Variety Classifier")
st.write("Aplikasi klasifikasi varietas beras Cammeo dan Osmancik menggunakan Machine Learning.")
st.caption("Dataset: UCI Rice (Cammeo and Osmancik), 2019 · 3.810 sampel · 7 fitur morfologi.")

if not MODEL_PATH.exists() or not META_PATH.exists():
    st.error("Artefak model belum ditemukan.")
    st.markdown("""
    **Cara memperbaiki:**
    1. Jalankan seluruh notebook Google Colab.
    2. Pastikan `models/rice_classifier.joblib` dan `models/metadata.json` terbentuk.
    3. Upload folder `models/` ke repository GitHub bersama `app.py`.
    4. Redeploy aplikasi.
    """)
    st.stop()

@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_PATH)
    with open(META_PATH, encoding="utf-8") as f:
        metadata = json.load(f)
    return model, metadata

model, metadata = load_artifacts()
features = metadata["features"]

with st.sidebar:
    st.header("Informasi model")
    st.write(f"**Algoritma:** {metadata['selected_model']}")
    st.write(f"**Jumlah sampel:** {metadata['n_samples']:,}")
    st.write(f"**Fitur:** {metadata['n_features']}")
    st.metric("Test accuracy", f"{metadata['accuracy']:.1%}")
    st.metric("Macro F1-score", f"{metadata['f1_macro']:.3f}")
    if "roc_auc" in metadata:
        st.metric("ROC-AUC", f"{metadata['roc_auc']:.3f}")
    st.caption("Metrik berasal dari hold-out test set, bukan jaminan performa di luar dataset.")

tab1, tab2, tab3 = st.tabs(["Prediksi satu sampel", "Prediksi banyak sampel", "Tentang model"])

with tab1:
    st.subheader("Masukkan pengukuran morfologi")
    st.info("Gunakan nilai yang diperoleh dari proses ekstraksi citra dengan definisi fitur yang sama seperti dataset. Nilai contoh hanya untuk demonstrasi.")
    with st.form("single_prediction"):
        cols = st.columns(2)
        values = {}
        defaults = {
            "Area": 15000.0,
            "Perimeter": 500.0,
            "Major_Axis_Length": 220.0,
            "Minor_Axis_Length": 85.0,
            "Eccentricity": 0.92,
            "Convex_Area": 15300.0,
            "Extent": 0.58,
        }
        for i, feature in enumerate(features):
            with cols[i % 2]:
                values[feature] = st.number_input(
                    feature,
                    min_value=0.0,
                    value=float(defaults.get(feature, 1.0)),
                    format="%.6f",
                    help=FEATURE_INFO.get(feature, "")
                )
        submitted = st.form_submit_button("Klasifikasikan varietas", type="primary")

    if submitted:
        input_df = pd.DataFrame([values], columns=features)
        prediction = model.predict(input_df)[0]
        st.success(f"Prediksi varietas: **{prediction}**")
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(input_df)[0]
            probability_df = pd.DataFrame({
                "Varietas": model.classes_,
                "Probabilitas": probs
            }).sort_values("Probabilitas", ascending=False)
            st.bar_chart(probability_df.set_index("Varietas"))
            st.dataframe(probability_df, use_container_width=True, hide_index=True)
        st.caption("Prediksi hanya untuk dua kelas dalam dataset UCI: Cammeo dan Osmancik.")

with tab2:
    st.subheader("Unggah CSV untuk klasifikasi batch")
    st.write("CSV harus memiliki tujuh kolom fitur dengan nama persis seperti data dictionary.")
    uploaded = st.file_uploader("Pilih file CSV", type=["csv"])
    if uploaded is not None:
        batch = pd.read_csv(uploaded)
        missing = [c for c in features if c not in batch.columns]
        if missing:
            st.error(f"Kolom wajib belum tersedia: {', '.join(missing)}")
        else:
            try:
                batch_input = batch[features].copy()
                predictions = model.predict(batch_input)
                result = batch.copy()
                result["Predicted_Class"] = predictions
                if hasattr(model, "predict_proba"):
                    probabilities = model.predict_proba(batch_input)
                    for idx, cls in enumerate(model.classes_):
                        result[f"Probability_{cls}"] = probabilities[:, idx]
                st.success(f"Berhasil memprediksi {len(result):,} baris.")
                st.dataframe(result.head(100), use_container_width=True)
                st.download_button(
                    "Unduh hasil prediksi CSV",
                    data=result.to_csv(index=False).encode("utf-8"),
                    file_name="rice_variety_predictions.csv",
                    mime="text/csv"
                )
            except Exception as exc:
                st.error(f"Gagal melakukan prediksi: {exc}")

with tab3:
    st.subheader("Informasi proyek")
    st.markdown("""
    **Tujuan:** mengklasifikasikan sampel menjadi Cammeo atau Osmancik berdasarkan tujuh fitur morfologi.

    **Sumber:** [UCI Machine Learning Repository — Rice (Cammeo and Osmancik)](https://archive.ics.uci.edu/dataset/545/rice%2Bcammeo%2Band%2Bosmancik)

    **Lisensi dataset:** CC BY 4.0.

    **Batasan:** dataset hanya mencakup dua varietas beras dari penelitian di Turki. Aplikasi ini tidak mengidentifikasi semua varietas beras Indonesia, tidak menilai mutu beras, dan tidak menerima foto mentah. Pengukuran input harus dihasilkan melalui prosedur ekstraksi fitur yang sebanding.
    """)
    st.write("### Metrik evaluasi")
    st.json({
        "model": metadata["selected_model"],
        "accuracy": metadata["accuracy"],
        "precision_macro": metadata["precision_macro"],
        "recall_macro": metadata["recall_macro"],
        "f1_macro": metadata["f1_macro"],
        "roc_auc": metadata.get("roc_auc", "N/A")
    })
    st.write("### Fitur yang digunakan")
    st.dataframe(pd.DataFrame({
        "Feature": features,
        "Description": [FEATURE_INFO.get(f, "") for f in features]
    }), use_container_width=True, hide_index=True)

st.divider()
st.caption("Prototipe pembelajaran Data Science. Hasil klasifikasi tidak boleh digunakan sebagai sertifikasi varietas atau mutu komersial tanpa validasi independen.")
