import json
import os
import time
import urllib.request

BASE = os.path.join(os.path.dirname(__file__), "..", "assets", "photos")

TO_FETCH = {
    "fennec-fox": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f4/Fennec_Fox_Peek.jpg/960px-Fennec_Fox_Peek.jpg",
    "corsac-fox": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/07/Vulpes_corsac.jpg/960px-Vulpes_corsac.jpg",
    "gray-fox": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/Gray_fox%2C_Urocyon_cinereoargenteus_%2830807004146%29.jpg/960px-Gray_fox%2C_Urocyon_cinereoargenteus_%2830807004146%29.jpg",
    "swift-fox": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/67/Swift_Fox.jpg/960px-Swift_Fox.jpg",
    "cape-fox": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a4/Vulpes_chama_1.jpg/960px-Vulpes_chama_1.jpg",
    "blanford-fox": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6e/Blanford%27s_fox.jpg/960px-Blanford%27s_fox.jpg",
    "tibetan-sand-fox": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/57/Tibetan_sand_fox.jpg/960px-Tibetan_sand_fox.jpg",
    "island-fox": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/19/Island_fox_in_fog.jpg/960px-Island_fox_in_fog.jpg",
}

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; FoxSite/1.0; educational)"}

for key, url in TO_FETCH.items():
    dest = os.path.join(BASE, f"{key}.jpg")
    if os.path.exists(dest) and os.path.getsize(dest) > 10000:
        print("skip", key)
        continue
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
        with open(dest, "wb") as f:
            f.write(data)
        print("ok", key, len(data))
    except Exception as exc:
        print("err", key, exc)
    time.sleep(6)

print("files:", sorted(os.listdir(BASE)))
