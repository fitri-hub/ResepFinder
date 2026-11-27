
from datasets import load_dataset

dataset = load_dataset(
    "Sultannn/id_recipe",
    split="train"
)

for i in range(2):
    recipe = dataset[i]["full_recipe"]

    print("\n" + "=" * 50)
    print(f"RESEP {i + 1}")
    print("=" * 50)

    if not isinstance(recipe, str):
        print("Data kosong")
        continue

    parts = recipe.split("--")

    for j, part in enumerate(parts):
        print(f"\nBAGIAN {j + 1}:")
        print(part.strip())

print("\nPemeriksaan selesai!")
