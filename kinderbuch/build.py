#!/usr/bin/env python3
"""Baut das Kinderbuch „Lotti, Pupsi und die sieben Funkelschlüssel“.

Liest die Textdateien in inhalt/, setzt jede Seite als HTML (20 x 20 cm)
und schreibt buch.html sowie Manuskript.md. render.js macht daraus das PDF.
"""
import html
import pathlib
import re

from svg_lib import ALLE_SYMBOLE, FARBEN, REGENBOGEN, figur, szene_hintergrund, VB

HIER = pathlib.Path(__file__).parent
TITEL = "Lotti, Pupsi und die sieben Funkelschlüssel"
UNTERTITEL = "Eine Reise zu den sieben Geheimnissen der Welt"
SOLL_SEITEN = 144
SAETTIGUNG = {0: .12, 1: .25, 2: .37, 3: .5, 4: .62, 5: .74, 6: .86, 7: .95, 8: 1}
KAPITEL_NAME = {0: "Prolog", 8: "Finale"}
SCHLUESSEL_FARBEN = ["rot", "orange", "gelb", "gruen", "blau", "indigo", "violett"]


# ------------------------------------------------------------------ Einlesen
def lies_seiten():
    seiten = []
    for datei in sorted((HIER / "inhalt").glob("*.txt")):
        akt = None
        for zeile in datei.read_text(encoding="utf-8").splitlines():
            if zeile.startswith("#") and not zeile.startswith("#!"):
                continue
            if zeile.startswith("@seite "):
                akt = {"typ": zeile.split()[1], "figs": [], "laute": [], "zeilen": []}
                seiten.append(akt)
                continue
            if akt is None:
                continue
            if zeile.startswith("@fig "):
                t = zeile.split()
                akt["figs"].append((t[1], float(t[2]), float(t[3]), float(t[4]), t[5:]))
            elif zeile.startswith("@laut "):
                t = zeile.split(maxsplit=5)
                akt["laute"].append((float(t[1]), float(t[2]), float(t[3]), float(t[4]), t[5]))
            elif zeile.startswith("@"):
                k, _, v = zeile[1:].partition(" ")
                akt[k] = v.strip()
            else:
                akt["zeilen"].append(zeile)
    # Kapitel-Kontext durchreichen
    kap = {"nr": None, "farbe": "regenbogen", "titel": ""}
    for s in seiten:
        if s["typ"] == "kapitel":
            kap = {"nr": int(s["nr"]), "farbe": s["farbe"], "titel": s["titel"]}
        if s["typ"] in ("schatzkarte", "urkunde", "erwachsene", "ende"):
            kap = {"nr": None, "farbe": "regenbogen", "titel": ""}
        s["kap"] = dict(kap)
        s["text"] = "\n".join(s["zeilen"]).strip()
    return seiten


# ------------------------------------------------------------------ Hilfen
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r'<span class="laut">\1</span>', t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t


def absaetze(text):
    return "".join(f"<p>{inline(a.replace(chr(10), ' '))}</p>" for a in re.split(r"\n\s*\n", text) if a.strip())


def farbklasse(s):
    return "c-" + s["kap"]["farbe"]


def kapitel_label(kap):
    nr = kap["nr"]
    if nr is None:
        return ""
    vorne = KAPITEL_NAME.get(nr, f"Kapitel {nr}")
    return f"{vorne} · {kap['titel']}"


def mini_svg(name, extra=(), groesse=100, blob=None):
    """Einzelne Figur, zentriert in einem quadratischen SVG."""
    base = name.replace("fips_spiegel", "fips")
    key = "schluessel" if base.startswith("schluessel") else base
    vw, vh = VB[key]
    w = 86 if vw >= vh else 86 * vw / vh
    h = w * vh / vw
    y = 50 + h / 2
    from svg_lib import ZENTRIERT
    if key in ZENTRIERT:
        y = 50
    b = f'<circle cx="50" cy="52" r="46" fill="{blob}"/>' if blob else ""
    return f'<svg viewBox="0 0 100 100" class="mini">{b}{figur(name, 50, y, w, extra, box=100)}</svg>'


def schluessel_reihe(bis, aktuell=None):
    teile = []
    for i, f in enumerate(SCHLUESSEL_FARBEN, start=1):
        if i < bis or (aktuell is None and i <= bis):
            teile.append(f'<span class="sk an">{mini_svg("schluessel", [f])}</span>')
        elif i == aktuell:
            teile.append(f'<span class="sk jetzt">{mini_svg("schluessel", [f])}</span>')
        else:
            teile.append(f'<span class="sk aus">{mini_svg("schluessel", ["grau"])}</span>')
    return f'<div class="schluesselreihe">{"".join(teile)}</div>'


def szene_svg(s, sat=None):
    nr = s["kap"]["nr"]
    if sat is None:
        sat = float(s.get("sat", SAETTIGUNG.get(nr, 1)))
    filt = f' filter="url(#sat{int(round(sat * 100))})"' if sat < 1 else ""
    bg = szene_hintergrund(s.get("szene", "wiese"))
    figs = "".join(figur(n, x, y, w, extra) for n, x, y, w, extra in s["figs"])
    farbe = FARBEN[s["kap"]["farbe"]][0] if s["kap"]["farbe"] != "grau" else "#6b6b78"
    laute = "".join(
        f'<text x="{x * 2}" y="{y * 2}" font-size="{g}" transform="rotate({r} {x * 2} {y * 2})" '
        f'class="szlaut" stroke="{farbe}">{html.escape(t)}</text>' for x, y, g, r, t in s["laute"])
    return f'<svg class="szene" viewBox="0 0 200 200" preserveAspectRatio="xMidYMid slice"><g{filt}>{bg}</g>{figs}{laute}</svg>'


# ------------------------------------------------------------------ Seiten
def seite_text(s):
    deko = s.get("deko", "pupsi").split()
    links = s["nr_seite"] % 2 == 0
    return (f'<div class="kopf">{html.escape(kapitel_label(s["kap"]))}</div>'
            f'<div class="fliess fit">{absaetze(s["text"])}</div>'
            f'<div class="deko {"links" if links else "rechts"}">{mini_svg(deko[0], deko[1:], blob="var(--hell)")}</div>')


def seite_bild(s):
    return f'{szene_svg(s)}<div class="bildtext">{inline(s["text"])}</div>'


def seite_kapitel(s):
    nr = int(s["nr"])
    oben = KAPITEL_NAME.get(nr, f"Kapitel {nr}")
    zahl = {0: "✦", 8: "★"}.get(nr, str(nr))
    n0, _, _, _, e0 = s["figs"][0]
    reihe = schluessel_reihe(nr if nr <= 7 else 8, nr if 1 <= nr <= 7 else None)
    if nr == 0:
        reihe = schluessel_reihe(0)
    return (f'<div class="kap-oben">{oben}</div><div class="kap-zahl">{zahl}</div>'
            f'<h1 class="kap-titel">{html.escape(s["titel"])}</h1>'
            f'<div class="kap-unter">{html.escape(s.get("untertitel", ""))}</div>'
            f'<div class="kap-fig">{mini_svg(n0, e0, blob="rgba(255,255,255,.28)")}</div>{reihe}')


def seite_spruch(s):
    zeilen = "".join(f"<div>{inline(z)}</div>" for z in s["text"].splitlines() if z.strip())
    return (f'<div class="spruch-karte"><div class="spruch-kopf">✨ Zauberspruch zum Mitsprechen ✨</div>'
            f'<h2>{html.escape(s.get("titel", ""))}</h2><div class="spruch-zeilen fit">{zeilen}</div>'
            f'<div class="spruch-tipp">Sprich ihn dreimal: ganz leise, ganz normal – und ganz laut!</div></div>')


def seite_lehre(s):
    teile, geheim = [], ""
    for a in re.split(r"\n\s*\n", s["text"]):
        a = a.strip()
        if a.startswith("!"):
            geheim = f'<div class="geheim"><div class="geheim-kopf">★ Großes Geheimnis für kleine Ohren</div>{inline(a[1:].strip())}</div>'
        elif a:
            teile.append(f"<p>{inline(a)}</p>")
    return (f'<div class="lehre-kopf">{mini_svg("hermes", blob="var(--hell)")}<div><div class="klein">Hermes erklärt</div>'
            f'<h2>Was wir gelernt haben</h2></div></div><div class="fliess fit lehre-text">{"".join(teile)}{geheim}</div>')


def seite_mitmach(s):
    schritte = [z[2:] for z in s["text"].splitlines() if z.startswith("- ")]
    li = "".join(f'<li><span class="num">{i}</span><span>{inline(t)}</span></li>' for i, t in enumerate(schritte, 1))
    return (f'<div class="mitmach-kopf"><span class="mm">Mach mit!</span><h2>{html.escape(s["titel"])}</h2></div>'
            f'<ol class="schritte fit">{li}</ol><div class="deko rechts klein">{mini_svg("fips", blob="var(--hell)")}</div>')


def seite_malen(s):
    return (f'<div class="malen-kopf">✏️ {html.escape(s["titel"])}</div><div class="malrahmen"></div>'
            f'<div class="malen-fig">{mini_svg("pupsi")}</div>')


def seite_titel(s):
    return (f'<svg class="titel-bogen" viewBox="0 0 200 100"><use href="#regenbogen" x="10" y="10" width="180" height="90"/>'
            f'<use href="#wolke_froh" x="-4" y="70" width="52" height="32"/><use href="#wolke_froh" x="152" y="70" width="52" height="32"/></svg>'
            f'<h1 class="titel-h">Lotti, Pupsi<br><span>und die sieben</span><br>Funkelschlüssel</h1>'
            f'<div class="titel-unter">{UNTERTITEL}</div>'
            f'<svg class="vollbild" viewBox="0 0 200 200">{figur("hermes", 14, 91, 16)}{figur("lotti", 33, 92, 17)}'
            f'{figur("pupsi", 60, 92, 32)}{figur("fips", 84, 91, 10)}{figur("fee", 86, 60, 10)}{figur("brummel", 14, 58, 8)}</svg>'
            f'<div class="titel-fuss">Eine lustige Geschichte für Kinder ab 6 Jahren</div>')


def seite_widmung(s):
    zeilen = "".join(f"<div>{inline(z)}</div>" for z in s["text"].splitlines())
    return f'<div class="widmung-text">{mini_svg("herz")}{zeilen}</div>'


def seite_gehoert(s):
    return (f'<h2 class="gehoert">{html.escape(s["titel"])}</h2><div class="namenslinie"></div>'
            f'<div class="malrahmen klein"><span>{html.escape(s["text"])}</span></div>'
            f'<div class="malen-fig">{mini_svg("fee")}</div>')


def seite_vorwort(s):
    return (f'<h2 class="vorwort-titel">{html.escape(s["titel"])}</h2><div class="fliess fit vorwort-text">{absaetze(s["text"])}</div>'
            f'<div class="deko rechts klein">{mini_svg("hermes", blob="var(--hell)")}</div>')


def seite_inhalt(s, alle):
    eintraege = []
    for t in alle:
        if t["typ"] == "kapitel":
            nr = int(t["nr"])
            name = KAPITEL_NAME.get(nr, f"Kapitel {nr}")
            eintraege.append((FARBEN[t["farbe"]][0] if t["farbe"] != "regenbogen" else "url(#)", name, t["titel"], t["nr_seite"], t["farbe"]))
    extra = [(None, "Anhang", "Die sieben Funkelschlüssel", next(t["nr_seite"] for t in alle if t["typ"] == "schatzkarte"), "regenbogen"),
             (None, "Anhang", "Für Erwachsene", next(t["nr_seite"] for t in alle if t["typ"] == "erwachsene"), "regenbogen")]
    zeilen = "".join(
        f'<li class="c-{f}"><span class="punkt"></span><span class="iname">{html.escape(n)}</span>'
        f'<span class="ititel">{html.escape(ti)}</span><span class="ilinie"></span><span class="iseite">{p}</span></li>'
        for _, n, ti, p, f in eintraege + extra)
    return f'<h2 class="inhalt-titel">Was in diesem Buch steht</h2><ul class="inhalt-liste">{zeilen}</ul>'


def seite_figuren(s):
    reihen = []
    for z in s["text"].splitlines():
        if z.startswith(">"):
            fig, name, text = [x.strip() for x in z[1:].split("|")]
            reihen.append(f'<div class="figur-reihe">{mini_svg(fig, blob="var(--hell)")}<div><h3>{html.escape(name)}</h3>'
                          f'<p>{inline(text)}</p></div></div>')
    return f'<h2 class="figuren-titel">{html.escape(s["titel"])}</h2><div class="figuren-liste">{"".join(reihen)}</div>'


def seite_schatzkarte(s):
    reihen = []
    for z in s["text"].splitlines():
        if "|" in z:
            f, satz, ich = [x.strip() for x in z.split("|")]
            reihen.append(f'<div class="schatz c-{f}">{mini_svg("schluessel", [f])}<div><b>{html.escape(satz)}</b>'
                          f'<span>{html.escape(ich)}</span></div></div>')
    return f'<h2 class="schatz-titel">{html.escape(s["titel"])}</h2><div class="schaetze">{"".join(reihen)}</div>'


def seite_urkunde(s):
    return (f'<div class="urkunde-karte"><div class="u-kopf">★ {html.escape(s["titel"])} ★</div>'
            f'<div class="u-linie"></div><div class="u-klein">(dein Name)</div>'
            f'<p>{inline(s["text"])}</p>{schluessel_reihe(8)}'
            f'<div class="u-unterschrift"><div><span></span>Datum</div><div><span></span>Hermes, das weise Hermelin</div></div>'
            f'<div class="u-figs">{mini_svg("pupsi")}{mini_svg("hermes")}{mini_svg("lotti")}</div></div>')


def seite_erwachsene(s):
    text = s["text"]
    if "tabelle" in s:
        tab_zeilen, rest = [], []
        for z in text.splitlines():
            (tab_zeilen if z.count("|") == 3 else rest).append(z)
        kopf = "<tr><th>Prinzip</th><th>Kapitel</th><th>Kernsatz für Kinder</th><th>Übung</th></tr>"
        rows = "".join("<tr>" + "".join(f"<td>{inline(c.strip())}</td>" for c in z.split("|")) + "</tr>" for z in tab_zeilen)
        inhalt = f'<table class="prinzipien">{kopf}{rows}</table>{absaetze(chr(10).join(rest))}'
    elif any(z.startswith("- ") for z in text.splitlines()):
        inhalt = "<ul class='fragen'>" + "".join(f"<li>{inline(z[2:])}</li>" for z in text.splitlines() if z.startswith("- ")) + "</ul>"
    else:
        inhalt = absaetze(text)
    return f'<h2 class="erw-titel">{html.escape(s["titel"])}</h2><div class="fliess fit erw">{inhalt}</div>'


def seite_ende(s):
    teile = re.split(r"\n\s*\n", s["text"])
    affirm = "".join(f"<div>{inline(z)}</div>" for z in teile[-1].splitlines())
    vorn = "".join(f"<p>{inline(a)}</p>" for a in teile[:-1])
    return (f'<svg class="szene" viewBox="0 0 200 200"><g>{szene_hintergrund("sterne")}</g>'
            f'<use href="#mond" x="140" y="12" width="44" height="44"/></svg>'
            f'<div class="ende-text"><h2>{html.escape(s["titel"])}</h2>{vorn}<div class="affirm">{affirm}</div></div>'
            f'<svg class="vollbild" viewBox="0 0 200 200">{figur("pupsi", 22, 97, 26)}{figur("lotti", 44, 97, 12)}'
            f'{figur("fips", 58, 96, 6)}</svg>')


# ------------------------------------------------------------------ Zusammenbau
def defs():
    sats = "".join(f'<filter id="sat{int(round(v * 100))}"><feColorMatrix type="saturate" values="{v}"/></filter>'
                   for v in sorted(set(SAETTIGUNG.values())) if v < 1)
    return (f'<svg width="0" height="0" style="position:absolute"><defs>'
            f'<filter id="grauf"><feColorMatrix type="saturate" values="0.05"/></filter>{sats}</defs>{ALLE_SYMBOLE}</svg>')


def baue():
    seiten = lies_seiten()
    for i, s in enumerate(seiten, start=1):
        s["nr_seite"] = i
    if len(seiten) != SOLL_SEITEN:
        print(f"ACHTUNG: {len(seiten)} Seiten statt {SOLL_SEITEN}")
    render = {
        "text": seite_text, "bild": seite_bild, "kapitel": seite_kapitel, "spruch": seite_spruch, "lehre": seite_lehre,
        "mitmach": seite_mitmach, "malen": seite_malen, "titel": seite_titel, "widmung": seite_widmung,
        "gehoert": seite_gehoert, "vorwort": seite_vorwort, "figuren": seite_figuren, "schatzkarte": seite_schatzkarte,
        "urkunde": seite_urkunde, "erwachsene": seite_erwachsene, "ende": seite_ende,
    }
    teile = []
    for s in seiten:
        if s["typ"] == "inhalt":
            body = seite_inhalt(s, seiten)
        else:
            body = render[s["typ"]](s)
        ohne_nr = s["typ"] in ("titel", "kapitel") or s["nr_seite"] == 1
        nr = "" if ohne_nr else f'<div class="pnr">{s["nr_seite"]}</div>'
        teile.append(f'<section class="page {s["typ"]} {farbklasse(s)}" id="s{s["nr_seite"]}">{body}{nr}</section>')

    css = (HIER / "buch.css").read_text(encoding="utf-8")
    doc = (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{TITEL}</title>'
           f'<meta name="viewport" content="width=device-width, initial-scale=1"><style>{css}</style></head><body>'
           f'{defs()}{"".join(teile)}<script>{FIT_JS}</script></body></html>')
    (HIER / "buch.html").write_text(doc, encoding="utf-8")
    (HIER / "Manuskript.md").write_text(manuskript(seiten), encoding="utf-8")
    print(f"{len(seiten)} Seiten geschrieben.")


FIT_JS = """
document.fonts.ready.then(()=>{
  const angepasst=[];
  document.querySelectorAll('.fit').forEach(el=>{
    let fs=parseFloat(getComputedStyle(el).fontSize); const start=fs;
    while((el.scrollHeight>el.clientHeight+1) && fs>12){fs-=0.5; el.style.fontSize=fs+'px';}
    if(fs!==start) angepasst.push(el.closest('section').id+':'+start+'->'+fs);
  });
  window.__angepasst=angepasst; document.body.dataset.fertig='1';
});
"""


def manuskript(seiten):
    out = [f"# {TITEL}", f"*{UNTERTITEL}*", "", "Ein Bilderbuch für Kinder ab 6 Jahren · 144 Seiten · Format 20 × 20 cm", "",
           "Dieses Manuskript enthält den vollständigen Text jeder Seite sowie für jede Bildseite eine Bildidee "
           "für Illustrator:innen.", ""]
    for s in seiten:
        n, t = s["nr_seite"], s["typ"]
        if t == "kapitel":
            nr = int(s["nr"])
            out += ["", "---", "", f"## {KAPITEL_NAME.get(nr, f'Kapitel {nr}')}: {s['titel']}", f"*{s.get('untertitel', '')}*",
                    f"(Seite {n} · Kapitelfarbe: {s['farbe']})", ""]
            continue
        label = {"text": "", "bild": "Bildseite", "spruch": "Zauberspruch", "lehre": "Hermes erklärt",
                 "mitmach": "Mach mit!", "malen": "Malseite"}.get(t, t.capitalize())
        out.append(f"**Seite {n}**" + (f" – {label}" if label else "") + (f": {s['titel']}" if s.get("titel") else ""))
        out.append("")
        if t == "bild":
            if s.get("idee"):
                out.append(f"> Bildidee: {s['idee']}")
                out.append("")
            out.append(f"*{s['text']}*")
        elif t == "spruch":
            out.append("  \n".join(z for z in s["text"].splitlines() if z.strip()))
        elif t == "inhalt":
            out.append("(Inhaltsverzeichnis)")
        elif t == "titel":
            out.append(f"{TITEL} – {UNTERTITEL}")
        else:
            txt = s["text"].replace("\n> ", "\n- ").lstrip("> ")
            txt = re.sub(r"^! ", "**Großes Geheimnis:** ", txt, flags=re.M)
            out.append(txt)
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    baue()
