#!/usr/bin/env python3
"""Baut das Bilderbuch „Lotti, Pupsi und die sieben Funkelschlüssel“ im PurpleSync-Design.

Liest inhalt/*.txt, setzt 144 Seiten (20 x 20 cm) als HTML und schreibt
buch.html und Manuskript.md. render.js macht daraus das PDF.
"""
import base64
import html
import math
import pathlib
import re

import svg_comic as C
from svg_lib import AMEISE, BAER, BRUMMEL, FARBEN, PROPS, SCHNECKE, VB, figur, szene_hintergrund

HIER = pathlib.Path(__file__).parent
TITEL = "Lotti, Pupsi und die sieben Funkelschlüssel"
UNTERTITEL = "Ein Bilderbuch-Abenteuer zu den sieben Geheimnissen der Welt"
SOLL_SEITEN = 144
SAETTIGUNG = {0: .12, 1: .22, 2: .34, 3: .46, 4: .58, 5: .7, 6: .82, 7: .92, 8: 1}
KAPITEL_NAME = {0: "Prolog", 8: "Finale"}
SCHLUESSEL_FARBEN = ["rot", "orange", "gelb", "gruen", "blau", "indigo", "violett"]
FARBNAMEN = {**{k: v[0] for k, v in FARBEN.items()}, "lila": C.LILA, "gold": C.GOLD_H, "rosa": "#ff9ec7",
             "gelb": "#F6C343", "grau": "#9aa0aa", "weiss": "#ffffff"}
ALT_FIG = {"baer": (80, 90), "schnecke": (70, 46), "brummel": (44, 32), "ameise": (30, 18), "fisch": (56, 36)}
# Kopfposition relativ zur Figur (für Sprechblasen-Spitzen)
KOPF = {"lotti": (.5, .1), "pupsi": (.78, .08), "pupsigrau": (.78, .08), "fips": (.5, .12), "hermes": (.5, .1),
        "fee": (.5, .18), "knurz": (.5, .08), "wolke": (.5, .25), "wolkefroh": (.5, .25), "sinki": (.5, .1),
        "baer": (.5, .1), "schnecke": (.9, .15), "brummel": (.8, .25), "ameise": (.8, .2), "fisch": (.2, .3)}


def farbe(n):
    return FARBNAMEN.get(n, n)


# ------------------------------------------------------------------ Einlesen
def lies_seiten():
    seiten = []
    for datei in sorted((HIER / "inhalt").glob("*.txt")):
        s = None
        for zeile in datei.read_text(encoding="utf-8").splitlines():
            if zeile.startswith("#"):
                continue
            if zeile.startswith("@seite "):
                s = {"typ": zeile.split()[1], "zeilen": [], "panels": [], "_txt": False}
                seiten.append(s)
            elif s is None:
                continue
            elif s["typ"] == "buch" and zeile.strip() == "--":
                s["_txt"] = True
            elif s["typ"] in ("comic", "buch") and not s["_txt"] and zeile.startswith("=="):
                t = zeile[2:].split()
                p = {"bg": t[0] if t else "wiese", "opts": dict(x.split("=") for x in t[1:] if "=" in x), "z": []}
                s["panels"].append(p)
            elif s["typ"] in ("comic", "buch") and not s["_txt"] and s["panels"] and not zeile.startswith("@"):
                if zeile.strip():
                    s["panels"][-1]["z"].append(zeile.strip())
            elif zeile.startswith("@"):
                k, _, v = zeile[1:].partition(" ")
                s[k] = v.strip()
            else:
                s["zeilen"].append(zeile)
    kap = {"nr": None, "farbe": "regenbogen", "titel": ""}
    for s in seiten:
        if s["typ"] == "kapitel":
            kap = {"nr": int(s["nr"]), "farbe": s["farbe"], "titel": s["titel"]}
        if s["typ"] in ("schatzkarte", "urkunde", "erwachsene", "ende"):
            kap = {"nr": None, "farbe": "regenbogen", "titel": ""}
        s["kap"] = dict(kap)
        s["text"] = "\n".join(s["zeilen"]).strip()
    return seiten


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r'<span class="laut">\1</span>', t)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)


def absaetze(text):
    return "".join(f"<p>{inline(a.replace(chr(10), ' '))}</p>" for a in re.split(r"\n\s*\n", text) if a.strip())


# ------------------------------------------------------------------ Figuren
FIG_RE = re.compile(r"^(\w+)(?::(\w+))?(?:@([\d.]+))?(?:\^([\d.]+))?(?:\*([\d.]+))?([<>~]*)$")


def fig_masse(name):
    if name in C.FIGUREN:
        return C.FIGUREN[name][2]
    return ALT_FIG[name]


def fig_use(name, emo, w, h):
    sym = f"{name}_{emo}" if name in C.FIGUREN else name
    return f'<use href="#{sym}" x="0" y="0" width="{w:.2f}" height="{h:.2f}"/>'


def mini(spec, blob=None, rand=8):
    """Einzelne Figur zentriert in einem 100er-Quadrat."""
    name, _, emo = spec.partition(":")
    emo = emo or "froh"
    if name in C.FIGUREN or name in ALT_FIG:
        vw, vh = fig_masse(name)
        s = (100 - 2 * rand) / max(vw, vh)
        w, h = vw * s, vh * s
        inner = f'<g transform="translate({50 - w / 2:.2f} {50 - h / 2 + 2:.2f})">{fig_use(name, emo, w, h)}</g>'
    else:
        vw, vh = VB["schluessel" if name.startswith("schluessel") else name]
        extra = [emo] if emo != "froh" else []
        inner = figur(name, 50, 50 + (100 - 2 * rand) * vh / vw / 2 if vw >= vh else 92, (100 - 2 * rand) if vw >= vh else (84 * vw / vh), extra, box=100)
    b = f'<circle cx="50" cy="52" r="47" fill="{blob}"/>' if blob else ""
    return f'<svg viewBox="0 0 100 100" class="mini">{b}{inner}</svg>'


# ------------------------------------------------------------------ Panels
RAND, LUECKE, UNTEN = 8.0, 3.2, 12.0
LAYOUTS = {
    "1": [(0, 0, 1, 1)], "2h": [(0, 0, 1, .5), (0, .5, 1, .5)], "2v": [(0, 0, .5, 1), (.5, 0, .5, 1)],
    "2a": [(0, 0, 1, .6), (0, .6, 1, .4)], "2b": [(0, 0, 1, .4), (0, .4, 1, .6)],
    "3a": [(0, 0, 1, .46), (0, .46, .5, .54), (.5, .46, .5, .54)],
    "3b": [(0, 0, .5, .54), (.5, 0, .5, .54), (0, .54, 1, .46)],
    "3h": [(0, 0, 1, 1 / 3), (0, 1 / 3, 1, 1 / 3), (0, 2 / 3, 1, 1 / 3)],
    "4": [(0, 0, .5, .5), (.5, 0, .5, .5), (0, .5, .5, .5), (.5, .5, .5, .5)],
}


def panel_boxen(layout):
    bw, bh = 200 - 2 * RAND, 200 - RAND - UNTEN
    boxen = []
    for fx, fy, fw, fh in LAYOUTS[layout]:
        x = RAND + fx * bw + (LUECKE / 2 if fx > 0 else 0)
        y = RAND + fy * bh + (LUECKE / 2 if fy > 0 else 0)
        w = fw * bw - (LUECKE / 2 if fx > 0 else 0) - (LUECKE / 2 if fx + fw < .999 else 0)
        h = fh * bh - (LUECKE / 2 if fy > 0 else 0) - (LUECKE / 2 if fy + fh < .999 else 0)
        boxen.append((x, y, w, h))
    return boxen


def hintergrund(name, sat):
    extra = C.extra_hintergrund(name.replace(":" + name.split(":")[-1], ":" + farbe(name.split(":")[-1])) if ":" in name else name)
    bg = extra if extra is not None else szene_hintergrund(name)
    filt = f' filter="url(#sat{int(round(sat * 100))})"' if sat < .995 and not name.startswith(("burst", "farbe")) else ""
    return f'<g{filt}>{bg}</g>'


def panel_html(p, box, kap, pid, kl="panel"):
    x, y, W, H = box
    nr = kap["nr"]
    sat = float(p["opts"].get("sat", SAETTIGUNG.get(nr, 1) if nr is not None else 1))
    figs, fxs, props, texte, sprecher = [], [], [], [], {}
    unbenannt = []
    # Figuren sammeln
    fig_specs = []
    for z in p["z"]:
        if z.startswith("fig "):
            for tok in z[4:].split():
                m = FIG_RE.match(tok)
                if not m:
                    raise ValueError(f"Figur nicht lesbar: {tok}")
                fig_specs.append(m.groups())
    ohne_x = [f for f in fig_specs if f[2] is None]
    for i, (name, emo, fx_, fy_, sc, flags) in enumerate(fig_specs):
        vw, vh = fig_masse(name)
        h = C.GROESSE.get(name, .5) * H * float(sc or 1)
        w = h * vw / vh
        if w > W * .7:
            w, h = W * .7, W * .7 * vh / vw
        if fx_ is not None:
            cx = float(fx_) / 100 * W
        else:
            k = ohne_x.index((name, emo, fx_, fy_, sc, flags))
            cx = (k + .5) / len(ohne_x) * W
        foot = float(fy_) / 100 * H if fy_ else (.6 * H if "~" in flags else C.SCHWEBT.get(name, .985) * H)
        flip = "<" in flags or (name in C.SEITLICH and cx > W * .55 and ">" not in flags)
        emo = emo or "froh"
        ax, ay = KOPF.get(name, (.5, .1))
        if flip:
            ax = 1 - ax
        use = fig_use(name, emo, w, h)
        sx = -1 if flip else 1
        inner = f'<g transform="translate({cx:.2f} {foot - h:.2f}) scale({sx} 1) translate({-w / 2:.2f} 0)">{use}</g>'
        if "~" in flags:
            inner += (f'<g transform="translate({cx:.2f} {foot:.2f}) scale({sx} -1) translate({-w / 2:.2f} {-h:.2f})" opacity=".38">'
                      f'{use}</g>')
        hx, hy = cx - w / 2 + ax * w, foot - h + ay * h
        figs.append(f'<g class="fig" data-name="{name}" data-fx="{cx:.2f}" data-fy="{foot:.2f}" data-hx="{hx:.2f}" '
                    f'data-hy="{hy:.2f}">{inner}</g>')
        sprecher.setdefault(name, (hx, hy, foot, h))
    for z in p["z"]:
        if z.startswith("prop "):
            t = z[5:].split()
            m = re.match(r"^(\w+)(?:@([\d.]+))?(?:\^([\d.]+))?(?:\*([\d.]+))?(<?)$", t[0])
            n, px, py, pw, fl = m.groups()
            vw, vh = VB.get(n, (60, 24) if n == "seerose" else (80, 40))
            ww = float(pw or 30) / 100 * W
            hh = ww * vh / vw
            cx = float(px or 50) / 100 * W
            foot = float(py or 98) / 100 * H
            col = f' color="{farbe(t[1])}"' if len(t) > 1 else ""
            sx = -1 if fl else 1
            props.append(f'<g transform="translate({cx:.2f} {foot - hh:.2f}) scale({sx} 1)"><use href="#{n}" x="{-ww / 2:.2f}" y="0" width="{ww:.2f}" height="{hh:.2f}"{col}/></g>')
        elif z.startswith("fx "):
            t = z[3:].split()
            art = t[0]
            if art == "burst":
                bx, by = float(t[1]) / 100 * W, float(t[2]) / 100 * H
                rest = t[3:]
                col = C.GOLD_H
                if rest and (rest[-1].startswith("#") or rest[-1] in FARBNAMEN):
                    col = farbe(rest.pop())
                txt = " ".join(rest)
                m = min(W, H)
                rx = min(W * .44, max(m * .2, len(txt) * m * .036 + m * .08))
                ry = min(H * .2, rx * .6, m * .2)
                bx = min(max(bx, rx * .9), W - rx * .9)
                by = min(max(by, ry * .9), H - ry * .9)
                fxs.append(C.starburst(bx, by, rx, ry, html.escape(txt), col, seed=len(txt) + int(bx)))
            elif art == "speed":
                fxs.insert(0, C.speedlines(W, H))
            elif art == "regen":
                fxs.append(C.regen(W, H, seed=int(W)))
            elif art == "glow":
                fxs.insert(0, C.glow(float(t[1]) / 100 * W, float(t[2]) / 100 * H, float(t[3]) / 100 * W, farbe(t[4])))
            elif art == "funken":
                ww = float(t[3]) / 100 * W
                fxs.append(f'<use href="#funkeln" x="{float(t[1]) / 100 * W - ww / 2:.2f}" y="{float(t[2]) / 100 * H - ww / 2:.2f}" '
                           f'width="{ww:.2f}" height="{ww:.2f}" color="{farbe(t[4])}"/>')
            elif art == "herzen":
                fxs.append(C.herzen(float(t[1]) / 100 * W, float(t[2]) / 100 * H, float(t[3]) / 100 * W))
            elif art == "zzz":
                fxs.append(C.zzz(float(t[1]) / 100 * W, float(t[2]) / 100 * H, float(t[3]) / 100 * H))
            elif art == "noten":
                ww = float(t[3]) / 100 * W
                fxs.append(f'<use href="#noten" x="{float(t[1]) / 100 * W - ww / 2:.2f}" y="{float(t[2]) / 100 * H - ww * .42:.2f}" width="{ww:.2f}" height="{ww * .83:.2f}"/>')
            elif art == "pups":
                ww = float(t[3]) / 100 * W
                col = "#9aa0a8" if t[4] == "grau" else farbe(t[4])
                fxs.append(f'<use href="#pupswolke" x="{float(t[1]) / 100 * W - ww / 2:.2f}" y="{float(t[2]) / 100 * H - ww * .4:.2f}" width="{ww:.2f}" height="{ww * .8:.2f}" color="{col}"/>')
            elif art == "laut":
                lx, ly, gr, rot = (float(v) for v in t[1:5])
                txt = html.escape(" ".join(t[5:]))
                fs = gr / 100 * H * 1.4
                fxs.append(f'<text x="{lx / 100 * W:.1f}" y="{ly / 100 * H:.1f}" font-size="{fs:.1f}" class="szlaut" '
                           f'transform="rotate({rot} {lx / 100 * W:.1f} {ly / 100 * H:.1f})">{txt}</text>')
        elif z.startswith(("erz ", "erzu ")):
            art, _, txt = z.partition(" ")
            texte.append(f'<div class="erz{" unten" if art == "erzu" else ""}"><span class="schirmchen"></span>{inline(txt)}</div>')
        elif re.match(r"^(sag|ruf|denk|fluester) ", z):
            art, _, rest = z.partition(" ")
            wer, _, txt = rest.partition(":")
            wer = wer.strip()
            if wer not in sprecher:
                unbenannt.append(wer)
            sx_, sy_, foot, hh = sprecher.get(wer, (W / 2, H * .7, H, 0))
            texte.append(f'<div class="blase {art}" data-sx="{sx_:.2f}" data-sy="{sy_:.2f}" data-wer="{wer}">{inline(txt.strip())}</div>')
    fokus = {"oben": "YMin", "mitte": "YMid"}.get(p["opts"].get("fokus"), "YMax")
    svg_bg = (f'<svg class="pbg" viewBox="0 0 200 200" preserveAspectRatio="xMid{fokus} slice">{hintergrund(p["bg"], sat)}'
              f'<rect width="200" height="200" fill="url(#rasterpunkte)"/></svg>')
    svg_ov = (f'<svg class="pov" viewBox="0 0 {W:.2f} {H:.2f}">{"".join(f for f in fxs if "speed" in f or "radialGradient" in f)}'
              f'{"".join(props)}{"".join(figs)}{"".join(f for f in fxs if not ("radialGradient" in f))}</svg>')
    return (f'<div class="{kl}" id="{pid}" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{W:.2f}mm;height:{H:.2f}mm" '
            f'data-w="{W:.2f}" data-h="{H:.2f}">{svg_bg}{svg_ov}<svg class="tails" viewBox="0 0 {W:.2f} {H:.2f}"></svg>'
            f'{"".join(texte)}</div>'), unbenannt


# ------------------------------------------------------------------ Seitentypen
def seite_comic(s):
    boxen = panel_boxen(s.get("layout", "3a"))
    if len(boxen) != len(s["panels"]):
        raise ValueError(f"Seite {s['nr_seite']}: Layout {s.get('layout')} hat {len(boxen)} Felder, aber {len(s['panels'])} Panels")
    teile = []
    for i, (p, b) in enumerate(zip(s["panels"], boxen)):
        h, fehl = panel_html(p, b, s["kap"], f"s{s['nr_seite']}p{i}")
        if fehl:
            print(f"Hinweis S.{s['nr_seite']}: Sprecher ohne Figur im Panel: {fehl}")
        teile.append(h)
    return "".join(teile)


def seite_buch(s):
    absz = [a.strip().replace("\n", " ") for a in re.split(r"\n\s*\n", s["text"]) if a.strip()]
    zeilen = sum(math.ceil(len(re.sub(r"\*", "", a)) / 52) for a in absz)
    text_h = zeilen * 6.7 * 1.42 + max(0, len(absz) - 1) * 3.2
    H = max(78, min(134, 200 - 15 - 9 - text_h))
    bild, _ = panel_html(s["panels"][0], (0, 0, 200, H), s["kap"], f"s{s['nr_seite']}p0", "illu")
    welle = (f'<svg class="welle" viewBox="0 0 200 10" preserveAspectRatio="none" style="top:{H - 6:.2f}mm">'
             f'<path d="M0 6 Q25 0 50 5 T100 5 T150 5 T200 4 V10 H0Z" fill="#fffdf9"/>'
             f'<path d="M0 6 Q25 0 50 5 T100 5 T150 5 T200 4" fill="none" stroke="var(--gold)" stroke-width=".9"/></svg>')
    txt = "".join(f"<p>{inline(a)}</p>" for a in absz)
    return f'{bild}{welle}<div class="buchtext fit" style="top:{H + 5:.2f}mm">{txt}</div>'


def schluessel_reihe(bis, aktuell=None):
    out = []
    for i, f in enumerate(SCHLUESSEL_FARBEN, start=1):
        if i < bis or (aktuell is None and i <= bis):
            out.append(f'<span class="sk an">{mini("schluessel:" + f, rand=6)}</span>')
        elif i == aktuell:
            out.append(f'<span class="sk jetzt">{mini("schluessel:" + f, rand=6)}</span>')
        else:
            out.append(f'<span class="sk aus">{mini("schluessel:grau", rand=6)}</span>')
    return f'<div class="schluesselreihe">{"".join(out)}</div>'


def seite_kapitel(s):
    nr = int(s["nr"])
    oben = KAPITEL_NAME.get(nr, f"Kapitel {nr}")
    tag = {0: "Die Nacht davor", 8: "Der Tag des Regenbogenfestes"}.get(nr, f"Tag {nr} von 7")
    zahl = {0: "✦", 8: "★"}.get(nr, str(nr))
    kf = FARBEN[s["farbe"]][0] if s["farbe"] not in ("grau", "regenbogen") else ("#9aa0aa" if s["farbe"] == "grau" else C.GOLD_H)
    reihe = schluessel_reihe(0) if nr == 0 else schluessel_reihe(8) if nr == 8 else schluessel_reihe(nr, nr)
    return (f'<svg class="sternenhimmel" viewBox="0 0 200 200" preserveAspectRatio="none">{C_STERNE}</svg>'
            f'<div class="kap-oben">{oben} · {tag}</div><div class="kap-zahl" style="--kf:{kf}">{zahl}</div>'
            f'<h1 class="kap-titel">{html.escape(s["titel"])}</h1><div class="kap-unter">{html.escape(s.get("untertitel", ""))}</div>'
            f'<div class="kap-fig">{mini(s.get("fig", "sinki:froh"), blob="rgba(255,255,255,.12)", rand=4)}</div>{reihe}')


def seite_spruch(s):
    zl = [z for z in s["text"].splitlines() if z.strip()]
    zeilen = "".join(f"<div>{inline(z)}</div>" for z in zl)
    gr = 20 if len(zl) <= 8 else 17.5 if len(zl) <= 10 else 16
    return (f'<div class="spruch-karte"><div class="spruch-kopf">✨ Zauberspruch zum Mitsprechen ✨</div>'
            f'<h2>{html.escape(s.get("titel", ""))}</h2><div class="spruch-zeilen" style="font-size:{gr}pt">{zeilen}</div>'
            f'<div class="spruch-tipp">Sprich ihn dreimal: ganz leise, ganz normal – und ganz laut!</div></div>'
            f'<div class="spruch-fig">{mini("sinki:lacht")}</div>')


def seite_lehre(s):
    teile, geheim = [], ""
    for a in re.split(r"\n\s*\n", s["text"]):
        a = a.strip()
        if a.startswith("!"):
            geheim = f'<div class="geheim"><div class="geheim-kopf">★ Großes Geheimnis für kleine Ohren</div>{inline(a[1:].strip())}</div>'
        elif a:
            teile.append(f"<p>{inline(a)}</p>")
    return (f'<div class="lehre-kopf">{mini("sinki:verschmitzt", blob="var(--hell)")}<div><div class="klein">Sinki flüstert dir</div>'
            f'<h2>{html.escape(s.get("titel", "Das Geheimnis"))}</h2></div></div><div class="fliess fit lehre-text">{"".join(teile)}{geheim}</div>')


def seite_mitmach(s):
    schritte = [z[2:] for z in s["text"].splitlines() if z.startswith("- ")]
    li = "".join(f'<li><span class="num">{i}</span><span>{inline(t)}</span></li>' for i, t in enumerate(schritte, 1))
    return (f'<div class="mitmach-kopf"><span class="mm">Mach mit!</span><h2>{html.escape(s["titel"])}</h2></div>'
            f'<ol class="schritte fit">{li}</ol><div class="deko-ecke">{mini(s.get("fig", "fips:jubel"))}</div>')


def seite_malen(s):
    return (f'<div class="malen-kopf">✏️ {html.escape(s["titel"])}</div><div class="malrahmen"></div>'
            f'<div class="malen-fig">{mini(s.get("fig", "pupsi:lacht"))}</div>')


def logo_img(kl="logo"):
    return f'<img class="{kl}" src="{LOGO_QUER}" alt="PurpleSync">'


def seite_titel(s):
    figs = (f'<g transform="translate(14 118)">{fig_use("hermes", "froh", 26, 34)}</g>'
            f'<g transform="translate(40 104)">{fig_use("lotti", "jubel", 32, 48)}</g>'
            f'<g transform="translate(74 112)">{fig_use("pupsi", "lacht", 52, 44)}</g>'
            f'<g transform="translate(128 122)">{fig_use("fips", "verschmitzt", 20, 31)}</g>'
            f'<g transform="translate(150 96)">{fig_use("sinki", "lacht", 34, 38)}</g>'
            f'<g transform="translate(150 54)">{fig_use("fee", "froh", 18, 20)}</g>')
    return (f'<svg class="vollbild" viewBox="0 0 200 200">{C.burst_bg("#efe6ff", "#ffffff")}'
            f'<use href="#regenbogen" x="20" y="16" width="160" height="80"/>'
            f'<path d="M0 162 Q100 140 200 162 V200 H0Z" fill="#9bd46f" stroke="{C.INK}" stroke-width="1.2"/>{figs}</svg>'
            f'<h1 class="titel-h">Lotti, Pupsi<br><span>und die sieben</span><br>Funkelschlüssel</h1>'
            f'<div class="titel-unter">{UNTERTITEL}</div><div class="titel-logo">{logo_img()}</div>')


def seite_widmung(s):
    zeilen = "".join(f"<div>{inline(z)}</div>" for z in s["text"].splitlines())
    return (f'<div class="widmung-text">{mini("herz")}{zeilen}</div>'
            f'<div class="impressum">{logo_img("logo-klein")}<div>Ein Bilderbuch aus der Welt von PurpleSync</div></div>')


def seite_gehoert(s):
    return (f'<h2 class="gehoert">{html.escape(s["titel"])}</h2><div class="namenslinie"></div>'
            f'<div class="malrahmen klein"><span>{html.escape(s["text"])}</span></div><div class="malen-fig">{mini("fee:lacht")}</div>')


def seite_vorwort(s):
    return (f'<h2 class="seitentitel">{html.escape(s["titel"])}</h2><div class="fliess fit vorwort-text">{absaetze(s["text"])}</div>'
            f'<div class="deko-ecke">{mini("hermes:froh", blob="var(--hell)")}</div>')


def seite_inhalt(s, alle):
    e = []
    for t in alle:
        if t["typ"] == "kapitel":
            nr = int(t["nr"])
            e.append((t["farbe"], KAPITEL_NAME.get(nr, f"Kapitel {nr}"), t["titel"], t["nr_seite"]))
    e.append(("regenbogen", "Anhang", "Die sieben Funkelschlüssel", next((t["nr_seite"] for t in alle if t["typ"] == "schatzkarte"), "?")))
    e.append(("regenbogen", "Anhang", "Für Erwachsene", next((t["nr_seite"] for t in alle if t["typ"] == "erwachsene"), "?")))
    li = "".join(f'<li class="c-{f}"><span class="punkt"></span><span class="iname">{html.escape(n)}</span>'
                 f'<span class="ititel">{html.escape(ti)}</span><span class="ilinie"></span><span class="iseite">{p}</span></li>'
                 for f, n, ti, p in e)
    return f'<h2 class="seitentitel">Was in diesem Buch steht</h2><ul class="inhalt-liste">{li}</ul>'


def seite_figuren(s):
    reihen = []
    for z in s["text"].splitlines():
        if z.startswith(">"):
            fig, name, text = [x.strip() for x in z[1:].split("|")]
            reihen.append(f'<div class="figur-reihe">{mini(fig, blob="var(--hell)", rand=4)}<div><h3>{html.escape(name)}</h3><p>{inline(text)}</p></div></div>')
    return f'<h2 class="seitentitel">{html.escape(s["titel"])}</h2><div class="figuren-liste">{"".join(reihen)}</div>'


def seite_schatzkarte(s):
    reihen = []
    for z in s["text"].splitlines():
        if "|" in z:
            f, satz, ich = [x.strip() for x in z.split("|")]
            reihen.append(f'<div class="schatz c-{f}">{mini("schluessel:" + f, rand=4)}<div><b>{html.escape(satz)}</b><span>{html.escape(ich)}</span></div></div>')
    return f'<h2 class="seitentitel">{html.escape(s["titel"])}</h2><div class="schaetze">{"".join(reihen)}</div>'


def seite_urkunde(s):
    return (f'<div class="urkunde-karte"><div class="u-kopf">★ {html.escape(s["titel"])} ★</div><div class="u-linie"></div>'
            f'<div class="u-klein">(dein Name)</div><p>{inline(s["text"])}</p>{schluessel_reihe(8)}'
            f'<div class="u-unterschrift"><div><span></span>Datum</div><div><span></span>Sinki, der Zauberschirm</div></div>'
            f'<div class="u-figs">{mini("pupsi:lacht")}{mini("sinki:lacht")}{mini("lotti:jubel")}{mini("fips:jubel")}</div></div>')


def seite_erwachsene(s):
    text = s["text"]
    if "tabelle" in s:
        tz, rest = [], []
        for z in text.splitlines():
            (tz if z.count("|") == 3 else rest).append(z)
        kopf = "<tr><th>Prinzip</th><th>Kapitel</th><th>Kernsatz für Kinder</th><th>Übung</th></tr>"
        rows = "".join("<tr>" + "".join(f"<td>{inline(c.strip())}</td>" for c in z.split("|")) + "</tr>" for z in tz)
        inhalt = f'<table class="prinzipien">{kopf}{rows}</table>{absaetze(chr(10).join(rest))}'
    elif any(z.startswith("- ") for z in text.splitlines()):
        inhalt = "<ul class='fragen'>" + "".join(f"<li>{inline(z[2:])}</li>" for z in text.splitlines() if z.startswith("- ")) + "</ul>"
    else:
        inhalt = absaetze(text)
    return f'<h2 class="seitentitel">{html.escape(s["titel"])}</h2><div class="fliess fit erw">{inhalt}</div>'


def seite_ende(s):
    teile = re.split(r"\n\s*\n", s["text"])
    affirm = "".join(f"<div>{inline(z)}</div>" for z in teile[-1].splitlines())
    vorn = "".join(f"<p>{inline(a)}</p>" for a in teile[:-1])
    figs = (f'<g transform="translate(118 112)">{fig_use("sinki", "lacht", 46, 52)}</g>'
            f'<g transform="translate(112 150)">{fig_use("pupsi", "schlaeft", 40, 34)}</g>'
            f'<g transform="translate(148 142)">{fig_use("lotti", "schlaeft", 24, 36)}</g>'
            f'<g transform="translate(170 154)">{fig_use("fips", "schlaeft", 15, 23)}</g>')
    return (f'<svg class="vollbild" viewBox="0 0 200 200">{szene_hintergrund("sterne")}'
            f'<use href="#mond" x="150" y="10" width="40" height="40"/>{figs}{C.zzz(176, 140, 8)}</svg>'
            f'<div class="ende-text"><h2>{html.escape(s["titel"])}</h2>{vorn}<div class="affirm">{affirm}</div></div>'
            f'<div class="ende-logo">{logo_img()}</div>')


# ------------------------------------------------------------------ Zusammenbau
C_STERNE = "".join(f'<circle cx="{(i * 37) % 200}" cy="{(i * 61) % 200}" r="{.4 + (i % 4) * .35}" fill="#fff" opacity="{.25 + (i % 3) * .2}"/>' for i in range(90))
LOGO_QUER = "data:image/png;base64," + base64.b64encode((HIER / "assets/purplesync_logo_quer.png").read_bytes()).decode()


def defs():
    sats = "".join(f'<filter id="sat{int(round(v * 100))}"><feColorMatrix type="saturate" values="{v}"/></filter>'
                   for v in sorted(set(list(SAETTIGUNG.values()) + [.1, .12, .15, .2, .3, .4, .5, .6, .7, .8, .9])) if v < 1)
    raster = ('<pattern id="rasterpunkte" width="3.2" height="3.2" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">'
              f'<circle cx="1.6" cy="1.6" r=".55" fill="{C.INK}" opacity=".07"/></pattern>')
    return (f'<svg width="0" height="0" style="position:absolute"><defs><filter id="grauf"><feColorMatrix type="saturate" values="0.06"/>'
            f'</filter>{sats}{raster}</defs>{C.figuren_symbole()}{PROPS}{C.EXTRA_PROPS}{BAER}{SCHNECKE}{AMEISE}{BRUMMEL}</svg>')


def baue():
    seiten = lies_seiten()
    for i, s in enumerate(seiten, start=1):
        s["nr_seite"] = i
    if len(seiten) != SOLL_SEITEN:
        print(f"ACHTUNG: {len(seiten)} Seiten statt {SOLL_SEITEN}")
    render = {"comic": seite_comic, "buch": seite_buch, "kapitel": seite_kapitel, "spruch": seite_spruch, "lehre": seite_lehre,
              "mitmach": seite_mitmach, "malen": seite_malen, "titel": seite_titel, "widmung": seite_widmung,
              "gehoert": seite_gehoert, "vorwort": seite_vorwort, "figuren": seite_figuren,
              "schatzkarte": seite_schatzkarte, "urkunde": seite_urkunde, "erwachsene": seite_erwachsene, "ende": seite_ende}
    teile = []
    for s in seiten:
        body = seite_inhalt(s, seiten) if s["typ"] == "inhalt" else render[s["typ"]](s)
        nr = "" if s["typ"] in ("titel", "kapitel") else f'<div class="pnr">{s["nr_seite"]}</div>'
        teile.append(f'<section class="page t-{s["typ"]} c-{s["kap"]["farbe"]}" id="s{s["nr_seite"]}">{body}{nr}</section>')
    css = (HIER / "buch.css").read_text(encoding="utf-8")
    js = (HIER / "layout.js").read_text(encoding="utf-8")
    doc = (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{TITEL}</title>'
           f'<meta name="viewport" content="width=device-width, initial-scale=1"><style>{css}</style></head><body>'
           f'{defs()}{"".join(teile)}<script>{js}</script></body></html>')
    (HIER / "buch.html").write_text(doc, encoding="utf-8")
    (HIER / "Manuskript.md").write_text(manuskript(seiten), encoding="utf-8")
    print(f"{len(seiten)} Seiten geschrieben.")


def manuskript(seiten):
    out = [f"# {TITEL}", f"*{UNTERTITEL}*", "", "Bilderbuch mit Cartoon-Illustrationen für Kinder ab 6 Jahren · 144 Seiten · 20 × 20 cm · Design: PurpleSync", ""]
    for s in seiten:
        n, t = s["nr_seite"], s["typ"]
        if t == "kapitel":
            nr = int(s["nr"])
            out += ["", "---", "", f"## {KAPITEL_NAME.get(nr, f'Kapitel {nr}')}: {s['titel']}", f"*{s.get('untertitel', '')}*", ""]
            continue
        if t == "comic":
            out.append(f"**Seite {n}** – Comic ({len(s['panels'])} Bilder)")
            for i, p in enumerate(s["panels"], 1):
                figs = [tok.split("@")[0].split("^")[0] for z in p["z"] if z.startswith("fig ") for tok in z[4:].split()]
                out.append(f"- *Bild {i}* ({p['bg']}; {', '.join(figs) or 'ohne Figuren'})")
                for z in p["z"]:
                    if z.startswith(("erz ", "erzu ")):
                        out.append(f"  - Erzähler: {z.split(' ', 1)[1]}")
                    elif re.match(r"^(sag|ruf|denk|fluester) ", z):
                        art, _, rest = z.partition(" ")
                        wer, _, txt = rest.partition(":")
                        verb = {"sag": "sagt", "ruf": "ruft", "denk": "denkt", "fluester": "flüstert"}[art]
                        out.append(f"  - {wer.strip().replace('pupsigrau', 'pupsi').capitalize()} {verb}: „{txt.strip()}“")
                    elif z.startswith("fx burst"):
                        out.append(f"  - Geräusch: {' '.join(w for w in z.split()[4:] if not w.startswith('#'))}")
            out.append("")
            continue
        if t == "buch":
            p = s["panels"][0]
            figs = [z[4:].split("@")[0].split(":")[0] for z in p["z"] if z.startswith("fig ")]
            out.append(f"**Seite {n}** · *Bild: {p['bg']}; {', '.join(dict.fromkeys(figs)) or 'ohne Figuren'}*")
            out.append("")
            out.append(s["text"].strip())
            out.append("")
            continue
        label = {"spruch": "Zauberspruch", "lehre": "Sinki flüstert dir", "mitmach": "Mach mit!", "malen": "Malseite"}.get(t, t.capitalize())
        out.append(f"**Seite {n}** – {label}" + (f": {s['titel']}" if s.get("titel") else ""))
        out.append("")
        if t == "spruch":
            out.append("  \n".join(z for z in s["text"].splitlines() if z.strip()))
        elif t not in ("inhalt", "titel"):
            out.append(re.sub(r"^! ", "**Großes Geheimnis:** ", s["text"].replace("\n> ", "\n- ").lstrip("> "), flags=re.M))
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    baue()
