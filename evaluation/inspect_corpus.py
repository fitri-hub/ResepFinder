
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "processed_recipes.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    recipes = json.load(file)

print("=" * 50)
print("RESEPFINDER - CORPUS INSPECTION")
print("=" * 50)

print("Jumlah dokumen:", len(recipes))

print("\nCONTOH 20 DOKUMEN")
print("-" * 50)

for doc_id, recipe in enumerate(recipes[:20]):
    print(f"ID       : {doc_id}")
    print(f"Judul    : {recipe.get('title', '')}")
    print(f"Narasi   : {recipe.get('description', '')[:120]}")
    print("-" * 50)
