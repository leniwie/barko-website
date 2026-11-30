#!/usr/bin/env python3
"""Einmalig: lädt die bisherigen Produktfotos von barko.at in content/produkte/<Produkt>/1.png, 2.png …
Reihenfolge: 1 = Shop-Bild, 2 = Bild beim Drüberfahren, danach die restlichen Galerie-Bilder."""
import json, pathlib, re, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://barko.at/wp-content/uploads/"
legacy = json.loads((ROOT / "content/legacy.json").read_text(encoding="utf-8"))


def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()
    except Exception as ex:
        print("   fehlt:", path, ex)
        return None


for name, leg in legacy.items():
    folder = ROOT / "content/produkte" / name
    if not folder.exists() or any(re.match(r"^\d+\.", f.name) for f in folder.iterdir()):
        continue
    order = []
    for p in [leg["front"], leg["back"]]:
        orig = re.sub(r"-\d+x\d+(\.\w+)$", r"\1", p)
        order.append((orig, p))
    for g in leg["gallery"]:
        if g not in [o for o, _ in order]:
            order.append((g, None))
    n = 0
    for orig, fallback in order:
        data = get(orig) or (get(fallback) if fallback else None)
        if not data:
            continue
        n += 1
        ext = pathlib.Path(orig).suffix.lower()
        (folder / f"{n}{ext}").write_bytes(data)
    print(f"{name}: {n} Fotos")

# Zusätzliche Einzelbilder (content/extra.json: {"Zielpfad im Repo": "Pfad unter wp-content/uploads"})
extra = ROOT / "content/extra.json"
if extra.exists():
    for target, path in json.loads(extra.read_text(encoding="utf-8")).items():
        t = ROOT / target
        if t.exists():
            continue
        data = get(path)
        if data:
            t.parent.mkdir(parents=True, exist_ok=True)
            t.write_bytes(data)
            print("extra:", target)
