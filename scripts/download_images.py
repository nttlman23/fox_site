import json
import os
import time
import urllib.parse
import urllib.request

BASE = os.path.join(os.path.dirname(__file__), "..", "assets", "photos")
os.makedirs(BASE, exist_ok=True)

SPECIES = {
    "red-fox": "Vulpes vulpes fox",
    "arctic-fox": "Vulpes lagopus",
    "fennec-fox": "Fennec fox Vulpes zerda",
    "corsac-fox": "Vulpes corsac",
    "gray-fox": "Urocyon cinereoargenteus live",
    "kit-fox": "Vulpes macrotis kit fox",
    "swift-fox": "Vulpes velox",
    "bengal-fox": "Vulpes bengalensis",
    "cape-fox": "Vulpes chama",
    "pale-fox": "Vulpes pallida",
    "blanford-fox": "Blanford fox Vulpes cana",
    "tibetan-sand-fox": "Tibetan sand fox Vulpes ferrilata",
    "island-fox": "Urocyon littoralis",
    "crab-eating-fox": "Cerdocyon thous",
    "red-fox-melanistic": "Silver fox melanistic Vulpes vulpes",
}

HEADERS = {"User-Agent": "FoxSite/1.0 (educational catalog; local download)"}
RESULT = {}


def fetch_thumb(search):
    q = urllib.parse.quote(search)
    url = (
        "https://commons.wikimedia.org/w/api.php?"
        f"action=query&generator=search&gsrsearch={q}&gsrnamespace=6&gsrlimit=8"
        "&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=960&format=json"
    )
    req = urllib.request.Request(url, headers=HEADERS)
    data = json.loads(urllib.request.urlopen(req, timeout=30).read())
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        title = page.get("title", "").lower()
        if any(x in title for x in ("distribution", "range", "map", "skull", "track")):
            continue
        ii = page.get("imageinfo", [{}])[0]
        thumb = ii.get("thumburl") or ii.get("url")
        if not thumb:
            continue
        meta = ii.get("extmetadata", {})
        artist = meta.get("Artist", {}).get("value", "Wikimedia Commons")
        license_ = meta.get("LicenseShortName", {}).get("value", "CC")
        return thumb, artist, license_
    return None, None, None


def download_file(url, dest):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    with open(dest, "wb") as f:
        f.write(data)
    return len(data)


for key, search in SPECIES.items():
    time.sleep(1.2)
    try:
        thumb, artist, license_ = fetch_thumb(search)
        if not thumb:
            print(f"MISS {key}")
            continue
        ext = ".jpg"
        if thumb.lower().endswith(".png"):
            ext = ".png"
        dest = os.path.join(BASE, f"{key}{ext}")
        size = download_file(thumb, dest)
        RESULT[key] = {
            "file": f"assets/photos/{key}{ext}",
            "credit": f"{artist} / Wikimedia Commons, {license_}",
        }
        print(f"OK {key} ({size} bytes)")
        time.sleep(0.8)
    except Exception as exc:
        print(f"ERR {key}: {exc}")

meta_path = os.path.join(BASE, "meta.json")
with open(meta_path, "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=2)

print("Saved", meta_path)
