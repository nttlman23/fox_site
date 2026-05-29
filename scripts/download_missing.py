import json
import os
import time
import urllib.request

BASE = os.path.join(os.path.dirname(__file__), "..", "assets", "photos")
META = os.path.join(BASE, "meta.json")

MISSING = {
    "fennec-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/f/f4/Fennec_Fox_Peek.jpg",
        "credit": "Derek Keats / Wikimedia Commons, CC BY 2.0",
    },
    "corsac-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/0/07/Vulpes_corsac.jpg",
        "credit": "Olga Javnerko / Wikimedia Commons, CC BY-SA 3.0",
    },
    "gray-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/d/d8/Gray_Fox_%28Urocyon_cinereoargenteus%29.jpg",
        "credit": "U.S. Fish and Wildlife Service / Wikimedia Commons, Public Domain",
    },
    "swift-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/6/67/Swift_Fox.jpg",
        "credit": "Ryan Hagerty / U.S. Fish and Wildlife Service, Public Domain",
    },
    "cape-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/a/a4/Vulpes_chama_1.jpg",
        "credit": "Dominic Hart / Wikimedia Commons, CC BY 2.0",
    },
    "blanford-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/6/6e/Blanford%27s_fox.jpg",
        "credit": "Guy Haimovitch / Wikimedia Commons, CC BY-SA 3.0",
    },
    "tibetan-sand-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/5/57/Tibetan_sand_fox.jpg",
        "credit": "Wikimedia Commons, CC BY-SA 2.0",
    },
    "island-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/1/19/Island_fox_in_fog.jpg",
        "credit": "U.S. National Park Service / Wikimedia Commons, Public Domain",
    },
}

HEADERS = {"User-Agent": "FoxSite/1.0 (educational catalog; local download)"}

meta = {}
if os.path.exists(META):
    with open(META, encoding="utf-8") as f:
        meta = json.load(f)

for key, info in MISSING.items():
    dest = os.path.join(BASE, f"{key}.jpg")
    if os.path.exists(dest) and os.path.getsize(dest) > 10000:
        print(f"SKIP {key}")
        continue
    try:
        print(f"GET {key}...")
        req = urllib.request.Request(info["url"], headers=HEADERS)
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = resp.read()
        with open(dest, "wb") as f:
            f.write(data)
        meta[key] = {"file": f"assets/photos/{key}.jpg", "credit": info["credit"]}
        print(f"OK {key} ({len(data)} bytes)")
    except Exception as exc:
        print(f"ERR {key}: {exc}")
    time.sleep(12)

with open(META, "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

print("total", len(meta))
