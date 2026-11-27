
import json
from pathlib import Path
from bs4 import BeautifulSoup

# Lokasi file
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "crawler" / "sample_element.html"
OUTPUT_FILE = BASE_DIR / "data" / "recipes.json"


def find_recipe(data):
    """Mencari objek Recipe dalam JSON-LD."""

    if isinstance(data, list):
        for item in data:
            result = find_recipe(item)
            if result:
                return result

    elif isinstance(data, dict):
        if data.get("@type") == "Recipe":
            return data

        if "@graph" in data:
            return find_recipe(data["@graph"])

    return None


def extract_steps(instructions):
    """Mengambil teks langkah memasak."""

    steps = []

    for item in instructions or []:
        if isinstance(item, dict):
            if "text" in item:
                steps.append(item["text"])

            elif "itemListElement" in item:
                steps.extend(extract_steps(item["itemListElement"]))

        elif isinstance(item, str):
            steps.append(item)

    return steps


def main():
    content = INPUT_FILE.read_text(encoding="utf-8")

    # Membaca JSON langsung atau JSON-LD dari HTML
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        soup = BeautifulSoup(content, "html.parser")
        scripts = soup.find_all(
            "script",
            type="application/ld+json"
        )

        data = None

        for script in scripts:
            try:
                candidate = json.loads(script.string or script.get_text())
                data = candidate
                break
            except json.JSONDecodeError:
                continue

    if data is None:
        print("JSON-LD tidak ditemukan atau tidak valid.")
        return

    recipe = find_recipe(data)

    if not recipe:
        print("Data dengan tipe Recipe tidak ditemukan.")
        return

    # Mengubah ke format ResepFinder
    result = {
        "id": 1,
        "title": recipe.get("name", ""),
        "description": recipe.get("description", ""),
        "image": recipe.get("image", ""),
        "url": recipe.get("url", ""),
        "ingredients": recipe.get("recipeIngredient", []),
        "steps": extract_steps(recipe.get("recipeInstructions", [])),
        "author": (
            recipe.get("author", {}).get("name", "")
            if isinstance(recipe.get("author"), dict)
            else ""
        ),
        "date_published": recipe.get("datePublished", "")
    }

    # Membaca data lama
    if OUTPUT_FILE.exists():
        try:
            recipes = json.loads(
                OUTPUT_FILE.read_text(encoding="utf-8")
            )
        except json.JSONDecodeError:
            recipes = []
    else:
        recipes = []

    if not isinstance(recipes, list):
        recipes = []

    # Mencegah URL yang sama tersimpan dua kali
    if any(item.get("url") == result["url"] for item in recipes):
        print("Resep ini sudah ada di database.")
        return

    result["id"] = len(recipes) + 1
    recipes.append(result)

    OUTPUT_FILE.write_text(
        json.dumps(recipes, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )

    print("================================")
    print("RESEPFINDER - EKSTRAKSI RESEP")
    print("================================")
    print("Judul       :", result["title"])
    print("Jumlah bahan:", len(result["ingredients"]))
    print("Jumlah langkah:", len(result["steps"]))
    print("Database    :", OUTPUT_FILE)
    print("Ekstraksi berhasil!")
    print("================================")


if __name__ == "__main__":
    main()
