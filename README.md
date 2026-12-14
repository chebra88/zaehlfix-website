# Website zaehlfix.de

Statische Website ohne Baukasten und ohne Plugins: Startseite, Impressum, Datenschutz, Nutzungsbedingungen, AV-Vertrag, Konto löschen.

- Rechtstexte ändern: Datei in `texte/` bearbeiten, dann `python3 build.py` ausführen (nur Python 3 nötig). Das Skript erzeugt die Ordner `impressum/`, `datenschutz/` usw. und bricht ab, wenn noch ein Platzhalter in [eckigen Klammern] steht.
- Startseite: `index.html` direkt bearbeiten. Aussehen: `assets/style.css` (Farben wie in der App, Design „Petrol“).
- Schriften liegen lokal in `assets/fonts/` (SIL Open Font License, siehe OFL.txt). Keine Cookies, kein Tracking, keine fremden Server.
- Die App verlinkt fest auf /impressum, /datenschutz, /nutzungsbedingungen, /avv und /konto-loeschen. Diese Adressen nicht umbenennen.
- `CNAME` enthält die Domain für GitHub Pages.
