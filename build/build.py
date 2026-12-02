#!/usr/bin/env python3
"""Static 1:1 rebuild of barko.at (English at /, German at /de/).

python3 build.py                 -> images load from https://barko.at/wp-content/uploads/ (preview)
python3 build.py --img /wp-content/uploads/   -> for the live server, once the uploads folder stays on the hosting
"""
import html, pathlib, sys, urllib.parse

OUT = pathlib.Path(__file__).resolve().parent.parent / "site"
IMG = "__WP__/"   # Bilder der alten Seite liegen jetzt selbst unter site/assets/wp/
if "--img" in sys.argv:
    IMG = sys.argv[sys.argv.index("--img") + 1]
MAIL = "office@barko.at"
SITE = "https://barko.at/"   # Adresse der Live-Seite (für Google, Teilen-Vorschau, Sitemap)
STATS = "barko"            # GoatCounter-Code (barko.goatcounter.com), zählt nur auf barko.at
e = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------- data
# shop order, front/back thumbnails, gallery, description block (copied from barko.at)
P = [
 ("dog-travel-bed-swamp", "Dog Travel Bed Swamp", 1, "2024/05/taschekhakimotiv-300x300.webp", "2024/05/taschekhakilogo-300x300.webp", ["2024/05/taschekhakimotiv.webp", "2024/05/taschekhakilogo.webp", "2024/05/taschekhakioffen.webp"]),
 ("dog-poop-bag-dispenser-bear", "Dog Poop Bag Dispenser Bear", 0, "2026/05/gackisackerlbaerenmann_vo-300x300.webp", "2026/05/gackisackerlbaerenmann_hi-300x300.webp", ["2026/05/gackisackerlbaerenmann_vo.webp", "2026/05/gackisackerlbaerenmann_hi.webp"]),
 ("winterwonderland-coat-red", "Dog Coat Winter Light Blue", 3, "2023/11/DSC_2035-Bearbeitet-300x300.png", "2023/11/DSC_2027-Bearbeitet-300x300.png", ["2023/11/DSC_2035-Bearbeitet.png", "2023/11/DSC_2027-Bearbeitet.png"]),
 ("dog-travel-bed-teddy", "Dog Travel Bed Teddy", 1, "2024/05/taschedunkelblaumotiv-1-300x300.webp", "2024/05/taschedunkelblaulogo-1-300x300.webp", ["2024/05/taschedunkelblaumotiv-1.webp", "2024/05/taschedunkelblaulogo-1.webp", "2024/05/taschedunkelblauoffen.webp"]),
 ("dog-raincoat-wormie", "Dog Raincoat Wormie", 2, "2023/12/regenmantel_blau_tropfen_2000x2000-300x300.png", "2023/12/regenmantel_blau_tropfen_seite2_2000x2000.png", ["2023/12/regenmantel_blau_tropfen_2000x2000.png", "2023/12/regenmantel_blau_tropfen_seite2_2000x2000.webp"]),
 ("dog-coat-magic-black", "Dog Coat Magic Black", 3, "2023/11/DSC_2051-Bearbeitet-300x300.png", "2023/11/DSC_2054-Bearbeitet-300x300.png", ["2023/11/DSC_2051-Bearbeitet.png", "2023/11/DSC_2054-Bearbeitet.png"]),
 ("dog-coat-fast-food-black", "Dog Coat Fast Food Black", 3, "2023/11/Maentel-Souldog-555-Bearbeitet-300x300.png", "2023/11/Maentel-Souldog-557-Bearbeitet-300x300.png", ["2023/11/Maentel-Souldog-555-Bearbeitet.png", "2023/11/Maentel-Souldog-557-Bearbeitet.png"]),
 ("dog-collar-fruits-blue-red", "Dog Collar Fruits Blue Red Medium", 4, "2023/11/DSC_1911-300x300.png", "2023/11/DSC_1913-300x300.png", ["2023/11/DSC_1911.png", "2023/11/DSC_1913.png", "2023/11/DSC_1912.png", "2023/11/DSC_1831.png", "2023/11/DSC_1861.png"]),
 ("dog-coat-marguerites-pug", "Dog Coat Marguerites (Pug Version)", 3, "2023/12/mantel_weinrot_margariten_2000x2000-300x300.png", "2023/12/mantel_weinrot_margariten_zweiteseite_2000x2000.png", ["2023/12/mantel_weinrot_margariten_2000x2000.png", "2023/12/mantel_weinrot_margariten_zweiteseite_2000x2000.webp", "2023/12/mantel_weinrot_margariten_innen_2000x2000.webp"]),
 ("dog-collar-fruits-yellow-black-large-copy", "Dog Collar Fruits Light Blue Brown Large", 4, "2023/11/DSC_1891-300x300.png", "2023/11/DSC_1894-300x300.png", ["2023/11/DSC_1891.png", "2023/11/DSC_1894.png", "2023/11/DSC_1807.png", "2023/11/DSC_1804.png", "2023/11/DSC_1854.png"]),
 ("dog-coat-succulents-pug-version", "Dog Coat Succulents (Pug Version)", 3, "2023/12/mantel_mint_kakteen_logoseite_2000x2000.webp", "2023/12/mantel_mint_kakteen_2000x2000.png", ["2023/12/mantel_mint_kakteen_logoseite_2000x2000.webp", "2023/12/mantel_mint_kakteen_2000x2000.webp"]),
 ("dog-collar-fruits-black-small", "Dog Collar Fruits Black Small", 4, "2023/11/DSC_1900-300x300.png", "2023/11/DSC_1899-300x300.png", ["2023/11/DSC_1900.png", "2023/11/DSC_1899.png", "2023/11/DSC_1822.png", "2023/11/DSC_1841.png"]),
 ("dog-poop-bag-dispenser-2", "Dog Poop Bag Dispenser Gadse", 0, "2026/05/gackisackerlgads_produktfoto_vo-300x300.webp", "2026/05/gackisackerlgads_produktfoto_hi-300x300.webp", ["2026/05/gackisackerlgads_produktfoto_vo.webp", "2026/05/gackisackerlgads_produktfoto_hi.webp"]),
 ("dog-poop-bag-dispenser", "Dog Poop Bag Dispenser", 0, "2025/06/gackisackergacki-300x300.webp", "2025/06/gackisackergacki-300x300.webp", ["2025/06/gackisackergacki.webp"]),
 ("dog-travel-bed-cloudy", "Dog Travel Bed Cloudy", 1, "2024/05/taschehellblaumotiv-300x300.webp", "2024/05/taschehellblaulogo-300x300.webp", ["2024/05/taschehellblaumotiv.webp", "2024/05/taschehellblaulogo.webp", "2024/05/taschehellblauoffen.webp"]),
 ("dog-coat-forest", "Dog Coat Forest", 3, "2023/12/mantel_gruen_wald-300x300.png", "2023/12/mantel_gruen_wald_seite2-300x300.png", ["2023/12/mantel_gruen_wald.png", "2023/12/mantel_gruen_wald_seite2.png", "2023/12/mantel_gruen_wald_innen-copy.png"]),
 ("leather-dogcollar-nightblue-medium", "Dog Collar Fruits Magenta Nightblue Medium", 4, "2023/11/DSC_1868-300x300.png", "2023/11/DSC_1871-300x300.png", ["2023/11/DSC_1868.png", "2023/11/DSC_1871.png", "2023/11/DSC_1879.png", "2023/11/DSC_1887.png", "2023/11/DSC_1851.png"]),
 ("dog-coat-winter-light-blue-mini", "Dog Coat Winter Mini", 3, "2023/12/mantel_hellblau_eisbaer_seite2_2000x2000-300x300.png", "2023/12/mantel_hellblau_eisbaer_2000x2000-300x300.png", ["2023/12/mantel_hellblau_eisbaer_seite2_2000x2000.png", "2023/12/mantel_hellblau_eisbaer_2000x2000.png"]),
 ("dog-coat-christmas-red", "Dog Coat Christmas Red", 3, "2023/11/DSC_2026-Bearbeitet-300x300.png", "2023/11/DSC_2024-Bearbeitet-300x300.png", ["2023/11/DSC_2026-Bearbeitet.png", "2023/11/DSC_2024-Bearbeitet.png"]),
 ("dog-travel-bed-magenta", "Dog Travel Bed Magenta", 1, "2024/05/taschemagentamotiv-1-300x300.webp", "2024/05/taschemagentalogo-1-300x300.webp", ["2024/05/taschemagentamotiv-1.webp", "2024/05/taschemagentalogo-1.webp", "2024/05/taschemagentaoffen.webp"]),
 ("dog-coat-swamp-khaki", "Dog Coat Swamp Khaki", 3, "2023/11/DSC_2047-Bearbeitet-300x300.png", "2023/11/DSC_2042-Bearbeitet-300x300.png", ["2023/11/DSC_2047-Bearbeitet.png", "2023/11/DSC_2042-Bearbeitet.png"]),
 ("dog-collar-lawn-green", "Dog Collar Lawn Green", 4, "2023/11/DSC_1904-300x300.png", "2023/11/DSC_1906-300x300.png", ["2023/11/DSC_1904.png", "2023/11/DSC_1905.png", "2023/11/DSC_1906.png", "2023/11/DSC_1833.png"]),
 ("dog-poop-bag-prosi", "Dog Poop Bag Dispenser Prosi", 0, "2024/05/gackisackerlprosiv2-300x300.webp", "2024/05/gackisackerlprosiv2-300x300.webp", ["2024/05/gackisackerlprosiv2.webp"]),
 ("dog-poop-bag-dispenser-piggy", "Dog Poop Bag Dispenser Piggy", 0, "2024/12/gackisackerlschweindi-300x300.webp", "2024/12/gackisackerlschweindi-300x300.webp", ["2024/12/gackisackerlschweindi.webp"]),
 ("dog-travel-bed-black", "Dog Travel Bed Black", 1, "2024/05/tascheschwarzlogo-300x300.webp", "2024/05/tascheschwarz-300x300.webp", ["2024/05/tascheschwarzlogo.webp", "2024/05/tascheschwarz.webp", "2024/05/tascheschwarzoffen.webp"]),
 ("dog-collar-ocean-light-blue", "Dog Collar Ocean Light Blue", 4, "2023/11/DSC_1897-300x300.png", "2023/11/DSC_1895-300x300.png", ["2023/11/DSC_1897.png", "2023/11/DSC_1898.png", "2023/11/DSC_1896.png", "2023/11/DSC_1895.png", "2023/11/DSC_1834.png", "2023/11/DSC_1850.png"]),
 ("dog-coat-cozy-rust", "Dog Coat Cozy Rust", 3, "2023/11/Maentel-Souldog-542-Bearbeitet-300x300.png", "2023/11/Maentel-Souldog-549-Bearbeitet-300x300.png", ["2023/11/Maentel-Souldog-542-Bearbeitet.png", "2023/11/Maentel-Souldog-549-Bearbeitet.png"]),
 ("dog-collar-fruits-yellow-black-large", "Dog Collar Fruits Yellow Black Large", 4, "2023/11/DSC_1902-300x300.png", "2023/11/DSC_1903-300x300.png", ["2023/11/DSC_1902.png", "2023/11/DSC_1903.png", "2023/11/DSC_1815.png", "2023/11/DSC_1820.png", "2023/11/DSC_1853.png"]),
]

DESC = {
 "en": [
  '<p style="font-weight: 400">Dog poop bag holder and dispenser with a carabiner for easy attachment to leashes or handbags</p>\n<p style="font-weight: 400"><strong>Price List</strong></p>\n<p style="font-weight: 400">One Size: 28 €</p>\n<p style="font-weight: 400"><strong>Material</strong></p>\n<p style="font-weight: 400">Outer material: 100% polyester (softshell)</p>',
  '<p style="font-weight: 400">Dog travel mat that is foldable into a shoulder bag. Suitable for small and medium-sized dogs.</p>\n<p style="font-weight: 400"><strong>Price List</strong></p>\n<p style="font-weight: 400">One Size: 110 €</p>\n<p style="font-weight: 400"><strong>Description</strong></p>\n<p style="font-weight: 400">This foldable bed transforms into a designer bag with ease, making it perfect for café terraces, car trips, or as a couch protector. It provides a familiar, comfortable spot for your dog, helping them quickly adapt to new settings.</p>\n<p style="font-weight: 400"><strong>Material</strong></p>\n<p style="font-weight: 400">Outer material: 100% polyester (softshell)</p>\n<p style="font-weight: 400">Padding: 100% polyester</p>',
  '<p>The Winter Coat with unique hand-illustrated embroidery brings warm comfort to dogs of all sizes &#8211; from Chihuahuas to Great Danes.</p>\n<p><strong>Price List</strong></p>\n<p>Size 1 -3: 139€</p>\n<p>Size 4 &#8211; 6: 149€</p>\n<p>Size 7 &#8211; 9: 165€</p>\n<p><strong>Description</strong></p>\n<p>The Raincoat offers a solution for dogs with little undercoat, city dogs and/or dogs with joint diseases. Crafted from high-quality material with a soft cotton fleece lining, the coat provides warmth from the belly to the back without interfering with natural movements. The specialized Velcro fastener guarantees a secure fit. Custom tailoring is available for dogs beyond standard size range to ensure a perfect fit.</p>\n<p><strong>Material</strong></p>\n<p>Outer material: 100% polyester</p>\n<p>Inner lining: 100% cotton</p>',
  '<p>The Winter Coat with unique hand-illustrated embroidery brings warm comfort to dogs of all sizes &#8211; from Chihuahuas to Great Danes.</p>\n<p><strong>Price List</strong></p>\n<p>Size 1 -3: 139€</p>\n<p>Size 4 &#8211; 6: 149€</p>\n<p>Size 7 &#8211; 9: 165€</p>\n<p><strong>Description</strong></p>\n<p>The Winter Coat offers a solution for dogs with little undercoat, city dogs and/or dogs with joint diseases. Crafted from high-quality Softshell material with padding and a soft cotton fleece lining, the coat provides warmth from the belly to the back without interfering with natural movements. The specialized Velcro fastener guarantees a secure fit. Custom tailoring is available for dogs beyond standard size range to ensure a perfect fit.</p>\n<p><strong>Material</strong></p>\n<p>Outer material: 100% polyester</p>\n<p>Inner lining: 100% cotton</p>',
  '<p>Smooth leather dog collar with stainless steel buckle and interchangeable fabric cover</p>\n<p>Price list<br />\nSize S (24.5 – 33.5 cm): 50€<br />\nSize M (33.5 – 42.5 cm): 55€<br />\nSize L (43 – 49 cm): 60€</p>\n<p>Description<br />\nAll collars are handcrafted with a durable leather base and an interchangeable fabric cover. With lots of stylish and machine washable cover variations, you can easily customize your dog&#8217;s appearance to suit any occasion. Regular conditioning ensures that the leather collar will last for many years.</p>\n<p>Material<br />\nLeather: genuine cowhide leather<br />\nTextile Cover: 100% polyester</p>',
 ],
 "de": [
  '<p>Gackisackerl-Halter und -Spender mit Karabiner zum einfachen Befestigen an Leine oder Handtasche</p>\n<p><strong>Preisliste</strong></p>\n<p>Einheitsgröße: 28 €</p>\n<p><strong>Material</strong></p>\n<p>Obermaterial: 100 % Polyester (Softshell)</p>',
  '<p>Hunde-Reisedecke, die sich zu einer Umhängetasche falten lässt. Geeignet für kleine und mittelgroße Hunde.</p>\n<p><strong>Preisliste</strong></p>\n<p>Einheitsgröße: 110 €</p>\n<p><strong>Beschreibung</strong></p>\n<p>Dieses faltbare Bett verwandelt sich mühelos in eine Designertasche – perfekt für den Schanigarten, Autofahrten oder als Sofaschutz. Es bietet deinem Hund einen vertrauten, bequemen Platz und hilft ihm, sich schnell an neue Umgebungen zu gewöhnen.</p>\n<p><strong>Material</strong></p>\n<p>Obermaterial: 100 % Polyester (Softshell)</p>\n<p>Füllung: 100 % Polyester</p>',
  '<p>Der Wintermantel mit einzigartiger, handillustrierter Stickerei schenkt Hunden aller Größen wohlige Wärme – vom Chihuahua bis zur Dogge.</p>\n<p><strong>Preisliste</strong></p>\n<p>Größe 1 – 3: 139€</p>\n<p>Größe 4 – 6: 149€</p>\n<p>Größe 7 – 9: 165€</p>\n<p><strong>Beschreibung</strong></p>\n<p>Der Regenmantel ist die Lösung für Hunde mit wenig Unterwolle, Stadthunde und/oder Hunde mit Gelenkerkrankungen. Aus hochwertigem Material mit weichem Baumwollfleece-Futter gefertigt, wärmt der Mantel vom Bauch bis zum Rücken, ohne die natürlichen Bewegungen einzuschränken. Der spezielle Klettverschluss sorgt für sicheren Halt. Für Hunde außerhalb der Standardgrößen fertigen wir gerne auf Maß, damit er perfekt passt.</p>\n<p><strong>Material</strong></p>\n<p>Obermaterial: 100 % Polyester</p>\n<p>Futter: 100 % Baumwolle</p>',
  '<p>Der Wintermantel mit einzigartiger, handillustrierter Stickerei schenkt Hunden aller Größen wohlige Wärme – vom Chihuahua bis zur Dogge.</p>\n<p><strong>Preisliste</strong></p>\n<p>Größe 1 – 3: 139€</p>\n<p>Größe 4 – 6: 149€</p>\n<p>Größe 7 – 9: 165€</p>\n<p><strong>Beschreibung</strong></p>\n<p>Der Wintermantel ist die Lösung für Hunde mit wenig Unterwolle, Stadthunde und/oder Hunde mit Gelenkerkrankungen. Aus hochwertigem Softshell mit Wattierung und weichem Baumwollfleece-Futter gefertigt, wärmt der Mantel vom Bauch bis zum Rücken, ohne die natürlichen Bewegungen einzuschränken. Der spezielle Klettverschluss sorgt für sicheren Halt. Für Hunde außerhalb der Standardgrößen fertigen wir gerne auf Maß, damit er perfekt passt.</p>\n<p><strong>Material</strong></p>\n<p>Obermaterial: 100 % Polyester</p>\n<p>Futter: 100 % Baumwolle</p>',
  '<p>Hundehalsband aus Glattleder mit Edelstahlschnalle und austauschbarem Stoffüberzug</p>\n<p>Preisliste<br />\nGröße S (24,5 – 33,5 cm): 50€<br />\nGröße M (33,5 – 42,5 cm): 55€<br />\nGröße L (43 – 49 cm): 60€</p>\n<p>Beschreibung<br />\nAlle Halsbänder werden in Handarbeit auf einer robusten Lederbasis mit austauschbarem Stoffüberzug gefertigt. Mit vielen stylischen, waschmaschinenfesten Überzügen kannst du den Look deines Hundes ganz einfach jedem Anlass anpassen. Bei regelmäßiger Pflege hält das Lederhalsband viele Jahre.</p>\n<p>Material<br />\nLeder: echtes Rindsleder<br />\nStoffüberzug: 100 % Polyester</p>',
 ],
}

# Alte Designs (Mäntel, Regenmantel) sind derzeit ausgeblendet. Zum Wieder-Anzeigen die Zahl aus HIDDEN_DESC entfernen.
HIDDEN_DESC = {2, 3}
P = [p for p in P if p[2] not in HIDDEN_DESC]

DE_TYPES = [("Dog Poop Bag Dispenser", "Gackisackerlspender"), ("Dog Travel Bed", "Hunde-Reisebett"),
            ("Dog Raincoat", "Hunde-Regenmantel"), ("Dog Coat", "Hundemantel"), ("Dog Collar", "Hundehalsband")]
DE_NAMES = {"Marguerites (Pug Version)": "Margeriten (Mops-Version)", "Succulents (Pug Version)": "Sukkulenten (Mops-Version)"}


# ---------------------------------------------------------------- products from content/produkte
# Jeder Ordner in content/produkte/ ist ein Produkt (Lenis Ordner "Produkte" wird dorthin kopiert).
# text.txt = Deutsch (von Leni), text.en.txt = Englisch (von Claude übersetzt), Fotos 1.jpg, 2.jpg, ...
import json, re as _re
CONTENT = pathlib.Path(__file__).resolve().parent.parent / "content"
LEGACY = json.loads((CONTENT / "legacy.json").read_text(encoding="utf-8")) if (CONTENT / "legacy.json").exists() else {}
FIELDS = ["Kurztext", "Preise", "Beschreibung", "Material", "Pflege"]
LABELS = {"de": {"Preise": "Preisliste", "Beschreibung": "Beschreibung", "Material": "Material", "Pflege": "Pflege"},
          "en": {"Preise": "Price List", "Beschreibung": "Description", "Material": "Material", "Pflege": "Care"}}
PHOTO = _re.compile(r"^(\d+)\.(jpe?g|png|webp|heic)$", _re.I)


def parse_text(path):
    d = {"Name": "", "Status": ""}
    cur = None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        m = _re.match(r"^\s*(Name|Status|Kurztext|Preise|Beschreibung|Material|Pflege)\s*:\s*(.*)$", line)
        if m:
            cur = m.group(1)
            d[cur] = m.group(2).strip()
            continue
        if cur in FIELDS:
            d[cur] = (d.get(cur, "") + "\n" + line).strip("\n")
    return {k: v.strip() for k, v in d.items()}


def slugify(t):
    t = t.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def desc_html(L, d):
    out = []
    if d.get("Kurztext"):
        out.append(f"<p>{e(d['Kurztext']).replace(chr(10), '<br>')}</p>")
    for k in ["Preise", "Beschreibung", "Material", "Pflege"]:
        lines = [x.strip() for x in d.get(k, "").splitlines() if x.strip()]
        if lines:
            out.append(f"<p><strong>{LABELS[L][k]}</strong></p>" + "".join(f"<p>{e(x)}</p>" for x in lines))
    return "\n".join(out)


def process_photos(folder, slug):
    """Fotos verkleinern: site/img/<slug>/<n>.jpg (groß) und <n>-t.webp (quadratisch, für den Shop)."""
    files = sorted((f for f in folder.iterdir() if PHOTO.match(f.name)), key=lambda f: int(PHOTO.match(f.name).group(1)))
    if not files:
        return None
    from PIL import Image, ImageOps
    try:
        import pillow_heif
        pillow_heif.register_heif_opener()
    except ImportError:
        pass
    outdir = OUT / "img" / slug
    outdir.mkdir(parents=True, exist_ok=True)
    big, thumbs = [], []
    for k, f in enumerate(files, 1):
        im = ImageOps.exif_transpose(Image.open(f))
        has_alpha = im.mode in ("RGBA", "LA") or "transparency" in im.info
        im = im.convert("RGBA" if has_alpha else "RGB")
        im.thumbnail((1600, 1600))
        name = f"{k}.webp" if has_alpha else f"{k}.jpg"
        im.save(outdir / name, quality=82)
        t = im.copy()
        t.thumbnail((1000, 1000))
        sq = Image.new("RGBA", (1000, 1000), (0, 0, 0, 0))
        sq.paste(t, ((1000 - t.width) // 2, (1000 - t.height) // 2), t if t.mode == "RGBA" else None)
        sq.save(outdir / f"{k}-t.webp", quality=85)
        big.append(("local", f"img/{slug}/{name}"))
        thumbs.append(("local", f"img/{slug}/{k}-t.webp"))
    # gleiche Fotos (z. B. 1 und 2 identisch) nur einmal in der Galerie zeigen
    seen, gal = set(), []
    for f, b in zip(files, big):
        key = f.read_bytes()
        if key not in seen:
            seen.add(key)
            gal.append(b)
    return {"front": thumbs[0], "back": thumbs[1] if len(thumbs) > 1 else thumbs[0], "gallery": gal}


def load_products():
    items = []
    base = CONTENT / "produkte"
    if not base.exists():
        return items
    for folder in sorted(base.iterdir()):
        if not folder.is_dir() or folder.name.startswith(("_", ".")) or not (folder / "text.txt").exists():
            continue
        de = parse_text(folder / "text.txt")
        en = parse_text(folder / "text.en.txt") if (folder / "text.en.txt").exists() else de
        leg = LEGACY.get(folder.name)
        slug = leg["slug"] if leg else slugify(en.get("Name") or folder.name)
        pics = process_photos(folder, slug)
        if not pics and leg:
            pics = {"front": ("legacy", leg["front"]), "back": ("legacy", leg["back"]), "gallery": [("legacy", x) for x in leg["gallery"]]}
        if not pics:
            print("  ! ohne Fotos übersprungen:", folder.name)
            continue
        items.append({"slug": slug, "name": {"de": de.get("Name") or folder.name, "en": en.get("Name") or de.get("Name") or folder.name},
                      "desc": {"de": desc_html("de", de), "en": desc_html("en", en)},
                      "short": {"de": de.get("Kurztext", ""), "en": en.get("Kurztext", "") or de.get("Kurztext", "")},
                      "soldout": "ausverkauft" in de.get("Status", "").lower(), **pics})
    return items


PRODUCTS = None


import hashlib as _h


def src(ref, r):
    kind, path = ref
    if kind == "legacy":
        return img(path)
    f = OUT / path                       # Versionsnummer, damit neue Fotos sofort sichtbar sind
    v = _h.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else ""
    return r + path + (f"?v={v}" if v else "")


import hashlib as _h
ASSET_V = _h.md5(b"".join((OUT / "assets" / n).read_bytes() for n in ("barko.css", "barko.js"))).hexdigest()[:8]


def pname(L, name):
    if L == "en":
        return name
    for en, de in DE_TYPES:
        if name.startswith(en):
            rest = name[len(en):].strip()
            rest = DE_NAMES.get(rest, rest)
            return (de + " " + rest).strip()
    return name


THEMES = [("TEDDY", "Teddy", "rgb(7, 34, 69)", "2024/05/teddy.webp"),
          ("MARGUERITES", "Margeriten", "rgb(86, 16, 46)", "2024/05/margueritas.webp"),
          ("SUCCULENTS", "Sukkulenten", "rgb(117, 145, 129)", "2024/05/Group-11succulents.webp"),
          ("CLOUDS", "Wolken", "rgb(63, 154, 218)", "2024/05/Group-12clouds.webp"),
          ("SPRING", "Frühling", "rgb(204, 37, 117)", "2024/05/spring.webp"),
          ("Swamp", "Sumpf", "rgb(63, 68, 46)", "2023/10/Sumpftiere.png"),
          ("Cozy", "Cozy", "rgb(159, 58, 27)", "2023/10/Cozy.png"),
          ("Winter", "Winter", "rgb(188, 206, 241)", "2023/10/Winter.png"),
          ("Merry Christmas", "Frohe Weihnachten", "rgb(144, 8, 8)", "2023/10/Christmas.png"),
          ("Fast Food", "Fast Food", "rgb(0, 0, 0)", "2023/10/FastFood.png")]

T = {
 "en": dict(nav=[("shop/", "Shop"), ("about/", "About"), ("contact/", "Contact")],
            other="DE", imprint="Imprint", enter="Enter", back="Back", request="Request",
            quote="„With passion for art and craftsmanship, our design label creates innovative dog accessories that optimally meet the needs of dogs. Hand illustrated machine embroidery adds aesthetics and uniqueness to a practical design. Every Product is handmade in Austria with high-quality and lots of love!“",
            ph=("Name", "Email", "Type your message"), send="Send", sent="Your email program is opening. If not, write to office@barko.at",
            imprint_h="IMPRINT", t_shop="Shop", t_about="About", t_themes="THEMES", t_contact="Contact", t_imprint="Imprint",
            menu="Menu", privacy="Privacy", soldout="Sold out",
            desc="BARKO – designer dog accessories from Vienna. Hand-illustrated embroidery, practical design, made in Austria.", prev="Previous image", next="Next image"),
 "de": dict(nav=[("shop/", "Shop"), ("about/", "Über uns"), ("contact/", "Kontakt")],
            other="EN", imprint="Impressum", enter="Enter", back="Zurück", request="Anfragen",
            quote="„Mit Leidenschaft für Kunst und Handwerk entwirft unser Designlabel innovative Hundeaccessoires, die optimal auf die Bedürfnisse von Hunden abgestimmt sind. Handillustrierte Maschinenstickerei verleiht praktischem Design Ästhetik und Einzigartigkeit. Jedes Produkt wird in Österreich in hochwertiger Qualität und mit viel Liebe handgefertigt!“",
            ph=("Name", "E-Mail", "Deine Nachricht"), send="Senden", sent="Dein E-Mail-Programm öffnet sich. Falls nicht, schreib an office@barko.at",
            imprint_h="IMPRESSUM", t_shop="Shop", t_about="Über uns", t_themes="MOTIVE", t_contact="Kontakt", t_imprint="Impressum",
            menu="Menü", privacy="Datenschutz", soldout="Ausverkauft",
            desc="BARKO – Hundeaccessoires aus Wien. Handillustrierte Stickerei, durchdachtes Design, gefertigt in Österreich.", prev="Vorheriges Bild", next="Nächstes Bild"),
}

BURGER = '<svg class="burger" viewBox="0 0 23.3 15" aria-hidden="true"><g fill="#CD2587"><path d="M1.4,3.4c2.3,0,4.5,0.1,6.8,0.2c1.1,0.1,2.2,0.1,3.3,0.1c0.5,0,1.2,0,1.7-0.2c0.5-0.1,0.9-0.4,1.4-0.6 c-0.3,0.1-0.5,0.1-0.8,0.2C15,2.9,16,3.5,17.1,3.5c1.2,0,2.3-0.1,3.5,0c0.8,0.1,1.6-0.2,1.8-1c0.2-0.7-0.2-1.7-1-1.8 c-1-0.1-2-0.3-2.9-0.3c-0.4,0-0.7,0.1-1.1,0.1c-0.3,0-0.6-0.1-1-0.1C15.7,0.2,14.9,0,14.2,0c-0.8,0-1.4,0.6-2.1,0.6 c-1.8,0.1-3.6,0-5.3-0.2C5,0.3,3.2,0.4,1.4,0.4C-0.5,0.4-0.5,3.4,1.4,3.4L1.4,3.4z"/><path d="M1.1,8.6c0.9,0.2,1.8,0.1,2.6,0c0.8,0,1.6-0.1,2.4-0.2c0.9,0,1.8,0,2.8,0c0.8,0.1,1.5,0.3,2.3,0.4 c1.4,0.1,2.9,0.2,4.4,0.2c1.6-0.1,3.2-0.3,4.8-0.3c1.9,0,1.9-3,0-3c-3,0-6,0.4-9,0.1C10.7,5.9,10,5.6,9.3,5.6 C8.5,5.5,7.7,5.5,6.9,5.5c-0.8,0-1.6,0.1-2.4,0.1c-0.5,0-0.9,0-1.4,0.1c-0.4,0-0.8,0.1-1.1,0.1C0.1,5.3-0.7,8.2,1.1,8.6L1.1,8.6z"/><path d="M2.6,14.7c1.5-0.5,3-0.9,4.6-0.5c1.6,0.4,3.1,0.6,4.7,0.7c1.8,0.2,3.5,0,5.2-0.3c1.6-0.2,3.2-0.1,4.8-0.1 c1.9,0,1.9-3,0-3c-1.6,0-3.2-0.1-4.8,0.1c-1.9,0.3-3.7,0.4-5.6,0.3c-0.8-0.1-1.6-0.1-2.4-0.3c-0.8-0.2-1.6-0.5-2.4-0.5 c-1.7-0.1-3.3,0.2-4.9,0.7C0,12.4,0.7,15.3,2.6,14.7L2.6,14.7z"/></g></svg>'
CLOSE = '<svg class="x" viewBox="0 0 23.3 19" aria-hidden="true"><g fill="#CD2587"><path d="M3.8,17c-0.1,0.2,0.1,0,0.3-0.1c0.3-0.2,0.5-0.4,0.8-0.6c0.7-0.6,1.3-1.2,2.1-1.8c1.5-1.1,3-2.3,4.5-3.4 c1.5-1.1,3-2.2,4.3-3.5c1.2-1.2,2.6-2.3,4.1-3.2c1.7-1,0.2-3.6-1.5-2.6c-0.8,0.5-1.5,1.1-2.2,1.6c-0.8,0.6-1.6,1.1-2.3,1.8 c-1.4,1.4-3,2.6-4.6,3.8c-0.8,0.6-1.5,1.3-2.3,1.9C6,11.5,5.2,12,4.4,12.6c-0.7,0.5-1.5,1.3-2,1.7c-0.7,0.5-1.4,1-1.6,1.9 C0.5,18.1,3.4,18.9,3.8,17L3.8,17z"/><path d="M1.3,3c0.8,0.7,1.6,1.5,2.5,2.1c0.8,0.6,1.7,1.1,2.4,1.8c0.8,0.7,1.6,1.4,2.5,2c0.4,0.3,0.8,0.5,1.1,0.8 c0.4,0.4,0.7,0.7,1.1,1.1c0.8,0.5,1.6,1,2.4,1.6c0.6,0.5,1.3,0.9,1.7,1.4c0.6,0.9,1.4,1.6,2.1,2.4c0.6,0.8,1.6,1.3,2.5,1.9 c1.6,1,3.1-1.6,1.5-2.6c-0.4-0.3-0.9-0.6-1.3-0.9c-0.3-0.2-0.4-0.4-0.7-0.8c-0.6-0.8-1.3-1.6-2-2.3c-0.5-0.6-1.3-1.1-2-1.6 c-0.8-0.6-1.6-1.1-2.4-1.6c-0.7-0.5-1.2-1.2-1.9-1.7C9.9,6.1,9.2,5.5,8.4,4.8C7.6,4,6.7,3.4,5.8,2.8C5,2.2,4.2,1.5,3.4,0.9 c-0.6-0.5-1.5-0.6-2.1,0C0.8,1.4,0.7,2.5,1.3,3L1.3,3z"/></g></svg>'
ARROW_L = '<svg viewBox="0 0 256 512" aria-hidden="true"><path d="M31.7 239l136-136c9.4-9.4 24.6-9.4 33.9 0l22.6 22.6c9.4 9.4 9.4 24.6 0 33.9L127.9 256l96.4 96.4c9.4 9.4 9.4 24.6 0 33.9L201.7 409c-9.4 9.4-24.6 9.4-33.9 0l-136-136c-9.5-9.4-9.5-24.6-.1-34z"/></svg>'
ARROW_R = '<svg viewBox="0 0 256 512" aria-hidden="true"><path d="M224.3 273l-136 136c-9.4 9.4-24.6 9.4-33.9 0l-22.6-22.6c-9.4-9.4-9.4-24.6 0-33.9l96.4-96.4-96.4-96.4c-9.4-9.4-9.4-24.6 0-33.9L54.3 103c9.4-9.4 24.6-9.4 33.9 0l136 136c9.5 9.4 9.5 24.6.1 34z"/></svg>'


def img(path):
    return IMG + path if IMG.startswith("http") or IMG.startswith("/") else IMG + path


def write(rel, content):
    p = OUT / rel / "index.html" if rel else OUT / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


PAGES = []


def page(L, rel, title, body, active=None, chrome=True, desc=None, image=None):
    """rel: path of this page relative to the language root ('' for home)."""
    full = ("de/" if L == "de" else "") + rel
    depth = full.count("/")
    r = "../" * depth                 # to site root
    home = r + ("de/" if L == "de" else "")
    other = r + ("" if L == "de" else "de/") + rel
    t = T[L]
    desc = " ".join((desc or t["desc"]).split())[:300]
    image = image or SITE + "img/og.jpg"
    PAGES.append(full)
    en_href = r + rel
    de_href = r + "de/" + rel
    sw = (f'<div class="lsw"><a href="{de_href}" hreflang="de"{" class=on" if L == "de" else ""}>DE</a>'
          f'<span>|</span><a href="{en_href}" hreflang="en"{" class=on" if L == "en" else ""}>EN</a></div>')
    links = "".join(f'<a href="{home}{h}"{" class=on" if h == active else ""}>{x}</a>' for h, x in t["nav"])
    head = f"""<!DOCTYPE html>
<html lang="{'de-AT' if L == 'de' else 'en-US'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{full}">
<link rel="alternate" hreflang="en" href="{SITE}{rel}"><link rel="alternate" hreflang="de" href="{SITE}de/{rel}"><link rel="alternate" hreflang="x-default" href="{SITE}{rel}">
<meta property="og:type" content="website"><meta property="og:site_name" content="BARKO">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{full}"><meta property="og:image" content="{e(image)}">
<meta property="og:locale" content="{'de_AT' if L == 'de' else 'en_US'}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{img('2022/08/dog-copy-100x100.png')}">
<link rel="stylesheet" href="{r}assets/barko.css?v={ASSET_V}">
</head>
<body>
"""
    wp = lambda h: h.replace("__WP__/", r + "assets/wp/")
    if not chrome:
        return wp(head + sw + body + "\n</body>\n</html>\n")
    hdr = f"""<header class="hdr">
 {sw}
 <div class="box">
  <nav class="nav" aria-label="Menu">{links}</nav>
  <a class="logo" href="{home}"><img src="{r}assets/logo.png" width="175" height="36" alt="Barko"></a>
  <button class="toggle" type="button" aria-label="{t['menu']}" aria-expanded="false">{BURGER}{CLOSE}</button>
 </div>
 <nav class="dd" aria-label="Menu">{links}</nav>
</header>
<main>
"""
    ftr = f"""</main>
<footer class="ftr">
 <img src="{img('2023/10/5-300x198.png')}" width="300" height="198" alt="">
 <div class="fl"><a href="{home}impressum/">{t['imprint']}</a><a href="{home}datenschutz/">{t['privacy']}</a><a href="https://www.instagram.com/barko.at/" target="_blank" rel="noopener">Instagram</a></div>
</footer>
<script src="{r}assets/barko.js?v={ASSET_V}"></script>
</body>
</html>
"""
    return wp(head + hdr + body + "\n" + ftr)


def build(L):
    t = T[L]
    pre = "de/" if L == "de" else ""
    # Enter
    r0 = "../" if L == "de" else ""
    write(pre.rstrip("/"), page(L, "", "Barko – Designed for Dogs", f"""<div class="enter">
 <img class="l1" src="{r0}assets/logo.png" width="150" height="31" alt="Barko">
 <img class="l2" src="{img('2024/12/animation_enterpage_500px_pinkbg-1.gif')}" width="400" height="400" alt="">
 <a class="btn" href="shop/">{t['enter']}</a>
</div>""", chrome=False))

    # Shop
    global PRODUCTS
    if PRODUCTS is None:
        PRODUCTS = load_products()
    so = t["soldout"]
    r = "../../" if L == "de" else "../"
    items = "".join(
        f'<div class="item"><div class="ic"><a class="front" href="../product/{p["slug"]}/"><img src="{src(p["front"], r)}" width="410" height="410" alt="{e(p["name"][L])}"></a>'
        f'<a class="back" href="../product/{p["slug"]}/" tabindex="-1"><img src="{src(p["back"], r)}" width="410" height="410" alt="" loading="lazy"></a>'
        + (f'<span class="so">{so}</span>' if p["soldout"] else "") + '</div></div>'
        for p in PRODUCTS)
    write(pre + "shop", page(L, "shop/", f"{t['t_shop']} – Barko – Designed for Dogs",
                             f'<div class="box shop"><div class="grid">{items}</div></div>', active="shop/"))

    # Products
    rp = "../../../" if L == "de" else "../../"
    for p in PRODUCTS:
        s, name, g = p["slug"], p["name"][L], p["gallery"]
        slides = "".join(f'<div class="slide"><img src="{src(x, rp)}" alt="{e(name)}"{"" if k == 0 else " loading=lazy"}></div>' for k, x in enumerate(g))
        thumbs = "".join(f'<button type="button" aria-label="{k + 1}"><img src="{src(x, rp)}" alt="" loading="lazy"></button>' for k, x in enumerate(g))
        arrows = (f'<button class="nav-arr prev" type="button" aria-label="{t["prev"]}">{ARROW_L}</button>'
                  f'<button class="nav-arr next" type="button" aria-label="{t["next"]}">{ARROW_R}</button>') if len(g) > 1 else ""
        subj = urllib.parse.quote(f"{t['request']}: {name}")
        badge = f'<p class="so-p">{so}</p>' if p["soldout"] else ""
        body = f"""<div class="box prod">
 <div class="backw"><a class="back-btn" href="../../shop/">{t['back']}</a></div>
 <div class="cols">
  <div class="col left">
   <div class="gal"><div class="stage">{arrows}<div class="track">{slides}</div></div></div>
   <div class="thumbs">{thumbs}</div>
  </div>
  <div class="col right">
   <h1 class="ptitle">{e(name)}</h1>{badge}
   <div class="pdesc">{p["desc"][L]}</div>
   <a class="req" href="mailto:{MAIL}?subject={subj}">{t['request']}</a>
  </div>
 </div>
</div>"""
        ogi = src(g[0], SITE) if g else None
        write(pre + "product/" + s, page(L, f"product/{s}/", f"{name} – Barko – Designed for Dogs", body,
                                         desc=p["short"][L] or None, image=ogi))

    # About (Kapitel aus content/about/<NN Name>/text.txt, text.en.txt, 1.jpg)
    ra = "../../" if L == "de" else "../"
    chapters = []
    for k, folder in enumerate(sorted(p for p in (CONTENT / "about").iterdir() if p.is_dir()) if (CONTENT / "about").exists() else []):
        tf = folder / ("text.en.txt" if L == "en" and (folder / "text.en.txt").exists() else "text.txt")
        raw = tf.read_text(encoding="utf-8-sig")
        get = lambda key: (_re.search(rf"^{key}:\s*(.*)$", raw, _re.M) or [None, ""])[1].strip()
        text = raw.split("Text:", 1)[1].strip() if "Text:" in raw else ""
        text = "".join(f"<p>{e(x.strip())}</p>" for x in text.split("\n\n") if x.strip() and not x.strip().startswith("("))
        pics = sorted((f for f in folder.iterdir() if PHOTO.match(f.name)), key=lambda f: int(PHOTO.match(f.name).group(1)))
        anim = get("Animation").lower()
        framed = get("Rahmen").lower() not in ("nein", "no")
        img_html = ""
        if pics:
            from PIL import Image, ImageOps
            try:
                import pillow_heif
                pillow_heif.register_heif_opener()
            except ImportError:
                pass
            (OUT / "img" / "about").mkdir(parents=True, exist_ok=True)
            tags = []
            for j, pic in enumerate(pics, 1):
                im = ImageOps.exif_transpose(Image.open(pic))
                alpha = im.mode in ("RGBA", "LA", "P")
                name = f"{k + 1}-{j}.{'webp' if alpha else 'jpg'}"
                out = OUT / "img" / "about" / name
                if not out.exists():
                    im = im.convert("RGBA" if alpha else "RGB")
                    im.thumbnail((1200, 1200))
                    im.save(out, quality=82)
                tags.append(f'<img src="{ra}img/about/{name}" alt="{e(get("Überschrift")) if j == 1 else ""}"{" loading=lazy" if k else ""}{" class=on" if j == 1 else ""}>')
            mode = "fade" if anim.startswith(("über", "ueber", "fade")) else "flip"
            data = f' data-anim="{mode}"' if len(pics) > 1 else ""
            img_html = f'<div class="ch-pic{"" if framed else " free"}"{data}>' + "".join(tags) + "</div>"
        chapters.append(f"""<section class="ch{' flip' if k % 2 else ''}"><div class="box ch-row">
 {img_html}
 <div class="ch-txt"><p class="ch-no">{k + 1:02d} /</p><h2 class="ch-h">{e(get("Überschrift"))}</h2><p class="ch-s">{e(get("Untertitel"))}</p><div class="ch-t">{text}</div></div>
</div></section>""")
    body = '<div class="about2">' + "".join(chapters) + '</div>'
    write(pre + "about", page(L, "about/", f"{t['t_about']} – Barko – Designed for Dogs", body, active="about/"))

    # Themes
    body = "".join(f"""<section class="theme" style="background-color:{bg}"><div class="box"><img src="{img(src)}" alt="{e(en if L == 'en' else de)}"{'' if k == 0 else ' loading=lazy'}></div></section>
<section class="tname"><div class="box"><h2>{e(en if L == 'en' else de)}</h2></div></section>
""" for k, (en, de, bg, src) in enumerate(THEMES))
    write(pre + "themes", page(L, "themes/", f"{t['t_themes']} – Barko – Designed for Dogs", body, active="themes/"))

    # Contact
    ph = t["ph"]
    body = f"""<section class="contact"><div class="box">
 <div class="c">
  <h1 class="hello">hello : )</h1>
  <form class="cform" data-subject="barko.at">
   <div class="f"><label class="sr-only" for="f-name">{ph[0]}</label><input id="f-name" name="name" type="text" placeholder="{ph[0]}" autocomplete="name"></div>
   <div class="f"><label class="sr-only" for="f-mail">{ph[1]}</label><input id="f-mail" name="email" type="email" placeholder="{ph[1]}" required autocomplete="email"></div>
   <div class="f"><label class="sr-only" for="f-msg">{ph[2]}</label><textarea id="f-msg" name="message" rows="4" placeholder="{ph[2]}"></textarea></div>
   <button type="submit">{t['send']}</button>
   <div class="msg" role="status">{t['sent']}</div>
  </form>
 </div>
 <div class="pic"><img src="{img('2023/10/4-1536x1244.png')}" width="1120" height="907" alt=""></div>
</div></section>"""
    write(pre + "contact", page(L, "contact/", f"{t['t_contact']} – Barko – Designed for Dogs", body, active="contact/"))

    # Imprint
    body = f"""<div class="box imprint">
 <h2>{t['imprint_h']}</h2>
 <div class="t">
  <p><span>Magdalena Wallner</span></p>
  <p><span>Zeinlhofergasse 6/15</span></p>
  <p><span>1050 Wien</span></p>
  <p><span><a href="mailto:{MAIL}">{MAIL}</a></span></p>
  <p><span>+436643784396</span></p>
 </div>
</div>"""
    write(pre + "impressum", page(L, "impressum/", f"{t['t_imprint']} – Barko – Designed for Dogs", body))

    # Datenschutz (content/seiten/datenschutz.txt bzw. datenschutz.en.txt; "## " = Überschrift)
    f = CONTENT / "seiten" / ("datenschutz.en.txt" if L == "en" else "datenschutz.txt")
    html = []
    for block in f.read_text(encoding="utf-8-sig").strip().split("\n\n"):
        block = block.strip()
        if block.startswith("## "):
            html.append(f"<h{2 if not html else 3}>{e(block[3:])}</h{2 if not html else 3}>")
        elif block:
            lines = [e(x) for x in block.split("\n")]
            lines = [x.replace(e(MAIL), f'<a href="mailto:{MAIL}">{e(MAIL)}</a>').replace("dsb.gv.at", '<a href="https://www.dsb.gv.at/" target="_blank" rel="noopener">dsb.gv.at</a>') for x in lines]
            html.append("<p>" + "<br>".join(lines) + "</p>")
    body = '<div class="box privacy">' + "".join(html) + "</div>"
    write(pre + "datenschutz", page(L, "datenschutz/", f"{t['privacy']} – Barko – Designed for Dogs", body))


if __name__ == "__main__":
    import shutil
    for d in ("product", "de/product", "img"):          # alte Produktseiten wegräumen
        shutil.rmtree(OUT / d, ignore_errors=True)
    build("en")
    build("de")
    # Sitemap + robots.txt für Google (die Vorschau überschreibt robots.txt mit "Disallow")
    urls = "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in sorted(set(PAGES)) if "themes" not in u)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    # Vorschaubild zum Teilen (WhatsApp, Instagram …): Logo auf Barko-Rosa
    og = OUT / "img" / "og.jpg"
    if not og.exists():
        from PIL import Image
        bg = Image.new("RGB", (1200, 630), "#E7B0CB")
        logo = Image.open(OUT / "assets" / "logo.png").convert("RGBA")
        logo = logo.resize((700, round(700 * logo.height / logo.width)))
        bg.paste(logo, ((1200 - logo.width) // 2, (630 - logo.height) // 2), logo)
        og.parent.mkdir(parents=True, exist_ok=True)
        bg.save(og, quality=88)
    print("built into", OUT)
