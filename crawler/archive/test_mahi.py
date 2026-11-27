
import requests
import json
from bs4 import BeautifulSoup

url = "https://www.masakapahariini.com/r/cara-membuat-tumis-genjer-taoco-sederhana%2C-enak-dan-tidak-pahit.html/258644"

headers = {
    "User-Agent": "ResepFinder/1.0 (Academic Research)"
}

print("================================")
print("RESEPFINDER - MAHI PAGE TEST")
print("================================")

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    print("Status HTTP :", response.status_code)
    print("URL akhir   :", response.url)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print("Judul HTML  :", soup.title.get_text(strip=True) if soup.title else "Tidak ditemukan")
    print("Panjang HTML:", len(response.text), "karakter")

    scripts = soup.find_all(
        "script",
        type="application/ld+json"
    )

    print("\nJumlah JSON-LD:", len(scripts))

    for i, script in enumerate(scripts, start=1):
        try:
            data = json.loads(script.string or script.get_text())

            if isinstance(data, dict):
                print(f"\nJSON-LD {i}")
                print("Tipe:", data.get("@type"))
                print("Field:", list(data.keys()))

                if data.get("@type") == "Recipe":
                    print("DATA RECIPE DITEMUKAN")

        except (json.JSONDecodeError, TypeError):
            print("JSON-LD tidak dapat dibaca.")

except requests.exceptions.RequestException as e:
    print("Gagal mengambil halaman:", e)

print("================================")
