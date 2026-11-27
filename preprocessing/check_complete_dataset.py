
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "complete_recipes.json"

TARGET = 300


def main():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        recipes = json.load(file)

    valid = []
    incomplete = []

    for recipe in recipes:
        required = [
            recipe.get("title"),
            recipe.get("description"),
            recipe.get("ingredients"),
            recipe.get("steps"),
            recipe.get("url"),
            recipe.get("narrative_url")
        ]

        if all(required):
            valid.append(recipe)
        else:
            incomplete.append(recipe)

    print("=" * 40)
    print("RESEPFINDER - DATASET MONITORING")
    print("=" * 40)
    print("Target dokumen :", TARGET)
    print("Total dokumen  :", len(recipes))
    print("Dokumen lengkap:", len(valid))
    print("Tidak lengkap  :", len(incomplete))
    print("Kekurangan     :", max(0, TARGET - len(valid)))

    print("\nProgres pengumpulan:")
    print(f"{len(valid)}/{TARGET} dokumen")

    print("=" * 40)


if __name__ == "__main__":
    main()
