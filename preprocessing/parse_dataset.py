
import json
import re
from pathlib import Path
from datasets import load_dataset

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "data" / "recipes.json"

JUMLAH_RESEP = 300

dataset = load_dataset(
    "Sultannn/id_recipe",
    split="train"
)

# Kata kerja yang sering muncul di awal instruksi memasak
ACTION_WORDS = [
    "cuci", "haluskan", "campur", "masukkan", "masukan",
    "tambahkan", "tuang", "aduk", "tumis", "goreng",
    "rebus", "kukus", "masak", "potong", "iris",
    "ulek", "blender", "saring", "angkat", "diamkan",
    "dinginkan", "panaskan", "siapkan", "bentuk",
    "uleni", "pipihkan", "bungkus", "sajikan",
    "taburkan", "olesi", "didihkan", "tiriskan",
    "panggang", "bakar", "kocok", "parut"
]

def is_instruction(text):
    text = text.strip().lower()

    if not text:
        return False

    first_word = re.split(r"\s+", text)[0]
    first_word = re.sub(r"[^a-z]", "", first_word)

    return first_word in ACTION_WORDS


def parse_recipe(text):
    if not isinstance(text, str) or not text.strip():
        return None

    parts = [
        part.strip()
        for part in text.split("--")
        if part.strip()
    ]

    if not parts:
        return None

    first_part = parts[0].split("\n")
    title = first_part[0].strip()

    ingredients = []
    steps = []
    found_instruction = False

    # Bahan pertama mungkin berada di bagian yang sama dengan judul
    first_ingredient = " ".join(
        line.strip() for line in first_part[1:] if line.strip()
    )

    if first_ingredient:
        ingredients.append(first_ingredient)

    for part in parts[1:]:
        if is_instruction(part):
            found_instruction = True

        if found_instruction:
            steps.append(part)
        else:
            ingredients.append(part)

    # Menghapus ucapan penutup yang bukan langkah memasak
    closing_phrases = [
        "selamat menikmati",
        "selamat mencoba",
        "selamat makan"
    ]

    steps = [
        step for step in steps
        if not any(
            phrase in step.lower()
            for phrase in closing_phrases
        )
    ]

    if not title or not ingredients or not steps:
        return None

    return {
        "title": title,
        "description": "",
        "ingredients": ingredients,
        "steps": steps
    }


recipes = []
seen_titles = set()

for item in dataset:
    parsed = parse_recipe(item["full_recipe"])

    if not parsed:
        continue

    title_key = parsed["title"].lower()

    if title_key in seen_titles:
        continue

    seen_titles.add(title_key)

    recipes.append({
        "id": len(recipes) + 1,
        **parsed,
        "image": "",
        "url": "",
        "author": "",
        "date_published": "",
        "source": "Sultannn/id_recipe"
    })

    if len(recipes) >= JUMLAH_RESEP:
        break

OUTPUT_FILE.write_text(
    json.dumps(recipes, ensure_ascii=False, indent=4),
    encoding="utf-8"
)

print("================================")
print("RESEPFINDER - DATASET PROCESSING")
print("================================")
print("Target resep :", JUMLAH_RESEP)
print("Berhasil     :", len(recipes))
print("Database     :", OUTPUT_FILE)
print("================================")
