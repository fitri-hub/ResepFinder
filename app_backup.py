
import streamlit as st
import sys
import json
from pathlib import Path

# ==========================================
# KONFIGURASI APLIKASI
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

RETRIEVAL_DIR = BASE_DIR / "retrieval"
sys.path.insert(0, str(RETRIEVAL_DIR))

from tfidf_search import TFIDFSearch
from bm25_search import BM25Search

st.set_page_config(
    page_title="ResepFinder",
    page_icon="🍲",
    layout="wide"
)

# ==========================================
# DESAIN CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #f7f9f5;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(120deg, #173f32, #286b4e);
    padding: 42px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 8px;
}

.hero p {
    color: #dcece2;
    font-size: 16px;
}

.metric-card {
    background: white;
    border: 1px solid #e5ebe4;
    padding: 20px;
    border-radius: 14px;
}

.metric-label {
    color: #6b786e;
    font-size: 13px;
}

.metric-value {
    color: #1d513a;
    font-size: 28px;
    font-weight: 800;
}

.recipe-card {
    background: white;
    border: 1px solid #e5ebe4;
    padding: 20px;
    border-radius: 14px;
    margin-bottom: 14px;
}

.recipe-card h3 {
    color: #204d37;
    margin-top: 0;
}

.score {
    color: #28734c;
    font-weight: 700;
    font-size: 14px;
}

.section-title {
    color: #204d37;
    font-size: 24px;
    font-weight: 800;
    margin-top: 20px;
}

.stButton > button {
    background-color: #286b4e;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
    min-height: 42px;
}

.stButton > button:hover {
    background-color: #173f32;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# INISIALISASI MESIN PENCARI
# ==========================================

@st.cache_resource
def load_engines():
    tfidf = TFIDFSearch()
    bm25 = BM25Search()
    return tfidf, bm25

try:
    tfidf_engine, bm25_engine = load_engines()
    engine_ready = True
except Exception as error:
    engine_ready = False
    st.error(f"Gagal memuat mesin pencari: {error}")

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🍲 ResepFinder</h1>
    <p>
        Temukan inspirasi masakan favoritmu dengan teknologi
        Information Retrieval menggunakan TF-IDF dan BM25.
    </p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# INFORMASI DATASET
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Koleksi Resep", "300")

with col2:
    st.metric("Algoritma", "2")

with col3:
    st.metric("Kueri Evaluasi", "10")

st.divider()

# ==========================================
# NAVIGASI
# ==========================================

tab_search, tab_compare, tab_about = st.tabs([
    "🔎 Pencarian Resep",
    "📊 Perbandingan Algoritma",
    "ℹ️ Tentang"
])

# ==========================================
# TAB 1 - PENCARIAN RESEP
# ==========================================

with tab_search:
    st.markdown(
        '<div class="section-title">Cari Resep Masakan</div>',
        unsafe_allow_html=True
    )

    st.write("Masukkan nama masakan atau bahan yang ingin kamu cari.")

    query = st.text_input(
        "Kata kunci pencarian",
        placeholder="Contoh: nasi goreng, ayam pedas, seblak..."
    )

    col1, col2 = st.columns([2, 1])

    with col1:
        selected_algorithm = st.selectbox(
            "Pilih algoritma",
            ["TF-IDF", "BM25", "Bandingkan Keduanya"]
        )

    with col2:
        top_n = st.selectbox(
            "Jumlah hasil",
            [5, 10, 15, 20]
        )

    search_button = st.button(
        "🔍 Cari Resep",
        use_container_width=True
    )

    if search_button:
        if not query.strip():
            st.warning("Masukkan kata kunci pencarian terlebih dahulu.")

        elif engine_ready:
            if selected_algorithm == "TF-IDF":
                results = tfidf_engine.search(query, top_n=top_n)
                result_groups = [("TF-IDF", results)]

            elif selected_algorithm == "BM25":
                results = bm25_engine.search(query, top_n=top_n)
                result_groups = [("BM25", results)]

            else:
                tfidf_results = tfidf_engine.search(query, top_n=top_n)
                bm25_results = bm25_engine.search(query, top_n=top_n)

                result_groups = [
                    ("TF-IDF", tfidf_results),
                    ("BM25", bm25_results)
                ]

            for algorithm, results in result_groups:
                st.markdown(f"### Hasil Pencarian {algorithm}")
                st.caption(f"{len(results)} resep ditemukan.")

                if not results:
                    st.info("Tidak ditemukan resep yang cocok.")
                    continue

                for rank, recipe in enumerate(results, start=1):
                    score = recipe.get("score", 0)

                    with st.container(border=True):
                        st.markdown(
                            f"### {rank}. {recipe.get('title', 'Tanpa Judul')}"
                        )

                        st.caption(
                            f"Algoritma: {algorithm} | "
                            f"Skor: {score:.4f}"
                        )

                        description = recipe.get("description", "")
                        if description:
                            st.write(description)

                        ingredients = recipe.get("ingredients", [])
                        steps = recipe.get("steps", [])

                        with st.expander("Lihat bahan dan langkah memasak"):
                            st.markdown("**Bahan-bahan**")

                            if isinstance(ingredients, list):
                                for ingredient in ingredients:
                                    st.write(f"- {ingredient}")
                            else:
                                st.write(ingredients)

                            st.markdown("**Langkah memasak**")

                            if isinstance(steps, list):
                                for i, step in enumerate(steps, start=1):
                                    st.write(f"{i}. {step}")
                            else:
                                st.write(steps)

                        url = recipe.get("url", "")
                        if url:
                            st.markdown(f"[Lihat resep asli]({url})")

# ==========================================
# TAB 2 - PERBANDINGAN ALGORITMA
# ==========================================

with tab_compare:
    st.markdown(
        '<div class="section-title">Perbandingan TF-IDF dan BM25</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Bandingkan hasil pencarian kedua algoritma menggunakan "
        "kata kunci yang sama."
    )

    compare_query = st.text_input(
        "Kata kunci perbandingan",
        placeholder="Contoh: nasi goreng pedas",
        key="compare_query"
    )

    if st.button("Bandingkan Hasil", use_container_width=True):
        if not compare_query.strip():
            st.warning("Masukkan kata kunci terlebih dahulu.")

        elif engine_ready:
            col1, col2 = st.columns(2)

            tfidf_results = tfidf_engine.search(
                compare_query, top_n=10
            )
            bm25_results = bm25_engine.search(
                compare_query, top_n=10
            )

            with col1:
                st.markdown("### TF-IDF")

                if not tfidf_results:
                    st.info("Tidak ada hasil.")
                else:
                    for rank, recipe in enumerate(tfidf_results, start=1):
                        st.markdown(
                            f"**{rank}. {recipe['title']}**"
                        )
                        st.caption(
                            f"Skor: {recipe['score']:.4f}"
                        )

            with col2:
                st.markdown("### BM25")

                if not bm25_results:
                    st.info("Tidak ada hasil.")
                else:
                    for rank, recipe in enumerate(bm25_results, start=1):
                        st.markdown(
                            f"**{rank}. {recipe['title']}**"
                        )
                        st.caption(
                            f"Skor: {recipe['score']:.4f}"
                        )

    st.divider()
    st.markdown("### Hasil Evaluasi Benchmark")

    evaluation_file = (
        BASE_DIR / "evaluation" / "evaluation_results.json"
    )

    if evaluation_file.exists():
        with open(evaluation_file, "r", encoding="utf-8") as file:
            evaluation = json.load(file)

        tfidf = evaluation["tfidf"]
        bm25 = evaluation["bm25"]

        comparison_data = {
            "Metrik": [
                "Precision@10",
                "Recall@10",
                "F1@10",
                "MAP"
            ],
            "TF-IDF": [
                tfidf["precision"],
                tfidf["recall"],
                tfidf["f1"],
                tfidf["ap"]
            ],
            "BM25": [
                bm25["precision"],
                bm25["recall"],
                bm25["f1"],
                bm25["ap"]
            ]
        }

        st.dataframe(
            comparison_data,
            use_container_width=True,
            hide_index=True
        )

        chart_data = {
            "Metrik": [
                "Precision@10",
                "Recall@10",
                "F1@10",
                "MAP"
            ],
            "TF-IDF": comparison_data["TF-IDF"],
            "BM25": comparison_data["BM25"]
        }

        st.bar_chart(
            chart_data,
            x="Metrik",
            y=["TF-IDF", "BM25"],
            use_container_width=True
        )

        winner = (
            "TF-IDF"
            if sum(tfidf.values()) > sum(bm25.values())
            else "BM25"
        )

        st.success(
            f"Berdasarkan rata-rata empat metrik, "
            f"{winner} memperoleh hasil lebih tinggi."
        )

    else:
        st.warning("File hasil evaluasi belum ditemukan.")

# ==========================================
# TAB 3 - TENTANG APLIKASI
# ==========================================

with tab_about:
    st.markdown(
        '<div class="section-title">Tentang ResepFinder</div>',
        unsafe_allow_html=True
    )

    st.write("""
    ResepFinder merupakan mesin pencari vertikal yang berfokus
    pada informasi resep masakan.

    Sistem ini menerapkan dua metode Information Retrieval:

    **1. TF-IDF (Term Frequency-Inverse Document Frequency)**

    Mengukur bobot kata berdasarkan frekuensi kemunculannya
    dalam dokumen dan keseluruhan koleksi.

    **2. BM25 (Best Matching 25)**

    Menggunakan frekuensi kata, inverse document frequency,
    serta normalisasi panjang dokumen untuk menentukan
    relevansi hasil pencarian.

    Kedua algoritma digunakan untuk mencari dan mengurutkan
    dokumen resep berdasarkan relevansi terhadap kueri pengguna.
    """)

    st.markdown("### Informasi Sistem")

    st.write("- Nama aplikasi: ResepFinder")
    st.write("- Jenis sistem: Vertical Search Engine")
    st.write("- Domain: Resep Kuliner")
    st.write("- Jumlah dokumen: 300")
    st.write("- Metode: TF-IDF dan BM25")
    st.write("- Framework UI: Streamlit")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>ResepFinder | Vertical Search Engine "
    "for Culinary Recipes</center>",
    unsafe_allow_html=True
)
