
import json
import time
from pathlib import Path

from extract_complete_recipe import extract_recipe

BASE_DIR = Path(__file__).resolve().parent.parent

URL_FILE = BASE_DIR / "crawler" / "recipe_urls.txt"
OUTPUT_FILE = BASE_DIR / "data" / "complete_recipes.json"

def load_urls():
    with open(URL_FILE, "r", encoding="utf-8") as file:
        return list(dict.fromkeys(
            line.strip()
            for line in file
            if line.strip() and not line.strip().startswith("#")
        ))

def load_existing():
    if not OUTPUT_FILE.exists():
        return []

    with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_recipes(recipes):
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(recipes, file, ensure_ascii=False, indent=4)

def is_complete(recipe):
    return bool(
        recipe.get("title")
        and recipe.get("description")
        and recipe.get("ingredients")
        and recipe.get("steps")
        and recipe.get("url")
    )

def main():
    print("================================")
    print("RESEPFINDER - RECIPE COLLECTOR")
    print("================================")

    urls = load_urls()
    recipes = load_existing()

    existing_urls = {
        recipe.get("url")
        for recipe in recipes
    }

    success = 0
    skipped = 0

    for url in urls:
        if url in existing_urls:
            print("\nDilewati (duplikat):", url)
            skipped += 1
            continue

        print("\nMengambil:", url)

        try:
            recipe = extract_recipe(url)

            if recipe and is_complete(recipe):
                recipe["id"] = f"KBDG-{len(recipes) + 1:03d}"
                recipes.append(recipe)
                existing_urls.add(url)

                save_recipes(recipes)

                success += 1
                print("Status: BERHASIL")

            else:
                print("Status: TIDAK LENGKAP")

        except Exception as error:
            print("Status: GAGAL")
            print("Keterangan:", error)

        time.sleep(3)

    print("\n================================")
    print("HASIL PENGUMPULAN")
    print("================================")
    print("URL diperiksa :", len(urls))
    print("Berhasil      :", success)
    print("Dilewati      :", skipped)
    print("Total dokumen :", len(recipes))
    print("Database      :", OUTPUT_FILE)

if __name__ == "__main__":
    main()
