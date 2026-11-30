# Hinweise für Claude

- Inhaberin: Leni (Barko, Hundemode aus Wien). Mit ihr Deutsch sprechen.
- Die Seite ist ein exakter 1:1-Nachbau von barko.at. Stil, Abstände, Schriften und Texte nur ändern, wenn Leni das ausdrücklich möchte.
- Seiten nicht direkt in `site/` von Hand ändern, sondern in `build/build.py` bzw. `site/assets/barko.css` / `barko.js` und dann `python3 build/build.py` ausführen.
- Freigabe (Lenis Wunsch, 29.11.2026): Änderungen direkt auf `main` pushen, sie gehen automatisch in die Vorschau https://leniwie.github.io/barko-website/. Live nur auf Lenis ausdrückliches OK.
- Shop-Reihenfolge ist zufällig (bei jedem Laden neu). Mäntel/Regenmantel sind ausgeblendet (HIDDEN_DESC in build.py). Themes ist nicht im Menü.
- Produkttexte schreibt Leni auf Deutsch, Claude übersetzt ins Englische.
- Den Workflow „Live schalten“ niemals ohne Lenis ausdrückliches OK starten.
- Keine Kasse: Anfragen laufen per mailto an office@barko.at.

## Produkte
- Quelle ist Lenis Ordner auf ihrem Mac: `/Users/C5379943/Library/CloudStorage/OneDrive-SAPSE/Dokumente/Barko/barkowebsite_ca/barko website/` (Unterordner `Produkte/`, `About/`).
- Wenn Leni „neues Produkt“ o. ä. sagt: Ordner `Produkte/` nach `content/produkte/` übernehmen (Ordner mit `_` am Anfang ignorieren), für jede geänderte `text.txt` eine englische `text.en.txt` übersetzen, bauen, auf `main` pushen.
- Fotos `1.jpg`, `2.jpg` … (1 = Shop-Bild, 2 = Bild beim Drüberfahren). `build.py` verkleinert sie (Pillow) nach `site/img/<slug>/`. Ohne Fotos werden die alten Fotos von barko.at verwendet (`content/legacy.json`).
- About: Kapitel in `content/about/<NN Name>/` (text.txt DE, text.en.txt EN, 1.jpg). Fotos aus Lenis `About/`-Ordnern auswählen und als 1.jpg ablegen.
- `Status: AUSVERKAUFT` in text.txt → Hinweis „Ausverkauft“, Anfrage bleibt möglich.
