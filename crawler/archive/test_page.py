
import requests
from bs4 import BeautifulSoup

url = "https://www.kulinerbdg.com/en/resep/pindang-ikan-patin-kuah-asam-pedas-palembang"

headers = {
    "User-Agent": "ResepFinder/1.0 (Academic Research)"
}

print("================================")
print("RESEPFINDER - PAGE TEST")
print("================================")

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    print("Status HTTP :", response.status_code)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print("Judul HTML  :", soup.title.get_text(strip=True) if soup.title else "Tidak ditemukan")
    print("Panjang HTML:", len(response.text), "karakter")

    print("\nContoh teks halaman:")
    print(soup.get_text(" ", strip=True)[:1000])

except requests.exceptions.RequestException as e:
    print("Gagal mengambil halaman:", e)

print("================================")
