
from datasets import load_dataset

DATASET_ID = "Sultannn/id_recipe"

print("================================")
print("RESEPFINDER - DATASET INSPECTION")
print("================================")

try:
    dataset = load_dataset(DATASET_ID)

    print("\nStruktur dataset:")
    print(dataset)

    for split_name in dataset:
        data = dataset[split_name]

        print(f"\nSplit: {split_name}")
        print("Jumlah data:", len(data))
        print("Nama kolom:", data.column_names)

        print("\nContoh satu resep:")
        sample = data[0]

        for column, value in sample.items():
            print(f"\n{column}:")
            print(str(value)[:500])

    print("\nPemeriksaan dataset selesai!")

except Exception as error:
    print("\nTerjadi kesalahan:")
    print(error)
