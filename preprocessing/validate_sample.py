
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "sample_recipe.json"

REQUIRED_FIELDS = [
    "title",
    "description",
    "ingredients",
    "steps"
]


def validate_recipe(recipe):
    errors = []

    for field in REQUIRED_FIELDS:
        value = recipe.get(field)

        if not value:
            errors.append(f"{field} belum tersedia")

    if not isinstance(recipe.get("ingredients"), list):
        errors.append("ingredients harus berupa list")

    if not isinstance(recipe.get("steps"), list):
        errors.append("steps harus berupa list")

    if isinstance(recipe.get("ingredients"), list):
        if not all(isinstance(x, str) and x.strip()
                   for x in recipe["ingredients"]):
            errors.append("Ada bahan yang kosong atau tidak valid")

    if isinstance(recipe.get("steps"), list):
        if not all(isinstance(x, str) and x.strip()
                   for x in recipe["steps"]):
            errors.append("Ada langkah yang kosong atau tidak valid")

    if not recipe.get("url"):
        errors.append("URL resep belum tersedia")

    if not recipe.get("narrative_url"):
        errors.append("URL narasi belum tersedia")

    return errors


def main():
    with open(FILE_PATH, "r", encoding="utf-8") as file:
        recipe = json.load(file)

    errors = validate_recipe(recipe)

    print("=" * 40)
    print("RESEPFINDER - SAMPLE VALIDATION")
    print("=" * 40)
    print("Judul:", recipe.get("title"))
    print("Jumlah bahan:", len(recipe.get("ingredients", [])))
    print("Jumlah langkah:", len(recipe.get("steps", [])))

    if errors:
        print("\nSTATUS: BELUM LENGKAP")
        for error in errors:
            print("-", error)
    else:
        print("\nSTATUS: LENGKAP")
        print("Keempat komponen resep tersedia.")
        print("URL sumber resep dan narasi tersedia.")

    print("=" * 40)


if __name__ == "__main__":
    main()
