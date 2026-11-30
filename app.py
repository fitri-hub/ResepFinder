
import streamlit as st
from pathlib import Path
import sys
from streamlit import switch_page

BASE_DIR = Path(__file__).resolve().parent

RETRIEVAL_DIR = BASE_DIR / "retrieval"
sys.path.insert(0, str(RETRIEVAL_DIR))

from tfidf_search import TFIDFSearch
from bm25_search import BM25Search
import streamlit.components.v1 as components
import html
import mimetypes
import base64

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "assets" / "images"

st.set_page_config(
    page_title="ResepFinder",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    /* Hilangkan batas lebar halaman */
    .stApp {
        margin: 0;
        padding: 0;
    }

    .block-container {
        max-width: 100% !important;
        padding: 0 !important;
        margin: 0 !important;
    }

    /* Hilangkan jarak bagian atas */
    [data-testid="stMainBlockContainer"] {
        padding-top: 0 !important;
    }

    div[data-testid="stIFrame"] {
    width: 100vw !important;
    max-width: 100vw !important;
    margin-left: calc(50% - 50vw) !important;
    padding: 0 !important;
    }

    div[data-testid="stIFrame"] iframe {
    width: 100% !important;
    display: block;
    border: none !important;
    }

</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_engines():
    return TFIDFSearch(), BM25Search()

tfidf_engine, bm25_engine = load_engines()

# =====================================
# CSS DAN ANIMASI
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

.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 5px 25px;
}

.logo {
    font-size: 25px;
    font-weight: 800;
    color: #545148;
}

.logo span {
    color: #8E7169;
}

.nav-label {
    color: #737B7E;
    font-size: 14px;
}

.hero-button {
    display: inline-block;
    margin-top: 20px;
    padding: 14px 27px;
    border-radius: 10px;
    background: #545148;
    color: #F9F5EA !important;
    text-decoration: none !important;
    font-weight: 700;
    transition: .3s;
}

.hero-button:hover {
    background: #8E7169;
    transform: translateY(-3px);
}

.section-heading {
    margin-top: 55px;
    margin-bottom: 8px;
    color: #545148;
    font-size: 30px;
    font-weight: 800;
}

.section-description {
    color: #737B7E;
    margin-bottom: 25px;
}

.marquee {
    width: 100%;
    overflow: hidden;
    padding: 12px 0 25px;
}

.marquee-track {
    display: flex;
    width: max-content;
    gap: 22px;
    animation: scrollFood 28s linear infinite;
}

.marquee:hover .marquee-track {
    animation-play-state: paused;
}

.food-card {
    width: 245px;
    flex-shrink: 0;
    background: #FFFFFF;
    border-radius: 18px;
    overflow: hidden;
    border: 1px solid #E5DED5;
    box-shadow: 0 5px 18px rgba(84,81,72,.07);
    transition: transform .3s;
}

.food-card:hover {
    transform: translateY(-7px);
}

.food-card img {
    width: 100%;
    height: 165px;
    object-fit: cover;
    display: block;
}

.food-info {
    padding: 15px;
}

.food-info h3 {
    color: #545148;
    font-size: 17px;
    margin: 0;
    font-weight: 700;
}

.food-info p {
    color: #8E7169;
    font-size: 12px;
    margin: 6px 0 0;
}

@keyframes scrollFood {
    from {
        transform: translateX(0);
    }
    to {
        transform: translateX(-50%);
    }
}

.feature {
    background: #FFFFFF;
    border: 1px solid #E5DED5;
    border-radius: 18px;
    padding: 25px;
    height: 100%;
}

.feature h3 {
    color: #545148;
}

.feature p {
    color: #737B7E;
    line-height: 1.7;
}

.footer {
    text-align: center;
    color: #737B7E;
    padding: 35px 0 10px;
    font-size: 13px;
}

@media (max-width: 700px) {

    .food-card {
        width: 205px;
    }
}


/* =====================================
   TOMBOL HERO BERANDA
===================================== */

.st-key-hero_section {
    position: relative;
}

.st-key-hero_section .st-key-btn_cari_resep,
.st-key-hero_section .st-key-btn_perbandingan {
    position: absolute;
    top: 600px;
    z-index: 20;
    width: 220px;
}

.st-key-hero_section .st-key-btn_cari_resep {
    left: calc(50% - 230px);
}

.st-key-hero_section .st-key-btn_perbandingan {
    left: calc(50% + 10px);
}

.st-key-hero_section .st-key-btn_cari_resep button,
.st-key-hero_section .st-key-btn_perbandingan button {
    width: 100%;
    min-height: 48px;
    border-radius: 30px;
    background: #F9F5EA;
    color: #545148;
    border: 1px solid rgba(249, 245, 234, 0.8);
    font-size: 14px;
    font-weight: 700;
    transition: all 0.3s ease;
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.2);
}

.st-key-hero_section .st-key-btn_cari_resep button:hover,
.st-key-hero_section .st-key-btn_perbandingan button:hover {
    background: #E2D0C4;
    color: #545148;
    border-color: #E2D0C4;
    transform: translateY(-3px);
}

</style>
""", unsafe_allow_html=True)

# =====================================
# HERO FULL SCREEN BERANDA
# =====================================

hero_image = IMAGE_DIR / "hero_food.jpg"

if hero_image.exists():
    with open(hero_image, "rb") as image_file:
        hero_base64 = base64.b64encode(image_file.read()).decode()

    hero_html = f"""
    <style>
        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            font-family: Arial, sans-serif;
        }}

        .hero {{
            position: relative;
            width: 100%;
            height: 100vh;
            min-height: 100px;
            background-image:
                linear-gradient(
                    rgba(20, 17, 15, 0.55),
                    rgba(20, 17, 15, 0.55)
                ),
                url("data:image/jpeg;base64,{hero_base64}");
            background-size: cover;
            background-position: center;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            overflow: hidden;
        }}

        .hero-content {{
            position: relative;
            z-index: 2;
            max-width: 850px;
            padding: 30px;
            color: #F9F5EA;
        }}

        .hero-content h1 {{
            font-size: clamp(38px, 5vw, 65px);
            line-height: 1.15;
            margin: 15px 0;
            font-weight: 800;
        }}

        .hero-content p {{
            font-size: 17px;
            line-height: 1.8;
            color: #F0EAE2;
        }}

        .hero-label {{
            letter-spacing: 4px;
            font-size: 13px;
            font-weight: bold;
            color: #E2D0C4;
        }}

        .hero-button {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            margin-top: 25px;
            padding: 15px 35px;
            border-radius: 30px;
            background: #F9F5EA;
            color: #545148 !important;
            text-decoration: none;
            font-size: 16px;
            font-weight: bold;
            box-shadow: 0 5px 18px rgba(0,0,0,0.2);
            transition: all 0.3s ease;
        }}

        .hero-button:hover {{
            background: #E2D0C4;
            transform: translateY(-3px);
        }}

        /* Efek blur dan gradasi di bawah hero */
        .hero::after {{
            content: "";
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 150px;
            background: linear-gradient(
                to bottom,
                transparent,
                #F9F5EA
            );
            backdrop-filter: blur(3px);
            -webkit-backdrop-filter: blur(3px);
            mask-image: linear-gradient(
                to bottom,
                transparent,
                black
            );
            pointer-events: none;
        }}
    </style>

    <section class="hero">
        <div class="hero-content">
            <div class="hero-label">WELCOME TO RESEPFINDER</div>

            <h1>
                Temukan Resep Lezat
                untuk Setiap Momen
            </h1>

            <p>
                Jelajahi berbagai resep masakan Nusantara.
                Temukan inspirasi hidangan favoritmu
                dengan mudah melalui ResepFinder.
            </p>
        </div>
    </section>
    """


    with st.container(key="hero_section"):

        components.html(
            hero_html,
            height=750,
            scrolling=False
        )

        # Tombol menuju halaman pencarian resep
        if st.button(
            "Mulai Cari Resep",
            key="btn_cari_resep"
        ):
            st.switch_page("pages/1_Cari_Resep.py")

        # Tombol menuju halaman perbandingan algoritma
        if st.button(
            "Lihat Perbandingan Algoritma",
            key="btn_perbandingan"
        ):
            st.switch_page("pages/2_Perbandingan.py")


# =====================================
# FOOD CAROUSEL
# =====================================


st.markdown("""
<div class="section-heading">Jelajahi Cita Rasa Nusantara</div>
<div class="section-description">
    Berbagai hidangan lezat untuk menemani hari-harimu.
</div>
""", unsafe_allow_html=True)

foods = [
    ("nasi_goreng.jpg", "Nasi Goreng", "Favorit sepanjang masa"),
    ("rendang.jpg", "Rendang", "Kaya rempah khas Nusantara"),
    ("sate_ayam.jpg", "Sate Ayam", "Gurih dengan bumbu kacang"),
    ("mie_ayam.jpg", "Mie Ayam", "Lezat dan menggugah selera"),
    ("soto_ayam.jpg", "Soto Ayam", "Hangat dan penuh cita rasa"),
    ("seblak.jpg", "Seblak", "Pedas dan nikmat")
]

# =====================================
# ANIMASI FOOD CAROUSEL
# =====================================

cards = ""

for filename, title, description in foods:
    image_path = IMAGE_DIR / filename

    if image_path.exists():
        image_data = base64.b64encode(
            image_path.read_bytes()
        ).decode("utf-8")

        mime_type = mimetypes.guess_type(str(image_path))[0] or "image/jpeg"

        cards += f"""
        <div class="food-card">
            <img src="data:{mime_type};base64,{image_data}">
            <div class="food-info">
                <h3>{html.escape(title)}</h3>
                <p>{html.escape(description)}</p>
            </div>
        </div>
        """

    else:
        st.warning(f"Gambar tidak ditemukan: {filename}")

carousel_html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    background: transparent;
    font-family: Arial, sans-serif;
}}

.marquee {{
    width: 100%;
    overflow: hidden;
    padding: 10px 0 20px;
}}

.marquee-track {{
    display: flex;
    width: max-content;
    gap: 20px;
    animation: scrollFood 28s linear infinite;
}}

.marquee:hover .marquee-track {{
    animation-play-state: paused;
}}

.food-card {{
    width: 245px;
    flex-shrink: 0;
    background: white;
    border-radius: 16px;
    overflow: hidden;
    border: 1px solid #E5DED5;
    box-shadow: 0 4px 15px rgba(84,81,72,.08);
    transition: transform .3s;
}}

.food-card:hover {{
    transform: translateY(-6px);
}}

.food-card img {{
    display: block;
    width: 100%;
    height: 165px;
    object-fit: cover;
}}

.food-info {{
    padding: 14px;
}}

.food-info h3 {{
    color: #545148;
    font-size: 17px;
    margin: 0;
}}

.food-info p {{
    color: #8E7169;
    font-size: 12px;
    margin: 7px 0 0;
}}

@keyframes scrollFood {{
    from {{ transform: translateX(0); }}
    to {{ transform: translateX(-50%); }}
}}
</style>
</head>

<body>
<div class="marquee">
    <div class="marquee-track">
        {cards}
        {cards}
    </div>
</div>
</body>
</html>
"""

components.html(
    carousel_html,
    height=245,
    scrolling=False
)

# =====================================
# FITUR
# =====================================

st.markdown("""
<div class="section-heading">Kenali ResepFinder</div>
<div class="section-description">
    Pencarian resep dengan teknologi Information Retrieval.
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature">
        <h3> Pencarian Resep</h3>
        <p>Temukan resep berdasarkan nama makanan
        maupun kata kunci bahan masakan.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature">
        <h3> 300 Koleksi Resep</h3>
        <p>Jelajahi kumpulan resep kuliner yang
        telah dikumpulkan dan diproses.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature">
        <h3> Dua Algoritma</h3>
        <p>Gunakan TF-IDF dan BM25 untuk
        menemukan serta membandingkan hasil pencarian.</p>
    </div>
    """, unsafe_allow_html=True)



# =====================================
# FOOTER
# =====================================

st.markdown("""
<div class="footer">
    © 2026 ResepFinder · Vertical Search Engine for Culinary Recipes
</div>
""", unsafe_allow_html=True)
