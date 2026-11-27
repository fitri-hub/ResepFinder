
import requests
import json
from bs4 import BeautifulSoup

url = "https://www.kulinerbdg.com/en/resep/pindang-ikan-patin-kuah-asam-pedas-palembang"

headers = {
    "User-Agent": "ResepFinder/1.0 (Academic Research)"
}

response = requests.get(url, headers=headers, timeout=20)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

print("================================")
print("RESEPFINDER - STRUCTURED DATA")
print("================================")

scripts = soup.find_all(
    "script",
    type="application/ld+json"
)

print("Jumlah JSON-LD:", len(scripts))

for index, script in enumerate(scripts, start=1):
    try:
        data = json.loads(script.string or script.get_text())

        print(f"\n--- JSON-LD {index} ---")
        print("Tipe data:", data.get("@type") if isinstance(data, dict) else "List")

        if isinstance(data, dict) and "@graph" in data:
            for item in data["@graph"]:
                print("\nTipe:", item.get("@type"))
                print("Field:", list(item.keys()))

                if item.get("@type") == "Recipe":
                    print("\nDATA RESEP:")
                    print(json.dumps(item, indent=2, ensure_ascii=False)[:6000])

        elif isinstance(data, dict):
            print("Field:", list(data.keys()))

            if data.get("@type") == "Recipe":
                print(json.dumps(data, indent=2, ensure_ascii=False)[:6000])

    except Exception as e:
        print("Gagal membaca JSON-LD:", e)

print("\n================================")
