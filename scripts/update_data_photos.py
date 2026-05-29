import re

DATA = r"d:\projects\test_crr\fox_site\js\data.js"

PHOTOS = {
    "red-fox": ("assets/photos/red-fox.jpg", "Murray Foubister / Wikimedia Commons, CC BY-SA 2.0"),
    "arctic-fox": ("assets/photos/arctic-fox.jpg", "Masae / Wikimedia Commons, CC BY-SA 3.0"),
    "fennec-fox": ("assets/photos/fennec-fox.jpg", "Derek Keats / Wikimedia Commons, CC BY 2.0"),
    "corsac-fox": ("assets/photos/corsac-fox.jpg", "Olga Javnerko / Wikimedia Commons, CC BY-SA 3.0"),
    "gray-fox": ("assets/photos/gray-fox.jpg", "U.S. Fish and Wildlife Service / Wikimedia Commons, CC BY 2.0"),
    "kit-fox": ("assets/photos/kit-fox.jpg", "U.S. Fish and Wildlife Service / Wikimedia Commons, Public Domain"),
    "swift-fox": ("assets/photos/swift-fox.jpg", "Ryan Hagerty / U.S. Fish and Wildlife Service, Public Domain"),
    "bengal-fox": ("assets/photos/bengal-fox.jpg", "Shreeram M V / Wikimedia Commons, CC BY-SA 4.0"),
    "cape-fox": ("assets/photos/cape-fox.jpg", "Dominic Hart / Wikimedia Commons, CC BY 2.0"),
    "pale-fox": ("assets/photos/pale-fox.jpg", "Wikimedia Commons, CC BY-SA 4.0"),
    "blanford-fox": ("assets/photos/blanford-fox.jpg", "Guy Haimovitch / Wikimedia Commons, CC BY-SA 3.0"),
    "tibetan-sand-fox": ("assets/photos/tibetan-sand-fox.jpg", "Wikimedia Commons, CC BY-SA 2.0"),
    "island-fox": ("assets/photos/island-fox.jpg", "U.S. National Park Service / Wikimedia Commons, Public Domain"),
    "crab-eating-fox": ("assets/photos/crab-eating-fox.jpg", "Marina Silva / Wikimedia Commons, CC BY-SA 2.0"),
    "red-fox-melanistic": ("assets/photos/red-fox-melanistic.jpg", "Wikimedia Commons, CC BY-SA 3.0"),
}

text = open(DATA, encoding="utf-8").read()

for fox_id, (path, credit) in PHOTOS.items():
    pattern = rf'(id: "{fox_id}",\n    name: [^\n]+\n    latin: [^\n]+\n)    image: "[^"]+",\n    imageCredit: "[^"]+",'
    replacement = rf'\1    image: "{path}",\n    imageCredit: "{credit}",'
    text, count = re.subn(pattern, replacement, text)
    if count != 1:
        print("warn", fox_id, count)

open(DATA, "w", encoding="utf-8").write(text)
print("updated data.js")
