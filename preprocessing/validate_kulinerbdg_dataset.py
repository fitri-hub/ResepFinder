
import json
from pathlib import Path

DATA_FILE = Path("data/kulinerbdg_recipes.json")

with open(DATA_FILE, "r", encoding="utf-8") as file:
    recipes = json.load(file)

total = len(recipes)

valid = []
incomplete = []

for recipe in recipes:
    title = recipe.get("title")
    description = recipe.get("description")
    ingredients = recipe.get("ingredients")
    steps = recipe.get("steps")
    url = recipe.get("url")

    complete = (
        isinstance(title, str) and bool(title.strip())
        and isinstance(description, str) and bool(description.strip())
        and isinstance(ingredients, list) and len(ingredients) > 0
        and isinstance(steps, list) and len(steps) > 0
        and isinstance(url, str) and bool(url.strip())
    )

    if complete:
        valid.append(recipe)
    else:
        incomplete.append(recipe)

unique_urls = set(
    recipe.get("url")
    for recipe in recipes
    if recipe.get("url")
)

print("================================")
print("RESEPFINDER - DATASET VALIDATION")
print("================================")
print("Total dokumen       :", total)
print("Dokumen lengkap     :", len(valid))
print("Dokumen tidak lengkap:", len(incomplete))
print("URL unik            :", len(unique_urls))
print("Sumber KulinerBDG   :", sum(
    recipe.get("source") == "KulinerBDG"
    for recipe in recipes
))

print("\nKELENGKAPAN KOMPONEN")
print("Judul terisi        :", sum(bool(r.get("title")) for r in recipes))
print("Narasi terisi       :", sum(bool(r.get("description")) for r in recipes))
print("Bahan terisi        :", sum(bool(r.get("ingredients")) for r in recipes))
print("Langkah terisi      :", sum(bool(r.get("steps")) for r in recipes))

if incomplete:
    print("\nCONTOH DOKUMEN TIDAK LENGKAP:")
    for recipe in incomplete[:10]:
        print("-", recipe.get("id"), recipe.get("title"))

print("\nSTATUS AKHIR:")
if total >= 300 and len(valid) == total and len(unique_urls) == total:
    print("LOLOS: 300 dokumen lengkap dan URL unik.")
else:
    print("PERLU PEMERIKSAAN LANJUT.")

print("================================")
