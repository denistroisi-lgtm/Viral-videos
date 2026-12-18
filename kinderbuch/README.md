# Lotti, Pupsi und die sieben Funkelschlüssel

Ein Bilderbuch für Kinder ab 6 Jahren (Vorschulklasse): 144 Seiten, 20 × 20 cm.
Die sieben hermetischen Prinzipien werden als sieben Abenteuer erzählt. Jedes Geheimnis bringt
eine Farbe des Regenbogens zurück in den Flüsterwald.

| Datei | Inhalt |
|---|---|
| `Lotti_Pupsi_und_die_sieben_Funkelschluessel.pdf` | Das fertige Buch zum Drucken (144 Seiten) |
| `Manuskript.md` | Der ganze Text Seite für Seite, mit Bildideen für Illustrator:innen |
| `inhalt/*.txt` | Quelltext der Geschichte. Hier ändern, dann neu bauen |
| `svg_lib.py` | Die gezeichneten Figuren und Hintergründe |

Neu bauen:

```bash
python3 build.py      # schreibt buch.html und Manuskript.md
node render.js        # schreibt das PDF (braucht Playwright/Chromium)
```

Schriften: Andika und Fredoka (SIL Open Font License, siehe `fonts/`).
