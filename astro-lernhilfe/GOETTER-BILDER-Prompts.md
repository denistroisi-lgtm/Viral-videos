# Götterbilder für die Sternenlehre – Prompts (Film-Look)

> **Stand:** Denis hat sich für stilisierte Bilder ohne KI entschieden. Die acht Götter sind jetzt als Marmorbüsten im Stil antiker Statuen gerendert (`assets/goetter/*.png`, erzeugt mit `assets/goetter/bust.glsl` und `render.js`). Die Prompts unten bleiben nur als Option, falls später doch Film-Look-Bilder gewünscht sind – ein Bild mit gleichem Namen ersetzt dann einfach die Büste.

Freigegeben: KI-Bilder, die Denis selbst erzeugt, im Look „Lebendige Götter (Film-Look)“.

## So gehst du vor

1. Erzeuge pro Gott **ein Bild im Hochformat 4:5** (mindestens 1024 × 1280 px).
   Geeignet sind Midjourney, DALL·E / ChatGPT, Adobe Firefly oder Leonardo.
2. Fange mit **Hermes** an. Wenn dir sein Bild gefällt, nutze es als **Stil-Referenz** für alle anderen, damit die acht Bilder wie aus einem Film wirken:
   - Midjourney: `--sref <Link zum Hermes-Bild>`
   - ChatGPT/DALL·E: „im selben Stil, Licht und Bildaufbau wie das vorige Bild“
3. Benenne die Dateien so und lade sie hier hoch:
   `hermes.jpg, merkur.jpg, sonne.jpg, saturn.jpg, mars.jpg, mond.jpg, venus.jpg, jupiter.jpg`
   (PNG oder WebP gehen auch).
4. Den Rest übernehme ich: zuschneiden, komprimieren (ca. 40–70 KB je Bild), einbauen. Die Datei bleibt offline-fähig und per WhatsApp teilbar.

**Wichtig für den Bildaufbau:** Halbfigur, Gesicht mittig im oberen Drittel, Blick zum Betrachter, dunkler Hintergrund. Die Ränder werden in der App weich in den Sternenhimmel ausgeblendet.

Die Prompts sind auf Englisch, weil Bildgeneratoren damit am zuverlässigsten arbeiten.

---

## Gemeinsamer Stil-Block

Dieser Block steht hinter jedem einzelnen Prompt:

```
cinematic film still, hyperrealistic, epic mythological fantasy movie, half-body portrait, centered composition, face in upper third, looking directly at the viewer, powerful divine presence, dramatic rim light in [FARBE], deep cosmic night sky background with subtle stars and nebula, volumetric light, shallow depth of field, 85mm lens, rich detail in skin and fabric, subtle film grain, no text, no logo, no halo, no religious symbols, original character, not resembling any real actor
```

Midjourney zusätzlich: `--ar 4:5 --style raw`

---

## Die acht Prompts

### 1. Hermes Trismegistos (Führer der Reise) – Licht: warmes Gold
```
Hermes Trismegistos, ancient sage-god of wisdom, Egyptian-Greek features, long flowing silver beard, deep knowing eyes, layered robes of white linen with fine gold embroidery, holding a softly glowing emerald tablet, aura of timeless knowledge, + [Stil-Block, FARBE = warm gold]
```

### 2. Merkur – Licht: Türkis
```
Mercury, young swift messenger god, athletic, short dark curly hair, small silver wings at his temples, holding a slender golden caduceus staff with two intertwined serpents, alert intelligent gaze, light travelling cloak in deep teal, + [Stil-Block, FARBE = turquoise]
```

### 3. Sonne (Sol) – Licht: Bernstein und Gold
```
Sol, radiant sun god, youthful and majestic, golden hair, skin glowing with inner sunlight, crown of sharp golden sun rays, intense golden eyes, amber and gold drapery, sunlight bursting behind him, + [Stil-Block, FARBE = amber and gold]
```

### 4. Saturn – Licht: kühles Indigo
```
Saturn, ancient titan god of time and boundaries, old but powerful, long grey beard, stern yet just gaze, hooded dark indigo cloak, holding a silver sickle, faint planetary rings glowing far behind him, + [Stil-Block, FARBE = cold indigo blue]
```

### 5. Mars – Licht: Karminrot
```
Mars, mighty warrior god, strong jaw, short dark beard, bronze Greek helmet with red crest pushed back to reveal his face, battle-worn bronze armor, holding a spear, determined fiery gaze, embers in the air, + [Stil-Block, FARBE = crimson red]
```

### 6. Mond (Luna) – Licht: blasses Silberblau
```
Luna, serene moon goddess, luminous pale skin, long dark flowing hair, silver crescent moon diadem on her brow, translucent silver veil, calm mysterious gaze, soft moonlight mist, + [Stil-Block, FARBE = pale silver-blue]
```

### 7. Venus – Licht: Rosé und Gold
```
Venus, goddess of love and beauty, warm graceful presence, auburn hair braided with pearls, gentle confident gaze, flowing rose-coloured silk, a few roses and myrtle leaves, soft golden glow, + [Stil-Block, FARBE = rose and gold]
```

### 8. Jupiter – Licht: Violett und Gold
```
Jupiter, majestic king of the gods, broad shoulders, thick curly dark beard with grey streaks, golden oak-leaf crown, holding a crackling bolt of lightning, wise commanding gaze, royal violet mantle, storm clouds lit by lightning, + [Stil-Block, FARBE = violet and gold]
```

---

## Hinweise

- Die Attribute folgen der antiken Bildtradition:
  - Merkur: Flügel und Caduceus
  - Saturn: Sichel
  - Mars: Helm und Speer
  - Jupiter: Blitz und Eichenkranz
  - Luna: Mondsichel
  - Sol: Strahlenkrone
  - Hermes: Smaragdtafel

  Jedes Attribut kannst du ändern. Sag einfach, wie du es haben möchtest.
- Bis die Bilder da sind, zeigt die App die gezeichneten Platzhalter-Figuren. Sie werden automatisch ersetzt.
- Bitte keine Bilder verwenden, die bekannten Filmfiguren oder echten Schauspielern ähneln.
