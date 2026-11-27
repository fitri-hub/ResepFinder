
import json
import re
from pathlib import Path
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

# Lokasi file
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "kulinerbdg_recipes.json"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "processed_recipes.json"

# Inisialisasi Sastrawi
stemmer = StemmerFactory().create_stemmer()
stopword_factory = StopWordRemoverFactory()
stopwords = set(stopword_factory.get_stop_words())


def clean_text(text):
    """Membersihkan teks dan mengubahnya menjadi huruf kecil."""
    text = str(text).lower()
    text = re.sub(r"[^a-zA-ZÀ-ÿ0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def tokenize(text):
    """Memecah teks menjadi token."""
    return re.findall(r"[a-zA-ZÀ-ÿ0-9]+", text)


def remove_stopwords(tokens):
    """Menghapus kata umum Bahasa Indonesia."""
    return [word for word in tokens if word not in stopwords]


def stemming(tokens):
    """Mengubah kata menjadi bentuk dasar."""
    return [stemmer.stem(word) for word in tokens]


def preprocess(text):
    cleaned = clean_text(text)
    tokens = tokenize(cleaned)
    filtered = remove_stopwords(tokens)
    stemmed = stemming(filtered)
    return stemmed


def main():
    print("=" * 40)
    print("RESEPFINDER - TEXT PREPROCESSING")
    print("=" * 40)

    # Membaca dataset
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        recipes = json.load(file)

    processed_recipes = []

    for recipe in recipes:
        # Menggabungkan seluruh komponen resep
        ingredients = recipe.get("ingredients", [])
        steps = recipe.get("steps", [])

        if isinstance(ingredients, list):
            ingredients_text = " ".join(map(str, ingredients))
        else:
            ingredients_text = str(ingredients)

        if isinstance(steps, list):
            steps_text = " ".join(map(str, steps))
        else:
            steps_text = str(steps)

        title = recipe.get("title", "")
        description = recipe.get("description", "")

        full_text = " ".join([
            str(title),
            str(description),
            ingredients_text,
            steps_text
        ])

        tokens = preprocess(full_text)

        # Mempertahankan data asli dan menambahkan hasil preprocessing
        processed_recipe = recipe.copy()
        processed_recipe["tokens"] = tokens
        processed_recipe["processed_text"] = " ".join(tokens)

        processed_recipes.append(processed_recipe)

    # Membuat folder output jika belum tersedia
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Menyimpan hasil
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            processed_recipes,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"Jumlah dokumen : {len(processed_recipes)}")
    print(f"Berhasil       : {len(processed_recipes)}")
    print(f"Output         : {OUTPUT_FILE}")

    # Menampilkan contoh hasil
    if processed_recipes:
        sample = processed_recipes[0]
        print("\nCONTOH HASIL PREPROCESSING")
        print("Judul          :", sample.get("title", ""))
        print("Token          :", sample["tokens"][:30])
        print("Processed text :", sample["processed_text"][:300])

    print("\nPreprocessing selesai.")


if __name__ == "__main__":
    main()
