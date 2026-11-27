
import json
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "processed" / "processed_recipes.json"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "inverted_index.json"


def build_index(recipes):
    inverted_index = defaultdict(dict)

    for doc_id, recipe in enumerate(recipes):
        tokens = recipe.get("tokens", [])

        # Menghitung frekuensi setiap kata dalam dokumen
        term_frequency = {}

        for token in tokens:
            term_frequency[token] = term_frequency.get(token, 0) + 1

        # Menyimpan frekuensi kata berdasarkan ID dokumen
        for term, frequency in term_frequency.items():
            inverted_index[term][str(doc_id)] = frequency

    return dict(inverted_index)


def main():
    print("=" * 40)
    print("RESEPFINDER - INDEXING")
    print("=" * 40)

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        recipes = json.load(file)

    index = build_index(recipes)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(index, file, ensure_ascii=False, indent=4)

    print(f"Jumlah dokumen : {len(recipes)}")
    print(f"Jumlah term    : {len(index)}")
    print(f"Output         : {OUTPUT_FILE}")
    print("\nContoh indeks:")

    for term in list(index.keys())[:5]:
        print(f"{term}: {index[term]}")

    print("\nIndexing selesai.")


if __name__ == "__main__":
    main()
