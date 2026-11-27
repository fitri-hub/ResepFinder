
import urllib.robotparser

print("================================")
print("RESEPFINDER - ROBOTS CHECK")
print("================================")

base_url = "https://www.kulinerbdg.com"
robots_url = f"{base_url}/robots.txt"

rp = urllib.robotparser.RobotFileParser()
rp.set_url(robots_url)

try:
    rp.read()

    urls = [
        base_url,
        f"{base_url}/en/resep/pindang-ikan-patin-kuah-asam-pedas-palembang"
    ]

    for url in urls:
        allowed = rp.can_fetch("*", url)

        print(f"URL       : {url}")
        print(f"Diizinkan : {allowed}")
        print("--------------------------------")

except Exception as e:
    print("Gagal memeriksa robots.txt:", e)
