
import requests

BASE_URL = "https://www.kulinerbdg.com"
ROBOTS_URL = f"{BASE_URL}/robots.txt"

headers = {
    "User-Agent": "ResepFinder/1.0 (Academic Research)"
}

print("================================")
print("RESEPFINDER - SITEMAP DISCOVERY")
print("================================")

try:
    response = requests.get(
        ROBOTS_URL,
        headers=headers,
        timeout=20
    )

    print("Status robots.txt:", response.status_code)

    response.raise_for_status()

    sitemap_urls = []

    for line in response.text.splitlines():
        if line.lower().startswith("sitemap:"):
            sitemap_urls.append(
                line.split(":", 1)[1].strip()
            )

    if sitemap_urls:
        print("\nSitemap ditemukan:")

        for url in sitemap_urls:
            print("-", url)
    else:
        print("\nTidak ada alamat sitemap di robots.txt.")

except requests.exceptions.RequestException as e:
    print("Gagal memeriksa sitemap:", e)

print("================================")
