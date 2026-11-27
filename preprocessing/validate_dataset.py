
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
FILE = BASE_DIR / "data" / "recipes.json"

with open(FILE, "r", encoding="utf-8") as f:
    recipes = json.load(f)

print("================================")
print("RESEPFINDER - DATA VALIDATION")
print("================================")

print("Total dokumen:", len(recipes))

valid = 0
invalid = 0

for recipe in recipes:
    if (
        recipe.get("title")
        and recipe.get("ingredients")
        and recipe.get("steps")
    ):
        valid += 1
    else:
        invalid += 1

print("Dokumen dengan judul, bahan, dan langkah:", valid)
print("Dokumen tidak lengkap:", invalid)

print("\nCONTOH 5 RESEP")
print("================================")

for recipe in recipes[:5]:
    print("\nID:", recipe["id"])
    print("Judul:", recipe["title"])

    print("Jumlah bahan:", len(recipe["ingredients"]))
    print("Jumlah langkah:", len(recipe["steps"]))

    print("\nContoh bahan:")
    for ingredient in recipe["ingredients"][:3]:
        print("-", ingredient)

    print("\nContoh langkah:")
    for step in recipe["steps"][:2]:
        print("-", step[:200])

print("\nPemeriksaan selesai!")
