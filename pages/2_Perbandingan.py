
import streamlit as st
import json
from pathlib import Path
import plotly.graph_objects as go

# =====================================
# KONFIGURASI
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent
EVALUATION_FILE = BASE_DIR / "evaluation" / "evaluation_results.json"

st.set_page_config(
    page_title="Perbandingan Algoritma | ResepFinder",
    page_icon="📊",
    layout="wide"
)

# =====================================
# MEMUAT DATA EVALUASI
# =====================================

with open(EVALUATION_FILE, "r", encoding="utf-8") as file:
    evaluation = json.load(file)

tfidf = evaluation["tfidf"]
bm25 = evaluation["bm25"]

# =====================================
# STYLE
# =====================================

st.markdown("""
<style>
    .stApp {
        background-color: #F9F5EA;
    }

    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
    }

    h1, h2, h3 {
        color: #545148;
    }

    .metric-card {
        background-color: #FFFFFF;
        padding: 22px;
        border-radius: 15px;
        border: 1px solid #E8DFD2;
        text-align: center;
    }

    .metric-label {
        color: #81796E;
        font-size: 14px;
    }

    .metric-value {
        color: #545148;
        font-size: 28px;
        font-weight: bold;
    }

    .description {
        color: #81796E;
        font-size: 15px;
    }
</style>
""", unsafe_allow_html=True)

# =====================================
# HEADER
# =====================================

st.title("📊 Perbandingan Algoritma")
st.markdown("""
Bandingkan performa algoritma **TF-IDF** dan **BM25**
dalam menemukan resep yang relevan berdasarkan kueri pengguna.
""")

st.divider()

# =====================================
# INFORMASI PENGUJIAN
# =====================================

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Jumlah Kueri Pengujian",
        evaluation["jumlah_kueri"]
    )

with col2:
    st.metric(
        "Jumlah Hasil Teratas (Top-K)",
        evaluation["top_k"]
    )

st.divider()

# =====================================
# DASHBOARD METRIK
# =====================================

st.subheader("Hasil Evaluasi Algoritma")

metrics = [
    ("Precision@10", "precision"),
    ("Recall@10", "recall"),
    ("F1@10", "f1"),
    ("Mean Average Precision (MAP)", "ap")
]

columns = st.columns(4)

for column, (label, key) in zip(columns, metrics):
    with column:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">
                {tfidf[key] * 100:.2f}%
            </div>
            <div class="metric-label">TF-IDF</div>
            <br>
            <div class="metric-value">
                {bm25[key] * 100:.2f}%
            </div>
            <div class="metric-label">BM25</div>
        </div>
        """, unsafe_allow_html=True)

st.divider()

# =====================================
# GRAFIK PERBANDINGAN
# =====================================

st.subheader("Grafik Perbandingan Performa")

metric_names = [
    "Precision@10",
    "Recall@10",
    "F1@10",
    "MAP"
]

tfidf_values = [
    tfidf["precision"] * 100,
    tfidf["recall"] * 100,
    tfidf["f1"] * 100,
    tfidf["ap"] * 100
]

bm25_values = [
    bm25["precision"] * 100,
    bm25["recall"] * 100,
    bm25["f1"] * 100,
    bm25["ap"] * 100
]

fig = go.Figure()

fig.add_trace(go.Bar(
    name="TF-IDF",
    x=metric_names,
    y=tfidf_values,
    text=[f"{value:.2f}%" for value in tfidf_values],
    textposition="outside"
))

fig.add_trace(go.Bar(
    name="BM25",
    x=metric_names,
    y=bm25_values,
    text=[f"{value:.2f}%" for value in bm25_values],
    textposition="outside"
))

fig.update_layout(
    barmode="group",
    height=450,
    yaxis_title="Nilai Evaluasi (%)",
    yaxis=dict(range=[0, 115]),
    legend_title="Algoritma",
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    margin=dict(t=40, b=40)
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# =====================================
# KESIMPULAN
# =====================================

st.subheader("Kesimpulan Evaluasi")

st.markdown("""
Berdasarkan hasil pengujian terhadap 10 kueri dengan 10 hasil teratas,
algoritma TF-IDF memperoleh nilai lebih tinggi dibandingkan BM25
pada seluruh metrik evaluasi yang digunakan.
""")

st.success("""
TF-IDF menunjukkan performa evaluasi yang lebih baik pada benchmark
yang digunakan dalam pengujian ResepFinder.
""")

st.caption(
    "Catatan: Hasil ini berdasarkan benchmark relevansi yang telah disusun "
    "dan perlu divalidasi agar kesimpulan semakin kuat."
)

# =====================================
# NAVIGASI
# =====================================

st.divider()

if st.button("← Kembali ke Beranda"):
    st.switch_page("app.py")
