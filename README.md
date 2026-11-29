# Barko – Website

Statische Website für barko.at (1:1-Nachbau der WordPress-Seite, Deutsch/Englisch, Anfragen per Mail an office@barko.at).

## Aufbau
- `build/build.py` – erzeugt alle Seiten (Texte, Produkte, Übersetzungen stehen hier drin)
- `site/` – die fertige Website (wird von `build.py` erzeugt, CSS/JS/Schriften liegen in `site/assets/`)
- Fotos werden von `https://barko.at/wp-content/uploads/` geladen – dieser Ordner muss am Server bleiben.

## Ablauf
1. Jede Änderung wird automatisch nach **barko.at/vorschau/** hochgeladen (Workflow „Vorschau“).
2. Live geht sie erst, wenn man unter *Actions → Live schalten → Run workflow* „LIVE“ eintippt.

## Einstellungen (Settings → Secrets and variables → Actions)
- Secrets: `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD` (von Hostech)
- Variablen (optional): `FTP_ROOT` – Ordner am Server, in dem `wp-content` liegt (Standard `/httpdocs/`), `FTP_PROTOCOL` – `ftps` (Standard) oder `ftp`
