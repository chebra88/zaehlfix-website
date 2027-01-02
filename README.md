# Website zaehlfix.de

Statische Website ohne Baukasten und ohne Plugins: Startseite, Impressum, Datenschutz, Nutzungsbedingungen, AV-Vertrag, Konto löschen.

- Rechtstexte ändern: Datei in `texte/` bearbeiten, dann `python3 build.py` ausführen (nur Python 3 nötig). Das Skript erzeugt die Ordner `impressum/`, `datenschutz/` usw. und bricht ab, wenn noch ein Platzhalter in [eckigen Klammern] steht.
- Startseite: `index.html` direkt bearbeiten. Aussehen: `assets/style.css` (Farben wie in der App, Design „Petrol“).
- Schriften liegen lokal in `assets/fonts/` (SIL Open Font License, siehe OFL.txt). Keine Cookies, kein Tracking, keine fremden Server.
- Die App verlinkt fest auf /impressum, /datenschutz, /nutzungsbedingungen, /avv und /konto-loeschen. Diese Adressen nicht umbenennen.
- `CNAME` enthält die Domain für GitHub Pages.
- `einladung/`: Seite hinter dem Einladungs-Link aus der App (`/einladung/?code=…`). Zeigt den Code mit „Code kopieren“, die Store-Knöpfe und „In der App öffnen“. Die Store-Links stehen oben im Skript der Seite (`STORE`); solange sie leer sind, erscheint ein Hinweis (iPhone „in Kürze“, Android „Im Browser weitermachen“, führt zu app.zaehlfix.de). Die App verlinkt fest auf diese Adresse, nicht umbenennen.
