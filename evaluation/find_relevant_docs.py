
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "processed_recipes.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    recipes = json.load(file)

queries = [
    "nasi goreng",
    "mie ayam",
    "seblak",
    "soto",
    "rendang",
    "ayam goreng",
    "sambal",
    "ikan bakar",
    "sayur asem",
    "nasi liwet"
]

print("=" * 60)
print("RESEPFINDER - RELEVANCE CANDIDATE INSPECTION")
print("=" * 60)

for query in queries:
    print(f"\nKUERI: {query}")
    print("-" * 60)

    found = 0

    for doc_id, recipe in enumerate(recipes):
        title = str(recipe.get("title", "")).lower()

        if query.lower() in title:
            print(f"ID {doc_id}: {recipe.get('title', '')}")
            found += 1

    print(f"Jumlah kandidat: {found}")

print("\nPemeriksaan kandidat selesai.")
