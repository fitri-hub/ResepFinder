
import json
import time
from pathlib import Path
from extract_complete_recipe import extract_recipe

URL_FILE = Path("crawler/test_recipe_urls.txt")
OUTPUT_FILE = Path("data/test_recipes.json")

print("================================")
print("RESEPFINDER - TEST COLLECTION")
print("================================")

with open(URL_FILE, "r", encoding="utf-8") as file:
    urls = [line.strip() for line in file if line.strip()]

recipes = []
failed = []

for index, url in enumerate(urls, start=1):
    print(f"\n[{index}/{len(urls)}] Mengambil resep:")
    print(url)

    try:
        recipe = extract_recipe(url)

        if not recipe:
            print("GAGAL: Data resep tidak ditemukan.")
            failed.append(url)
            continue

        # Periksa empat komponen wajib
        title = recipe.get("title")
        description = recipe.get("description")
        ingredients = recipe.get("ingredients", [])
        steps = recipe.get("steps", [])

        if not (
            title and description
            and ingredients and steps
        ):
            print("GAGAL: Komponen resep tidak lengkap.")
            failed.append(url)
            continue

        recipe["id"] = f"TEST-{index:03d}"
        recipe["source"] = "KulinerBDG"

        recipes.append(recipe)

        print("BERHASIL:", title)
        print("Bahan:", len(ingredients))
        print("Langkah:", len(steps))

    except Exception as error:
        print("GAGAL:", error)
        failed.append(url)

    if index < len(urls):
        time.sleep(3)

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(recipes, file, ensure_ascii=False, indent=4)

print("\n================================")
print("HASIL PENGUMPULAN")
print("================================")
print("URL diperiksa :", len(urls))
print("Berhasil      :", len(recipes))
print("Gagal         :", len(failed))
print("Database      :", OUTPUT_FILE)
print("================================")
