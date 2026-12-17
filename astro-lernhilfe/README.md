# PurpleSync Sternenlehre – Lernspiel

- `dist/PurpleSync-Sternenlehre.html`: die fertige Einzeldatei (offline, per WhatsApp verteilbar)
- `dist/web/` und `dist/PurpleSync-Sternenlehre-Web.zip`: die Web-App (PWA) zum Hochladen
- `src/index.html`: Quelltext mit Platzhaltern für Logo, Schrift und Web-App-Kopf
- `build.py`: baut beides → `python3 build.py`
- `KLAERUNG-Schritt-1.md`, `KONZEPT-v2-Spiel.md`: Abstimmung mit Denis

## Web-App online stellen (z. B. Netlify Drop)

1. https://app.netlify.com/drop öffnen.
2. Den Ordner `dist/web` (oder die entpackte ZIP) in das Feld ziehen.
3. Die Adresse auf dem Handy öffnen:
   - iPhone (Safari): Teilen → „Zum Home-Bildschirm“
   - Android (Chrome): Menü → „App installieren“
4. Danach startet die App wie eine normale App, auch ohne Internet.

Für ein Update einfach den neuen Ordner `dist/web` wieder hochladen; die App holt sich die neue
Version beim nächsten Öffnen mit Internet. Der Spielstand bleibt auf dem jeweiligen Gerät
gespeichert (jede Person für sich, ohne Anmeldung). Hinweis iPhone: Die installierte App hat einen
eigenen Speicher, getrennt vom Spielstand im Safari-Tab.

Stand: Version 0.9, Themenfelder Astrologie, Lichtlehre, Syncrota, Kristall.
