
import json
import sys
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "processed_recipes.json"

# Menghubungkan folder preprocessing
PREPROCESS_DIR = BASE_DIR / "preprocessing"
sys.path.insert(0, str(PREPROCESS_DIR))

from preprocess_text import preprocess


class TFIDFSearch:
    def __init__(self):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            self.recipes = json.load(file)

        documents = [
            recipe.get("processed_text", "")
            for recipe in self.recipes
        ]

        self.vectorizer = TfidfVectorizer()
        self.document_vectors = self.vectorizer.fit_transform(documents)

        print("TF-IDF berhasil diinisialisasi.")
        print(f"Jumlah dokumen : {len(self.recipes)}")
        print(f"Jumlah fitur   : {len(self.vectorizer.get_feature_names_out())}")

    def search(self, query, top_n=10):
        query_tokens = preprocess(query)
        processed_query = " ".join(query_tokens)

        if not processed_query:
            return []

        query_vector = self.vectorizer.transform([processed_query])

        scores = cosine_similarity(
            query_vector,
            self.document_vectors
        ).flatten()

        ranked_indices = scores.argsort()[::-1]

        results = []

        for index in ranked_indices:
            if scores[index] <= 0:
                continue

            recipe = self.recipes[index]

            results.append({
                "doc_id": index,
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
    search_engine = TFIDFSearch()

    query = input("\nMasukkan kata kunci resep: ")
    results = search_engine.search(query)

    print("\nHASIL PENCARIAN TF-IDF")
    print("=" * 40)

    if not results:
        print("Tidak ditemukan resep yang relevan.")
    else:
        for rank, result in enumerate(results, start=1):
            print(f"\n{rank}. {result['title']}")
            print(f"Skor relevansi: {result['score']:.4f}")
            print(f"URL: {result['url']}")
