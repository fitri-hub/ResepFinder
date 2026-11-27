
import json
import sys
from pathlib import Path
from rank_bm25 import BM25Okapi

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "processed_recipes.json"

# Menghubungkan folder preprocessing
PREPROCESS_DIR = BASE_DIR / "preprocessing"
sys.path.insert(0, str(PREPROCESS_DIR))

from preprocess_text import preprocess


class BM25Search:
    def __init__(self):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            self.recipes = json.load(file)

        # Mengambil token dari setiap dokumen
        self.documents = [
            recipe.get("tokens", [])
            for recipe in self.recipes
        ]

        # Membentuk model BM25
        self.bm25 = BM25Okapi(self.documents)

        print("BM25 berhasil diinisialisasi.")
        print(f"Jumlah dokumen : {len(self.recipes)}")

    def search(self, query, top_n=10):
        # Preprocessing kueri
        query_tokens = preprocess(query)

        if not query_tokens:
            return []

        # Menghitung skor BM25
        scores = self.bm25.get_scores(query_tokens)

        # Mengurutkan dokumen berdasarkan skor tertinggi
        ranked_indices = scores.argsort()[::-1]

        results = []

        for index in ranked_indices:
            if scores[index] <= 0:
                continue

            recipe = self.recipes[index]

            results.append({
                "doc_id": int(index),
                "title": recipe.get("title", ""),
                "description": recipe.get("description", ""),
                "ingredients": recipe.get("ingredients", []),
                "steps": recipe.get("steps", []),
                "url": recipe.get("url", ""),
                "score": float(scores[index])
            })

            if len(results) >= top_n:
                break

        return results


if __name__ == "__main__":
    search_engine = BM25Search()

    query = input("\nMasukkan kata kunci resep: ")
    results = search_engine.search(query)

    print("\nHASIL PENCARIAN BM25")
    print("=" * 40)

    if not results:
        print("Tidak ditemukan resep yang relevan.")
    else:
        for rank, result in enumerate(results, start=1):
            print(f"\n{rank}. {result['title']}")
            print(f"Skor relevansi: {result['score']:.4f}")
            print(f"URL: {result['url']}")
