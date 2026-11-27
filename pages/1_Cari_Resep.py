
import streamlit as st
import sys
from pathlib import Path

# =====================================
# KONFIGURASI
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent
RETRIEVAL_DIR = BASE_DIR / "retrieval"

sys.path.insert(0, str(RETRIEVAL_DIR))

from tfidf_search import TFIDFSearch
from bm25_search import BM25Search

st.set_page_config(
    page_title="Cari Resep | ResepFinder",
    page_icon="🔎",
    layout="wide"
)

# =====================================
# DESAIN
# =====================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F9F5EA;
    color: #545148;
}

header, footer {
    visibility: hidden;
}

/* Hilangkan elemen carousel dari halaman pencarian */
div[data-testid="stIFrame"] {
    display: none !important;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

.title {
    color: #545148;
    font-size: 38px;
    font-weight: 800;
}

.subtitle {
    color: #737B7E;
    font-size: 16px;
}

.search-box {
    background: #E2D0C4;
    border-radius: 20px;
    padding: 30px;
    margin: 25px 0;
}

.result-title {
    color: #545148;
    font-size: 22px;
    font-weight: 800;
}

.stButton > button {
    background: #545148;
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 45px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #8E7169;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# LOAD MESIN PENCARI
# =====================================

@st.cache_resource
def load_engines():
    return TFIDFSearch(), BM25Search()

try:
    tfidf_engine, bm25_engine = load_engines()
except Exception as error:
    st.error(f"Gagal memuat mesin pencari: {error}")
    st.stop()

# =====================================
# NAVIGASI
# =====================================

st.page_link("app.py", label="← Kembali ke Beranda")

st.markdown("""
<div class="title">Temukan Resep Favoritmu 🍲</div>
<div class="subtitle">
Cari berbagai inspirasi masakan dari koleksi 300 resep ResepFinder.
</div>
""", unsafe_allow_html=True)

# =====================================
# FORM PENCARIAN
# =====================================

st.markdown('<div class="search-box">', unsafe_allow_html=True)

with st.form("search_recipe"):
    query = st.text_input(
        "Apa yang ingin kamu masak?",
        placeholder="Contoh: nasi goreng pedas, ayam, seblak..."
    )

    col1, col2 = st.columns(2)

    with col1:
        algorithm = st.selectbox(
            "Metode pencarian",
            ["TF-IDF", "BM25"]
        )

    with col2:
        top_n = st.selectbox(
            "Jumlah hasil",
            [5, 10, 15, 20]
        )

    submitted = st.form_submit_button(
        "🔎 Cari Resep",
        use_container_width=True
    )

st.markdown('</div>', unsafe_allow_html=True)

# =====================================
# HASIL PENCARIAN
# =====================================

if submitted:
    if not query.strip():
        st.warning("Masukkan kata kunci terlebih dahulu.")

    else:
        with st.spinner("Sedang mencari resep..."):
            if algorithm == "TF-IDF":
                results = tfidf_engine.search(query, top_n=top_n)
            else:
                results = bm25_engine.search(query, top_n=top_n)

        st.markdown(
            f'<div class="result-title">Hasil pencarian: {query}</div>',
            unsafe_allow_html=True
        )

        st.caption(
            f"Metode: {algorithm} | "
            f"Jumlah hasil: {len(results)}"
        )

        if not results:
            st.info("Belum ditemukan resep yang sesuai.")

        for rank, recipe in enumerate(results, start=1):
            with st.container(border=True):
                st.markdown(f"### {rank}. {recipe['title']}")

                st.caption(
                    f"Skor relevansi: {recipe['score']:.4f}"
                )

                description = recipe.get("description", "")
                if description:
                    st.write(description)

                with st.expander("Lihat bahan dan cara memasak"):
                    st.markdown("**Bahan-bahan**")

                    ingredients = recipe.get("ingredients", [])

                    if isinstance(ingredients, list):
                        for item in ingredients:
                            st.write(f"- {item}")
                    else:
                        st.write(ingredients)

                    st.markdown("**Langkah memasak**")

                    steps = recipe.get("steps", [])

                    if isinstance(steps, list):
                        for i, step in enumerate(steps, start=1):
                            st.write(f"{i}. {step}")
                    else:
                        st.write(steps)

                if recipe.get("url"):
                    st.markdown(
                        f"[Lihat resep asli]({recipe['url']})"
                    )
