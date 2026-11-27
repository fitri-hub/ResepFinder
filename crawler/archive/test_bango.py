
import requests
from bs4 import BeautifulSoup

url = "https://www.bango.co.id/r/resep-tumis-tempe-kecap-manis.html/242808"

headers = {
    "User-Agent": "ResepFinder/1.0 (Academic Research)"
}

print("================================")
print("RESEPFINDER - BANGO PAGE TEST")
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

    print(
        "Judul HTML  :",
        soup.title.get_text(strip=True)
        if soup.title else "Tidak ditemukan"
    )

    print("Panjang HTML:", len(response.text), "karakter")

except requests.exceptions.RequestException as e:
    print("Gagal mengambil halaman:", e)

print("================================")
