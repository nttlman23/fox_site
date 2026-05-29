import json
import os
import time
import urllib.request

BASE = os.path.join(os.path.dirname(__file__), "..", "assets", "photos")
os.makedirs(BASE, exist_ok=True)

PHOTOS = {
    "red-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/8/8e/Alaska_Red_Fox_%28Vulpes_vulpes%29.jpg",
        "credit": "Murray Foubister / Wikimedia Commons, CC BY-SA 2.0",
    },
    "arctic-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/e/e2/Alopex_lagopus_IMG_9019.JPG",
        "credit": "Masae / Wikimedia Commons, CC BY-SA 3.0",
    },
    "fennec-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/f/f4/Fennec_Fox_Peek.jpg",
        "credit": "Derek Keats / Wikimedia Commons, CC BY 2.0",
    },
    "corsac-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/0/07/Vulpes_corsac.jpg",
        "credit": "Olga Javnerko / Wikimedia Commons, CC BY-SA 3.0",
    },
    "gray-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/2/27/Urocyon_cinereoargenteus.jpg",
        "credit": "U.S. Fish and Wildlife Service / Wikimedia Commons, Public Domain",
    },
    "kit-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/b/b5/San_Joaquin_kit_fox_male.jpg",
        "credit": "U.S. Fish and Wildlife Service / Wikimedia Commons, Public Domain",
    },
    "swift-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/6/67/Swift_Fox.jpg",
        "credit": "Ryan Hagerty / U.S. Fish and Wildlife Service, Public Domain",
    },
    "bengal-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/b/ba/Bengal_Fox_-_Shreeram_M_V_-_Rajasthan%2C_India.jpg",
        "credit": "Shreeram M V / Wikimedia Commons, CC BY-SA 4.0",
    },
    "cape-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/a/a4/Vulpes_chama_1.jpg",
        "credit": "Dominic Hart / Wikimedia Commons, CC BY 2.0",
    },
    "pale-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/9/9b/Pale_fox_%28Vulpes_pallida%29.jpg",
        "credit": "Wikimedia Commons, CC BY-SA 4.0",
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
    "crab-eating-fox": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/8/84/Cerdocyon_thous_%28Pampas_fox%29.jpg",
        "credit": "Marina Silva / Wikimedia Commons, CC BY-SA 2.0",
    },
    "red-fox-melanistic": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/5/5a/Silver_fox_%28animal%29.jpg",
        "credit": "Wikimedia Commons, CC BY-SA 3.0",
    },
}

HEADERS = {"User-Agent": "FoxSite/1.0 (educational catalog; local download)"}
RESULT = {}


def ext_from_url(url):
    path = url.split("?")[0].lower()
    if path.endswith(".png"):
        return ".png"
    if path.endswith(".jpeg"):
        return ".jpeg"
    return ".jpg"


for key, info in PHOTOS.items():
    ext = ext_from_url(info["url"])
    dest = os.path.join(BASE, f"{key}{ext}")
    try:
        req = urllib.request.Request(info["url"], headers=HEADERS)
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
        with open(dest, "wb") as f:
            f.write(data)
        RESULT[key] = {"file": f"assets/photos/{key}{ext}", "credit": info["credit"]}
        print(f"OK {key} -> {len(data)} bytes")
    except Exception as exc:
        print(f"ERR {key}: {exc}")
    time.sleep(1.5)

with open(os.path.join(BASE, "meta.json"), "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=2)

print("done", len(RESULT), "files")
