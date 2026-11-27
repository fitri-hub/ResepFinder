
import requests
import xml.etree.ElementTree as ET

SITEMAP_URLS = [
    "https://kulinerbdg.com/sitemap-id.xml",
    "https://kulinerbdg.com/sitemap-en.xml"
]

headers = {
    "User-Agent": "ResepFinder/1.0 (Academic Research)"
}

for sitemap_url in SITEMAP_URLS:
    print("\n================================")
    print("SITEMAP:", sitemap_url)
    print("================================")

    try:
        response = requests.get(
            sitemap_url,
            headers=headers,
            timeout=30
        )

        print("Status HTTP:", response.status_code)
        response.raise_for_status()

        root = ET.fromstring(response.content)

        urls = [
            element.text.strip()
            for element in root.iter()
            if element.tag.endswith("loc") and element.text
        ]

        recipe_urls = [
            url for url in urls
            if "/resep/" in url.lower()
        ]

        print("Total URL:", len(urls))
        print("URL resep:", len(recipe_urls))

        print("\nContoh URL:")
        for url in recipe_urls[:10]:
             print("-", url)

        # Simpan 300 URL dari sitemap Indonesia
        if "sitemap-id.xml" in sitemap_url:
            selected_urls = recipe_urls[:300]

            with open(
                "crawler/recipe_urls.txt",
                "w",
                encoding="utf-8"
            ) as file:
                file.write("\n".join(selected_urls))

            print("\n300 URL resep berhasil disimpan.")

    except Exception as e:
        print("Terjadi kesalahan:", e)

print("\nPemeriksaan selesai.")
