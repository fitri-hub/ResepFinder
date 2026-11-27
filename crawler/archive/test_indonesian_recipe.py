
import requests
import json
from bs4 import BeautifulSoup

URL = "https://kulinerbdg.com/resep/nasi-goreng-kampung"

headers = {
    "User-Agent": "ResepFinder/1.0 (Academic Research)"
}

def find_recipe(data):
    if isinstance(data, dict):
        recipe_type = data.get("@type", [])

        if isinstance(recipe_type, str):
            recipe_type = [recipe_type]

        if "Recipe" in recipe_type:
            return data

        for value in data.values():
            result = find_recipe(value)
            if result:
                return result

    elif isinstance(data, list):
        for item in data:
            result = find_recipe(item)
            if result:
                return result

    return None


print("================================")
print("RESEPFINDER - INDONESIAN RECIPE TEST")
print("================================")

try:
    response = requests.get(
        URL,
        headers=headers,
        timeout=30
    )

    print("Status HTTP:", response.status_code)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    recipe = None

    for script in soup.find_all(
        "script",
        type="application/ld+json"
    ):
        try:
            data = json.loads(script.string or script.get_text())
            recipe = find_recipe(data)

            if recipe:
                break

        except (json.JSONDecodeError, TypeError):
            continue

    if not recipe:
        print("Data Recipe JSON-LD tidak ditemukan.")
    else:
        print("\nJUDUL:")
        print(recipe.get("name", "-"))

        print("\nNARASI:")
        print(recipe.get("description", "-"))

        print("\nBAHAN:")
        for ingredient in recipe.get("recipeIngredient", []):
            print("-", ingredient)

        print("\nLANGKAH:")
        instructions = recipe.get("recipeInstructions", [])

        for i, step in enumerate(instructions, 1):
            if isinstance(step, dict):
                print(f"{i}. {step.get('text', '-')}")
            else:
                print(f"{i}. {step}")

except requests.exceptions.RequestException as e:
    print("Gagal mengambil halaman:", e)

print("\n================================")
