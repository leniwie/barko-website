# Hinweise für Claude

- Inhaberin: Leni (Barko, Hundemode aus Wien). Mit ihr Deutsch sprechen.
- Die Seite ist ein exakter 1:1-Nachbau von barko.at. Stil, Abstände, Schriften und Texte nur ändern, wenn Leni das ausdrücklich möchte.
- Seiten nicht direkt in `site/` von Hand ändern, sondern in `build/build.py` bzw. `site/assets/barko.css` / `barko.js` und dann `python3 build/build.py` ausführen.
- Freigabe (Lenis Wunsch, 29.11.2026): Änderungen direkt auf `main` pushen, sie gehen automatisch in die Vorschau https://leniwie.github.io/barko-website/. Live nur auf Lenis ausdrückliches OK.
- Shop-Reihenfolge ist zufällig (bei jedem Laden neu). Mäntel/Regenmantel sind ausgeblendet (HIDDEN_DESC in build.py). Themes ist nicht im Menü.
- Produkttexte schreibt Leni auf Deutsch, Claude übersetzt ins Englische.
- Den Workflow „Live schalten“ niemals ohne Lenis ausdrückliches OK starten.
- Keine Kasse: Anfragen laufen per mailto an office@barko.at.
