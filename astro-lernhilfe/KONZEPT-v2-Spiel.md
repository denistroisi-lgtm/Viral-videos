# Konzept v2: Lernspiel „Reise von Alpha bis Omega“ (Vorschlag, Freigabe nötig)

Grundlage: dein Wunsch vom 16.12.2026. Mehr als 7 Level, verschiedene Themenfelder, die ineinandergreifen und auch einzeln wählbar sind (Aufbau ähnlich wie bei 7Mind), eine Reise durch die gesamte Prisca Theologia, Spielprinzip und Leben wie bei „Wario Ware Touched“.

Hinweis: Ich übernehme das **Spielprinzip** (viele blitzschnelle Minispiele, Leben, steigendes Tempo, Boss am Ende). Figuren, Grafik, Musik und Namen von Nintendo übernehme ich **nicht**. Optik und Figuren sind eigene, im PurpleSync-Stil (Lila/Gold, Sternenhimmel).

---

## 1. Aufbau: die Reise (Startseite wie 7Mind)

- **Startseite = Sternenkarte der Reise von α bis Ω.** Jedes Themenfeld ist ein Sternbild bzw. eine Kachel, die man **einzeln antippen** kann.
- **Jedes Themenfeld hat eigene Stufen**, so viele, wie der Stoff hergibt. Damit gibt es insgesamt deutlich mehr als 7 Level.
- **Ineinandergreifen über „Brücken“:** Bestimmte Stufen öffnen Stufen in einem anderen Themenfeld. Beispiele aus deinem vorhandenen Material:
  - Astrologie „Elemente“ ↔ Lichtlehre „Elemente, Qualitäten, Säfte“ ↔ Syncrota „Triplizitäten“
  - Astrologie „Planeten/Chaldäische Reihe“ ↔ Lichtlehre „Heptagramm, Stundenherrscher“
  - Astrologie „Würden“ ↔ Syncrota-Ringe 13–16
- **Empfohlener Weg** (roter Faden α → Ω) **plus freie Wahl** jedes freigeschalteten Themenfelds.

### Themenfelder: Was schon da ist und was du lieferst

| Themenfeld | Quelle | Status |
|---|---|---|
| Astrologie-Grundlagen (Bausteine → Zeichen → Planeten → Würden → Häuser → Aspekte → Lesen) | Auftrag, Abschnitt 5 | **sofort baubar** |
| Lichtlehre / Astro-logia | Foliensatz | **sofort baubar** (mit den Korrekturen aus Schritt 1) |
| Syncrota-Rad (18 Ringe) | Manual + `syncrota.py` | Daten und Erlaubnis fehlen noch |
| Sabian-Symbole & Kristalle | deine Unterlagen | Quelle fehlt |
| Atomic Language (Wort, Zahl, Laut) | deine Unterlagen | Quelle fehlt |
| **Weitere Felder der Prisca Theologia** (z. B. Hermetik/Kybalion, Kabbala/Sefer Jetzira, Zahlenlehre, Alchemie …) | **von dir** | Bitte nenne mir die Felder und die Reihenfolge α → Ω und liefere die Quellen. Ich fülle nichts aus eigenem Wissen. |

---

## 2. Spielprinzip „Blitzspiele“

- Eine Runde besteht aus **vielen Mini-Spielen zu je 3–5 Sekunden**, eins nach dem anderen und immer wechselnd.
- **4 Leben.** Ein verpatztes Mini-Spiel kostet ein Leben, bei 0 Leben ist die Runde vorbei.
- **Alle 5 Spiele wird das Tempo schneller.**
- **Am Ende jeder Stufe kommt ein Boss-Spiel:** länger und mehrere Faktoren zusammen, zum Beispiel ein Horoskop aus Planet, Zeichen, Haus und Würde zusammensetzen.
- **Stufe bestanden = Boss geschafft.** Das ersetzt die 80-%-Regel. Danach wird die nächste Stufe bzw. Brücke freigeschaltet.
- **Sternenstaub** (Punkte) und ein **Rekord** pro Themenfeld.
- **Die Schwierigkeitsstufen A/B/C** aus dem Auftrag stecken im Tempo: Am Anfang kommen Erkennen-Spiele (A), später Ableiten (B), im Boss das Lesen (C).

### Mini-Spiel-Typen (alle per Touch, alle mit Inhalten aus den Quellen)

| # | Mini-Spiel | Beispiel |
|---|---|---|
| 1 | **Tipp-Treffer** | „Tippe das Feuerzeichen!“: 4 Symbole schweben, eins ist richtig |
| 2 | **Fangen** | Zeichen fallen herab, fang nur die Erdzeichen mit der Schale |
| 3 | **Wisch-Sortierer** | Karte nach links = kardinal, nach rechts = fix, nach oben = veränderlich |
| 4 | **Rad drehen** | Dreh den Tierkreis, bis das Exil der Venus oben steht |
| 5 | **Linie ziehen** | Zieh das Trigon von Widder aus über das Rad |
| 6 | **Reihenfolge** | Tippe die Chaldäische Reihe: Saturn → … → Mond |
| 7 | **Paare verbinden** | Planet ↔ Domizil in 5 Sekunden |
| 8 | **Haus-Wurf** | Schnipp die Karte „Partnerschaft“ ins richtige Haus |
| 9 | **Waage** | Mars in Krebs: kippt die Waage auf „stark“ oder auf „geschwächt“? |
| 10 | **Rubbeln** | Rubbel die Aussage frei: wahr oder falsch? |
| 11 | **Sternbild zeichnen** | Verbinde alle Wasserzeichen nacheinander |
| 12 | **Wahr/Falsch-Blitz** | Die Aussage blinkt kurz auf, dann tippst du ✓ oder ✗ |

---

## 3. Was aus dem ersten Auftrag bleibt

- Wissen lesen, Karteikarten mit Karteikasten (3 Fächer), Bibliothek, Export/Import, eine einzige HTML-Datei (offline, per WhatsApp verteilbar), Anrede „du“, PurpleSync-Logo und Torus-Farben.
- Wissen und Karteikarten bleiben **ruhige Modi ohne Leben**. Das Spiel ist der Prüfungs- und Übungsteil.

---

## 4. Vorschlag zum Vorgehen

1. **Spielbarer Prototyp:** Themenfeld „Astrologie-Grundlagen“, Stufen 1–3 (Bausteine, Zeichen, Planeten), etwa 8 Mini-Spiel-Typen und 1 Boss, auf dem Handy testbar. Du gibst mir Rückmeldung zu Gefühl und Tempo.
2. Danach baue ich das ganze Themenfeld Astrologie und die Lichtlehre, mit den Brücken dazwischen.
3. Die weiteren Themenfelder folgen, sobald du die Quellen lieferst.
