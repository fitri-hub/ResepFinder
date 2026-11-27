
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SAMPLE_FILE = BASE_DIR / "data" / "sample_recipe.json"
OUTPUT_FILE = BASE_DIR / "data" / "complete_recipes.json"

REQUIRED_FIELDS = ["title", "description", "ingredients", "steps"]


def main():
    with open(SAMPLE_FILE, "r", encoding="utf-8") as file:
        recipe = json.load(file)

    # Periksa kelengkapan resep
    for field in REQUIRED_FIELDS:
        if not recipe.get(field):
            print(f"Gagal: {field} belum tersedia.")
            return

    # Baca dataset lengkap
    with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
        recipes = json.load(file)

    # Cegah judul duplikat
    existing_titles = {
        item["title"].strip().lower()
        for item in recipes
    }

    if recipe["title"].strip().lower() in existing_titles:
        print("Resep sudah ada dalam dataset.")
        return

    # Tambahkan resep
    recipe["id"] = len(recipes) + 1
    recipes.append(recipe)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(recipes, file, ensure_ascii=False, indent=4)

    print("=" * 40)
    print("RESEPFINDER - DATASET COLLECTION")
    print("=" * 40)
    print("Resep berhasil ditambahkan!")
    print("Judul:", recipe["title"])
    print("Total dokumen:", len(recipes))
    print("Database:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
