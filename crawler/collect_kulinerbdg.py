
import json
import time
from pathlib import Path
from extract_complete_recipe import extract_recipe

URL_FILE = Path("crawler/recipe_urls.txt")
OUTPUT_FILE = Path("data/kulinerbdg_recipes.json")

print("================================")
print("RESEPFINDER - KULINERBDG COLLECTION")
print("================================")

with open(URL_FILE, "r", encoding="utf-8") as file:
    urls = list(dict.fromkeys(
        line.strip() for line in file if line.strip()
    ))

recipes = []
failed = []

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

for index, url in enumerate(urls, start=1):
    print(f"\n[{index}/{len(urls)}] Mengambil resep...")
    print(url)

    try:
        recipe = extract_recipe(url)

        if not recipe:
            raise ValueError("Data resep tidak ditemukan")

        title = recipe.get("title")
        description = recipe.get("description")
        ingredients = recipe.get("ingredients", [])
        steps = recipe.get("steps", [])

        if not (
            title
            and description
            and ingredients
            and steps
            and recipe.get("url")
        ):
            raise ValueError("Komponen resep tidak lengkap")

        recipe["id"] = f"KBDG-{index:03d}"
        recipe["source"] = "KulinerBDG"

        recipes.append(recipe)

        print("BERHASIL:", title)
        print("Narasi  :", bool(description))
        print("Bahan   :", len(ingredients))
        print("Langkah :", len(steps))

    except Exception as error:
        failed.append({
            "url": url,
            "error": str(error)
        })
        print("GAGAL:", error)

    # Simpan progres setiap URL agar data tidak hilang
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(recipes, file, ensure_ascii=False, indent=4)

    # Jeda untuk membatasi frekuensi permintaan
    if index < len(urls):
        time.sleep(3)

print("\n================================")
print("HASIL PENGUMPULAN")
print("================================")
print("URL diperiksa :", len(urls))
print("Berhasil      :", len(recipes))
print("Gagal         :", len(failed))
print("Database      :", OUTPUT_FILE)

if failed:
    with open(
        "data/failed_urls.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(failed, file, ensure_ascii=False, indent=4)

    print("Daftar gagal  : data/failed_urls.json")

print("================================")
