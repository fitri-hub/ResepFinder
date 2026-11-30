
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
    page_icon="",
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
        max-width: 1200px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: #545148;
    }

    p {
        color: #716B60;
    }

    /* HEADER */

    .page-header {
        text-align: center;
        padding: 20px 10px 28px 10px;
    }

    .page-label {
        color: #A17D5B;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 3px;
        margin-bottom: 12px;
    }

    .page-title {
        color: #49443C;
        font-size: 38px;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .page-description {
        color: #81796E;
        font-size: 16px;
        line-height: 1.7;
        max-width: 720px;
        margin: 0 auto;
    }

    /* INFORMASI PENGUJIAN */

    .info-card {
        background: #FFFFFF;
        border: 1px solid #E8DFD2;
        border-radius: 14px;
        padding: 18px 22px;
        text-align: center;
        box-shadow: 0 3px 12px rgba(84, 81, 72, 0.04);
    }

    .info-label {
        font-size: 13px;
        color: #8A8175;
        margin-bottom: 7px;
    }

    .info-value {
        font-size: 25px;
        font-weight: 750;
        color: #545148;
    }

    /* METRIC CARDS */

    .metric-card {
        background: #FFFFFF;
        border: 1px solid #E8DFD2;
        border-radius: 16px;
        padding: 20px;
        min-height: 205px;
        box-shadow: 0 4px 14px rgba(84, 81, 72, 0.045);
    }

    .metric-card-title {
        color: #716B60;
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 18px;
    }

    .metric-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin: 12px 0;
    }

    .algorithm-name {
        color: #81796E;
        font-size: 13px;
    }

    .algorithm-value {
        color: #49443C;
        font-size: 21px;
        font-weight: 750;
    }

    .metric-divider {
        border-top: 1px solid #F0EBE2;
        margin: 13px 0;
    }

    .metric-difference {
        color: #A17D5B;
        font-size: 12px;
        font-weight: 650;
        margin-top: 12px;
    }

    /* SECTION */

    .section-heading {
        color: #49443C;
        font-size: 23px;
        font-weight: 750;
        margin-bottom: 5px;
    }

    .section-description {
        color: #81796E;
        font-size: 14px;
        margin-bottom: 18px;
    }

    /* CONCLUSION */

    .conclusion-card {
        background: #FFFFFF;
        border: 1px solid #E8DFD2;
        border-left: 5px solid #A17D5B;
        border-radius: 13px;
        padding: 22px 25px;
        box-shadow: 0 3px 12px rgba(84, 81, 72, 0.04);
    }

    .conclusion-title {
        color: #49443C;
        font-size: 18px;
        font-weight: 750;
        margin-bottom: 10px;
    }

    .conclusion-text {
        color: #716B60;
        font-size: 14px;
        line-height: 1.8;
    }

    .conclusion-highlight {
        background: #F5EFE4;
        color: #72563C;
        border-radius: 9px;
        padding: 13px 16px;
        margin-top: 15px;
        font-size: 14px;
        font-weight: 650;
    }

    .note-text {
        color: #92897D;
        font-size: 12px;
        line-height: 1.6;
        margin-top: 14px;
    }

    /* BUTTON */

    .stButton > button {
        border-radius: 25px;
        border: 1px solid #D8C8B5;
        background: #FFFFFF;
        color: #545148;
        padding: 10px 24px;
        font-weight: 650;
        transition: all 0.25s ease;
    }

    .stButton > button:hover {
        background: #E9DED0;
        color: #49443C;
        border-color: #C8B49D;
        transform: translateY(-2px);
    }

    /* RESPONSIVE */

    @media (max-width: 768px) {
        .page-title {
            font-size: 29px;
        }

        .page-description {
            font-size: 14px;
        }

        .metric-card {
            min-height: 185px;
        }
    }
</style>
""", unsafe_allow_html=True)

# =====================================
# HEADER
# =====================================

st.markdown("""
<div class="page-header">
    <div class="page-label">RESEPFINDER ANALYTICS</div>
    <div class="page-title">Perbandingan Algoritma</div>
    <div class="page-description">
        Analisis dan bandingkan performa algoritma TF-IDF dan BM25
        dalam menemukan resep yang relevan berdasarkan kueri pengguna.
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

# =====================================
# INFORMASI PENGUJIAN
# =====================================

st.markdown(
    '<div class="section-heading">Informasi Pengujian</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Ringkasan konfigurasi pengujian yang digunakan dalam evaluasi.'
    '</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown(f"""
    <div class="info-card">
        <div class="info-label">Jumlah Kueri Pengujian</div>
        <div class="info-value">{evaluation["jumlah_kueri"]}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="info-card">
        <div class="info-label">Jumlah Hasil Teratas (Top-K)</div>
        <div class="info-value">{evaluation["top_k"]}</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()


# =====================================
# DASHBOARD METRIK
# =====================================

st.markdown("## Hasil Evaluasi Algoritma")
st.markdown(
    "Berikut merupakan hasil evaluasi algoritma TF-IDF dan BM25 "
    "berdasarkan empat metrik pengujian."
)

metrics = [
    ("Precision@10", "precision"),
    ("Recall@10", "recall"),
    ("F1@10", "f1"),
    ("Mean Average Precision (MAP)", "ap")
]

columns = st.columns(4, gap="medium")

for column, (label, key) in zip(columns, metrics):
    tfidf_value = tfidf[key] * 100
    bm25_value = bm25[key] * 100
    difference = abs(tfidf_value - bm25_value)

    with column:
        with st.container(border=True):
            st.markdown(f"**{label}**")

            st.metric(
                label="TF-IDF",
                value=f"{tfidf_value:.2f}%"
            )

            st.metric(
                label="BM25",
                value=f"{bm25_value:.2f}%"
            )

            st.caption(
                f"Selisih: {difference:.2f} poin persentase"
            )

st.divider()


# =====================================
# GRAFIK PERBANDINGAN
# =====================================

st.markdown(
    '<div class="section-heading">Grafik Perbandingan Performa</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Grafik berikut memperlihatkan perbandingan nilai setiap metrik '
    'antara algoritma TF-IDF dan BM25.'
    '</div>',
    unsafe_allow_html=True
)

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
    marker_color="#A17D5B",
    text=[f"{value:.2f}%" for value in tfidf_values],
    textposition="outside",
    hovertemplate="<b>TF-IDF</b><br>%{x}<br>Nilai: %{y:.2f}%<extra></extra>"
))

fig.add_trace(go.Bar(
    name="BM25",
    x=metric_names,
    y=bm25_values,
    marker_color="#C9B9A5",
    text=[f"{value:.2f}%" for value in bm25_values],
    textposition="outside",
    hovertemplate="<b>BM25</b><br>%{x}<br>Nilai: %{y:.2f}%<extra></extra>"
))

fig.update_layout(
    barmode="group",
    height=440,
    yaxis_title="Nilai Evaluasi (%)",
    yaxis=dict(
        range=[0, 115],
        ticksuffix="%",
        gridcolor="#EFE9DF",
        zeroline=False
    ),
    xaxis=dict(
        showgrid=False
    ),
    legend=dict(
        title="Algoritma",
        orientation="h",
        yanchor="bottom",
        y=1.08,
        xanchor="right",
        x=1
    ),
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font=dict(
        family="Arial, sans-serif",
        color="#545148"
    ),
    margin=dict(t=65, b=45, l=45, r=25),
    bargap=0.3,
    bargroupgap=0.12,
    hoverlabel=dict(
        bgcolor="#FFFFFF",
        font_color="#545148"
    )
)

st.plotly_chart(
    fig,
    use_container_width=True,
    config={"displayModeBar": False}
)

st.divider()


# =====================================
# KESIMPULAN
# =====================================

st.markdown("## Kesimpulan Evaluasi")

st.markdown(
    "Berdasarkan hasil pengujian terhadap 10 kueri dengan "
    "10 hasil teratas, diperoleh perbandingan performa "
    "algoritma TF-IDF dan BM25 sebagai berikut."
)

st.markdown("### Ringkasan Hasil")

st.write(
    f"Algoritma TF-IDF memperoleh Precision@10 sebesar "
    f"{tfidf['precision'] * 100:.2f}%, sedangkan BM25 "
    f"memperoleh {bm25['precision'] * 100:.2f}%."
)

st.write(
    f"Pada metrik Recall@10, TF-IDF memperoleh "
    f"{tfidf['recall'] * 100:.2f}%, sedangkan BM25 "
    f"memperoleh {bm25['recall'] * 100:.2f}%."
)

st.write(
    f"Untuk metrik F1@10, TF-IDF memperoleh "
    f"{tfidf['f1'] * 100:.2f}%, sedangkan BM25 "
    f"memperoleh {bm25['f1'] * 100:.2f}%."
)

st.write(
    f"Pada metrik Mean Average Precision (MAP), TF-IDF "
    f"memperoleh {tfidf['ap'] * 100:.2f}%, sedangkan BM25 "
    f"memperoleh {bm25['ap'] * 100:.2f}%."
)

st.markdown("### Hasil Perbandingan")

if all(tfidf[key] > bm25[key] for key in ["precision", "recall", "f1", "ap"]):
    st.success(
        "Berdasarkan benchmark yang digunakan, TF-IDF memperoleh "
        "nilai lebih tinggi daripada BM25 pada seluruh metrik evaluasi."
    )
elif all(bm25[key] > tfidf[key] for key in ["precision", "recall", "f1", "ap"]):
    st.success(
        "Berdasarkan benchmark yang digunakan, BM25 memperoleh "
        "nilai lebih tinggi daripada TF-IDF pada seluruh metrik evaluasi."
    )
else:
    st.info(
        "Hasil perbandingan menunjukkan bahwa performa kedua algoritma "
        "bervariasi pada metrik evaluasi yang digunakan."
    )

st.caption(
    "Catatan: Interpretasi hasil bergantung pada benchmark relevansi "
    "yang digunakan. Validasi penilaian relevansi diperlukan agar "
    "kesimpulan semakin kuat."
)

st.divider()


# =====================================
# NAVIGASI
# =====================================

st.divider()

col_back, col_space = st.columns([1, 3])

with col_back:
    if st.button("Kembali ke Beranda"):
        st.switch_page("app.py")
