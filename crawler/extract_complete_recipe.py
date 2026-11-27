
import requests
import json
from bs4 import BeautifulSoup

def extract_recipe(url):
    headers = {
        "User-Agent": "ResepFinder/1.0 (Academic Research)"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    scripts = soup.find_all(
        "script",
        type="application/ld+json"
    )

    recipe_data = None

    for script in scripts:
        try:
            data = json.loads(
                script.string or script.get_text()
            )

            candidates = []

            if isinstance(data, list):
                candidates.extend(data)
            elif isinstance(data, dict):
                candidates.append(data)

                if isinstance(data.get("@graph"), list):
                    candidates.extend(data["@graph"])

            for item in candidates:
                if isinstance(item, dict) and item.get("@type") == "Recipe":
                    recipe_data = item
                    break

            if recipe_data:
                break

        except (json.JSONDecodeError, TypeError):
            continue

    if not recipe_data:
        print("Data Recipe tidak ditemukan.")
        return None

    instructions = recipe_data.get("recipeInstructions", [])

    steps = []

    for item in instructions:
        if isinstance(item, dict):
            text = item.get("text", "")
            if text:
                steps.append(text)
        elif isinstance(item, str):
            steps.append(item)

    ingredients = recipe_data.get("recipeIngredient", [])

    recipe = {
        "id": "KBDG-001",
        "title": recipe_data.get("name", ""),
        "description": recipe_data.get("description", ""),
        "ingredients": ingredients,
        "steps": steps,
        "image": recipe_data.get("image", ""),
        "url": url,
        "narrative_url": url,
        "author": (
            recipe_data.get("author", {}).get("name", "")
            if isinstance(recipe_data.get("author"), dict)
            else recipe_data.get("author", "")
        ),
        "date_published": recipe_data.get("datePublished", ""),
        "source": "KulinerBDG"
    }

    if not all([
        recipe["title"],
        recipe["description"],
        recipe["ingredients"],
        recipe["steps"]
    ]):
        print("Resep belum memenuhi empat komponen wajib.")
        return None

    return recipe


if __name__ == "__main__":
    url = "https://www.kulinerbdg.com/en/resep/pindang-ikan-patin-kuah-asam-pedas-palembang"

    result = extract_recipe(url)

    if result:
        print("\n================================")
        print("HASIL EKSTRAKSI RESEP")
        print("================================")
        print("Judul       :", result["title"])
        print("Narasi      :", result["description"][:150], "...")
        print("Jumlah bahan:", len(result["ingredients"]))
        print("Jumlah langkah:", len(result["steps"]))

        with open(
            "data/sample_recipe.json",
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                result,
                file,
                ensure_ascii=False,
                indent=4
            )

        print("\nResep berhasil disimpan!")
        print("Lokasi: data/sample_recipe.json")
