# Lotti, Pupsi und die sieben Funkelschlüssel

Ein Bilderbuch mit Cartoon-Illustrationen für Kinder ab 6 Jahren (Vorschulklasse): 144 Seiten, 20 × 20 cm, im PurpleSync-Design.
Sinki, der Zauberschirm aus dem PurpleSync-Logo, erzählt die Geschichte. Die sieben hermetischen Prinzipien werden als sieben
Abenteuer erzählt. Jedes Geheimnis bringt eine Farbe des Regenbogens zurück in den Flüsterwald.

Jede Geschichtsseite hat oben ein großes Cartoon-Bild und darunter den Erzähltext in großer Schrift (19 pt).
Dazu kommen Zaubersprüche, „Sinki flüstert dir“-Seiten, Mitmach-Übungen, Malseiten, eine Urkunde und ein Teil für Erwachsene.

| Datei | Inhalt |
|---|---|
| `Lotti_Pupsi_und_die_sieben_Funkelschluessel.pdf` | Das fertige Buch zum Drucken (144 Seiten) |
| `Manuskript.md` | Der ganze Text Seite für Seite, mit Bildangaben |
| `inhalt/*.txt` | Quelltext der Geschichte. Hier ändern, dann neu bauen |
| `svg_comic.py` | Die Cartoon-Figuren mit Gefühlen, Effekte, Zusatz-Hintergründe |
| `svg_lib.py` | Hintergründe, Tiere und Gegenstände |
| `layout.js` | Passt Texte und Bilder beim Rendern ein |
| `assets/` | PurpleSync-Logo |
| `alt/` | Frühere Fassungen der Texte (v1 und Comic) |

Neu bauen:

```bash
python3 build.py      # schreibt buch.html und Manuskript.md
node render.js        # schreibt das PDF (braucht Playwright/Chromium)
```

Aufbau einer Bilderbuchseite in `inhalt/*.txt`:

```
@seite buch
== wiese sat=0.6            Hintergrund (sat = Farbigkeit 0..1)
fig fips:lacht@30^90*1.2    Figur:Gefühl @x ^y(Fußpunkt) *Größe
prop schluessel@60^50*20 rot
fx burst 80 20 KLING!
--
Erzähltext. **WORT** wird ein Geräuschwort, *Wort* wird betont.
```

Schriften: Andika, Fredoka, Bangers und Comic Neue (SIL Open Font License, siehe `fonts/`).
