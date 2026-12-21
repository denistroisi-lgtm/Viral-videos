"""Comic-Figuren mit Gesichtsausdrücken, Effekte und Hintergründe im PurpleSync-Stil."""
import math
import random

INK = "#1d1430"
LILA, LILA_H, LILA_D = "#7b62ad", "#9a85cc", "#4f3d82"
GOLD, GOLD_H = "#c9a227", "#e8c75a"
NACHT, HELL = "#2b2150", "#f3eefc"
HAUT, HAUT_S = "#ffdcc6", "#f3b99c"

EMOS = ["froh", "lacht", "jubel", "traurig", "staunt", "angst", "wuetend", "verschmitzt", "schlaeft", "stolz"]


def _s(w=2.6):
    return f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def _sym(id_, vb, body):
    return f'<symbol id="{id_}" viewBox="{vb}" overflow="visible">{body}</symbol>'


# ------------------------------------------------------------------ Gesichter
def gesicht(emo, augen, r, mund, wangen=None, seite=False):
    """Augen, Brauen und Mund für einen Gesichtsausdruck."""
    o = []
    mx, my, mw = mund
    lw = max(1.4, r * 0.42)
    for i, (x, y) in enumerate(augen):
        if emo in ("lacht", "jubel", "stolz"):
            o.append(f'<path d="M{x - r} {y + r * .35} Q{x} {y - r * 1.15} {x + r} {y + r * .35}" fill="none" {_s(lw * 1.25)}/>')
        elif emo == "schlaeft":
            o.append(f'<path d="M{x - r} {y} Q{x} {y + r * .9} {x + r} {y}" fill="none" {_s(lw * 1.1)}/>')
        elif emo == "verschmitzt" and i == (0 if not seite else 0) and len(augen) > 1:
            o.append(f'<path d="M{x - r} {y + r * .2} Q{x} {y - r * .7} {x + r} {y + r * .2}" fill="none" {_s(lw * 1.2)}/>')
        elif emo in ("staunt", "angst"):
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.05}" ry="{r * 1.3}" fill="#fff" {_s(lw * .8)}/>')
            pr = r * (.42 if emo == "staunt" else .32)
            o.append(f'<circle cx="{x}" cy="{y + r * .15}" r="{pr}" fill="{INK}"/>')
        else:
            ry = r * (.85 if emo == "wuetend" else 1.12)
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r * .78}" ry="{ry}" fill="{INK}"/>')
            o.append(f'<circle cx="{x + r * .25}" cy="{y - r * .42}" r="{r * .34}" fill="#fff"/>')
            o.append(f'<circle cx="{x - r * .25}" cy="{y + r * .45}" r="{r * .15}" fill="#fff"/>')
        # Brauen
        innen = 1 if (len(augen) > 1 and i == 0) else -1
        if seite:
            innen = -1
        by = y - r * 1.75
        if emo == "wuetend":
            o.append(f'<path d="M{x - r * 1.1 * innen} {by - r * .2} L{x + r * 1.0 * innen} {by + r * .55}" {_s(lw * 1.2)}/>')
        elif emo in ("traurig", "angst"):
            o.append(f'<path d="M{x - r * 1.1 * innen} {by + r * .5} L{x + r * .9 * innen} {by - r * .1}" {_s(lw)}/>')
        elif emo == "staunt":
            o.append(f'<path d="M{x - r} {by - r * .2} Q{x} {by - r * .9} {x + r} {by - r * .2}" fill="none" {_s(lw)}/>')
    # Mund
    w = mw
    if emo in ("froh", "stolz"):
        o.append(f'<path d="M{mx - w / 2} {my} Q{mx} {my + w * .55} {mx + w / 2} {my}" fill="none" {_s(lw * 1.1)}/>')
    elif emo in ("lacht", "jubel"):
        o.append(f'<path d="M{mx - w / 2} {my - w * .1} Q{mx} {my + w * .95} {mx + w / 2} {my - w * .1} Z" fill="#8b2b3d" {_s(lw)}/>')
        o.append(f'<path d="M{mx - w * .22} {my + w * .38} Q{mx} {my + w * .2} {mx + w * .22} {my + w * .38} Q{mx} {my + w * .62} {mx - w * .22} {my + w * .38}Z" fill="#ff8fa3"/>')
    elif emo == "traurig":
        o.append(f'<path d="M{mx - w * .4} {my + w * .28} Q{mx} {my - w * .22} {mx + w * .4} {my + w * .28}" fill="none" {_s(lw * 1.1)}/>')
        ax, ay = augen[-1]
        o.append(f'<path d="M{ax + r * .2} {ay + r * 1.2} q{-r * .9} {r * 2.2} 0 {r * 2.6} q{r * .9} {-r * .4} 0 {-r * 2.6}z" fill="#79c3f5" {_s(lw * .5)}/>')
    elif emo == "staunt":
        o.append(f'<ellipse cx="{mx}" cy="{my + w * .12}" rx="{w * .22}" ry="{w * .3}" fill="#8b2b3d" {_s(lw)}/>')
    elif emo == "angst":
        pts = " ".join(f"{mx - w / 2 + k * w / 6:.2f},{my + (w * .12 if k % 2 else -w * .02):.2f}" for k in range(7))
        o.append(f'<polyline points="{pts}" fill="none" {_s(lw)}/>')
        ax, ay = augen[0]
        sx = ax - r * 2.4 if not seite else ax + r * 2.6
        o.append(f'<path d="M{sx} {ay - r * 1.5} q{-r * .9} {r * 1.6} 0 {r * 2} q{r * .9} {-r * .4} 0 {-r * 2}z" fill="#bfe6ff" {_s(lw * .5)}/>')
    elif emo == "wuetend":
        o.append(f'<rect x="{mx - w * .42}" y="{my - w * .05}" width="{w * .84}" height="{w * .32}" rx="{w * .1}" fill="#fff" {_s(lw)}/>')
        o.append(f'<path d="M{mx - w * .42} {my + w * .11} H{mx + w * .42}" {_s(lw * .6)}/>')
    elif emo == "verschmitzt":
        o.append(f'<path d="M{mx - w * .45} {my + w * .05} Q{mx + w * .1} {my + w * .5} {mx + w * .5} {my - w * .2}" fill="none" {_s(lw * 1.1)}/>')
    elif emo == "schlaeft":
        o.append(f'<ellipse cx="{mx}" cy="{my + w * .1}" rx="{w * .14}" ry="{w * .18}" fill="#8b2b3d" {_s(lw * .7)}/>')
    if wangen:
        a = .75 if emo in ("lacht", "jubel", "stolz") else .5
        for x, y, rr in wangen:
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rr}" ry="{rr * .7}" fill="#ff7f9c" opacity="{a}"/>')
    return "".join(o)


# ------------------------------------------------------------------ Körper
def _arm(x1, y1, x2, y2, farbe, dicke=7):
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{INK}" stroke-width="{dicke + 3}" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{farbe}" stroke-width="{dicke}" stroke-linecap="round"/>'
            f'<circle cx="{x2}" cy="{y2}" r="{dicke * .62}" fill="{HAUT}" {_s(1.8)}/>')


def lotti(emo):
    hoch = emo in ("jubel",)
    angst = emo == "angst"
    arme = (_arm(30, 70, 13, 46, LILA_H) + _arm(50, 70, 67, 46, LILA_H)) if hoch else \
        (_arm(30, 70, 24, 80, LILA_H) + _arm(50, 70, 56, 80, LILA_H)) if angst else \
        (_arm(30, 70, 19, 90, LILA_H) + _arm(50, 70, 61, 90, LILA_H))
    return f"""
<circle cx="13" cy="46" r="10" fill="#c8553d" {_s()}/><circle cx="67" cy="46" r="10" fill="#c8553d" {_s()}/>
<path d="M8 40 q4 -3 8 0 M62 40 q4 -3 8 0" stroke="#a63f2c" stroke-width="1.6" fill="none"/>
<path d="M16 37 l-8 -6 l1 10z M16 37 l7 -7 l0 11z" fill="{GOLD_H}" {_s(1.8)}/>
<path d="M64 37 l8 -6 l-1 10z M64 37 l-7 -7 l0 11z" fill="{GOLD_H}" {_s(1.8)}/>
<rect x="33" y="98" width="6" height="12" fill="{HAUT}" {_s(1.8)}/><rect x="41" y="98" width="6" height="12" fill="{HAUT}" {_s(1.8)}/>
<path d="M29 106 h11 v12 h-14 q-2 -5 3 -6z" fill="{GOLD_H}" {_s()}/><path d="M40 106 h11 v6 q5 1 3 6 h-14z" fill="{GOLD_H}" {_s()}/>
<path d="M31 112 h8 M42 112 h8" stroke="{GOLD}" stroke-width="2"/>
{arme if not hoch else ''}
<path d="M30 62 h20 l15 38 q-25 8 -50 0z" fill="{LILA_H}" {_s()}/>
<path d="M44 62 h6 l15 38 q-8 4 -16 5z" fill="{LILA}" opacity=".7"/>
<path d="M17 97 q23 8 46 0" stroke="{GOLD}" stroke-width="2.4" fill="none"/>
<path d="M31 67 l2 4 4 .5 -3 2.6 1 4 -4 -2 -4 2 1 -4 -3 -2.6 4 -.5z" fill="{GOLD_H}" transform="translate(0 6)"/>
<path d="M31 67 l2 4 4 .5 -3 2.6 1 4 -4 -2 -4 2 1 -4 -3 -2.6 4 -.5z" fill="{GOLD_H}" transform="translate(16 16) scale(.8)"/>
<path d="M31 67 l2 4 4 .5 -3 2.6 1 4 -4 -2 -4 2 1 -4 -3 -2.6 4 -.5z" fill="{GOLD_H}" transform="translate(-8 22) scale(.8)"/>
<path d="M33 62 q7 6 14 0" fill="#fff" {_s(1.8)}/>
{arme if hoch else ''}
<circle cx="40" cy="38" r="23" fill="{HAUT}" {_s()}/>
<path d="M52 24 a23 23 0 0 1 8 24 a20 20 0 0 0 -8 -24z" fill="{HAUT_S}" opacity=".6"/>
<path d="M17 38 q0 -24 23 -24 q23 0 23 24 q-5 -11 -14 -12 q-5 6 -13 7 q-11 0 -19 5z" fill="#c8553d" {_s()}/>
<path d="M30 18 q8 -3 14 1" stroke="#e07a5f" stroke-width="2" fill="none" stroke-linecap="round"/>
<g transform="rotate(-14 40 14)"><path d="M27 18 l2 -14 l7 8 l4 -11 l4 11 l7 -8 l2 14z" fill="{GOLD_H}" {_s(2)}/>
<path d="M28 18 h24" stroke="{GOLD}" stroke-width="2"/><circle cx="40" cy="12" r="2.4" fill="{LILA}" {_s(1.2)}/></g>
{gesicht(emo, [(32, 41), (48, 41)], 3.6, (40, 50, 10), [(26, 48, 3.6), (54, 48, 3.6)])}
"""


def pupsi(emo, grau=False):
    koerper = f"""
<path d="M30 56 q-22 -8 -24 12 q-1 12 10 16 q-5 -12 7 -16z" fill="#ff9ec7" {_s()}/>
<path d="M30 59 q-17 1 -17 17 q0 9 7 11 q-2 -12 11 -18z" fill="#ffe27a" {_s()}/>
<path d="M31 63 q-10 5 -8 16 q1 7 7 8 q-2 -11 5 -17z" fill="#9ee6c9" {_s()}/>
<rect x="37" y="70" width="11" height="32" rx="5.5" fill="#ece5f5" {_s()}/><rect x="71" y="72" width="11" height="30" rx="5.5" fill="#ece5f5" {_s()}/>
<rect x="37" y="96" width="11" height="7" rx="3" fill="#b49ae0" {_s(2)}/><rect x="71" y="96" width="11" height="7" rx="3" fill="#b49ae0" {_s(2)}/>
<ellipse cx="60" cy="64" rx="33" ry="21" fill="#fff" {_s()}/>
<path d="M36 74 q24 14 52 0 q-6 10 -26 11 q-18 0 -26 -11z" fill="#e6dcf5" opacity=".9"/>
<rect x="49" y="72" width="11" height="31" rx="5.5" fill="#fff" {_s()}/><rect x="82" y="70" width="11" height="33" rx="5.5" fill="#fff" {_s()}/>
<rect x="49" y="97" width="11" height="7" rx="3" fill="#b49ae0" {_s(2)}/><rect x="82" y="97" width="11" height="7" rx="3" fill="#b49ae0" {_s(2)}/>
<circle cx="88" cy="22" r="7" fill="#ff9ec7" {_s()}/><circle cx="83" cy="32" r="7" fill="#ffe27a" {_s()}/>
<circle cx="80" cy="42" r="7" fill="#9ee6c9" {_s()}/><circle cx="78" cy="52" r="6.5" fill="#9cd3ff" {_s()}/><circle cx="79" cy="61" r="6" fill="#d4b5ff" {_s()}/>
<path d="M78 62 Q83 38 92 26 L108 35 Q100 52 95 68 Z" fill="#fff" {_s()}/>
<path d="M91 20 L92 4 L101 16 Z" fill="#fff" {_s()}/><path d="M93 15 L93.5 9 L97.5 14 Z" fill="#ffc4dd"/>
<path d="M99 15 C96 6 100 -1 107 -1 C112 -1 112 5 107.5 6 C104.5 6.5 105.5 11 106 15 Z" fill="{GOLD_H}" {_s()}/>
<path d="M98.5 10 l6 -1.5 M98.5 6 l5.5 -2.5" stroke="{GOLD}" stroke-width="1.6"/>
<ellipse cx="102" cy="31" rx="20" ry="17" fill="#fff" {_s()}/>
<ellipse cx="116" cy="39" rx="12" ry="10" fill="#ffe6f2" {_s()}/>
<circle cx="121" cy="36" r="1.5" fill="{INK}"/>
<circle cx="95" cy="16" r="6" fill="#ff9ec7" {_s()}/><circle cx="102" cy="14" r="4.5" fill="#d4b5ff" {_s(2)}/>
"""
    if grau:
        koerper = f'<g filter="url(#grauf)">{koerper}</g>'
    return koerper + gesicht(emo, [(102, 28)], 4.6, (116, 45, 8), [(108, 38, 4.2)], seite=True)


def fips(emo):
    hoch = emo == "jubel"
    arme = (_arm(22, 56, 9, 40, "#5fad56", 6) + _arm(38, 56, 51, 40, "#5fad56", 6)) if hoch else \
        (_arm(22, 56, 12, 70, "#5fad56", 6) + _arm(38, 56, 48, 70, "#5fad56", 6))
    return f"""
<path d="M24 76 v10 q-8 2 -11 -3" stroke="{INK}" stroke-width="5.5" fill="none" stroke-linecap="round"/>
<path d="M36 76 v10 q8 2 11 -3" stroke="{INK}" stroke-width="5.5" fill="none" stroke-linecap="round"/>
<path d="M24 76 v10 q-8 2 -11 -3" stroke="#8b5e3c" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M36 76 v10 q8 2 11 -3" stroke="#8b5e3c" stroke-width="3" fill="none" stroke-linecap="round"/>
{arme}
<path d="M20 50 h20 l5 28 l-5 -4 l-5 4 l-5 -4 l-5 4 l-5 -4 l-5 4z" fill="#5fad56" {_s()}/>
<path d="M32 50 h8 l5 28 l-5 -4 l-4 3z" fill="#3e8e3a" opacity=".55"/>
<rect x="19" y="63" width="22" height="4" fill="#8b5e3c" {_s(1.6)}/><rect x="27" y="62" width="6" height="6" fill="{GOLD_H}" {_s(1.4)}/>
<path d="M16 35 L1 25 L17 30 Z" fill="{HAUT}" {_s()}/><path d="M44 35 L59 25 L43 30 Z" fill="{HAUT}" {_s()}/>
<circle cx="30" cy="35" r="15" fill="{HAUT}" {_s()}/>
<path d="M14 30 Q22 -6 50 2 Q41 7 45 27 Q30 22 14 30Z" fill="#5fad56" {_s()}/>
<path d="M18 26 Q30 21 43 25" stroke="#3e8e3a" stroke-width="2" fill="none"/>
<circle cx="50" cy="2" r="4.4" fill="#e5484d" {_s(2)}/>
{gesicht(emo, [(24.5, 36), (35.5, 36)], 2.9, (30, 43.5, 8), [(20, 41, 2.8), (40, 41, 2.8)])}
"""


def hermes(emo):
    return f"""
<path d="M52 92 q24 2 26 -20 q1 -12 -7 -17" stroke="{INK}" stroke-width="13" fill="none" stroke-linecap="round"/>
<path d="M52 92 q24 2 26 -20 q1 -12 -7 -17" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M72 57 q-4 -5 -1 -8" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
<ellipse cx="30" cy="98" rx="9" ry="4.5" fill="#fff" {_s()}/><ellipse cx="50" cy="98" rx="9" ry="4.5" fill="#fff" {_s()}/>
<ellipse cx="40" cy="72" rx="20" ry="27" fill="#fff" {_s()}/>
<ellipse cx="40" cy="76" rx="12" ry="18" fill="#fff6e8"/>
<rect x="27" y="62" width="26" height="19" rx="2" fill="#2fa36b" {_s()} transform="rotate(-6 40 71)"/>
<path d="M40 63 v18" stroke="#1e7a4e" stroke-width="1.6" transform="rotate(-6 40 71)"/>
<path d="M33 68 l1.5 3 3.2 .5 -2.3 2.2 .6 3.2 -3 -1.6 -2.9 1.6 .6 -3.2 -2.3 -2.2 3.2 -.5z" fill="{GOLD_H}" transform="rotate(-6 40 71)"/>
<ellipse cx="26" cy="68" rx="5" ry="6" fill="#fff" {_s()}/><ellipse cx="54" cy="67" rx="5" ry="6" fill="#fff" {_s()}/>
<circle cx="25" cy="16" r="6.5" fill="#fff" {_s()}/><circle cx="25" cy="16" r="3" fill="#ffc4dd"/>
<circle cx="55" cy="16" r="6.5" fill="#fff" {_s()}/><circle cx="55" cy="16" r="3" fill="#ffc4dd"/>
<ellipse cx="40" cy="30" rx="19" ry="16" fill="#fff" {_s()}/>
<ellipse cx="40" cy="38" rx="9" ry="6" fill="#fff6e8"/>
{gesicht(emo, [(33, 29), (47, 29)], 2.5, (40, 41, 6), [(28, 36, 2.6), (52, 36, 2.6)])}
<circle cx="33" cy="29" r="6.2" fill="#fff" fill-opacity=".2" stroke="#8b5e3c" stroke-width="2"/>
<circle cx="47" cy="29" r="6.2" fill="#fff" fill-opacity=".2" stroke="#8b5e3c" stroke-width="2"/>
<path d="M39 29 q1 -1.6 2 0" stroke="#8b5e3c" stroke-width="2" fill="none"/>
<ellipse cx="40" cy="36" rx="3" ry="2.2" fill="{INK}"/>
<path d="M30 38 l-10 -1 M30 40 l-9 2.5 M50 38 l10 -1 M50 40 l9 2.5" stroke="#b9aec4" stroke-width="1.1" stroke-linecap="round"/>
"""


def fee(emo):
    return f"""
<ellipse cx="18" cy="28" rx="15" ry="10" fill="#cdefff" fill-opacity=".85" stroke="#6aa9d8" stroke-width="1.8" transform="rotate(-25 18 28)"/>
<ellipse cx="52" cy="28" rx="15" ry="10" fill="#cdefff" fill-opacity=".85" stroke="#6aa9d8" stroke-width="1.8" transform="rotate(25 52 28)"/>
<ellipse cx="21" cy="44" rx="10" ry="7" fill="#e6d4ff" fill-opacity=".85" stroke="#a48ad6" stroke-width="1.8" transform="rotate(20 21 44)"/>
<ellipse cx="49" cy="44" rx="10" ry="7" fill="#e6d4ff" fill-opacity=".85" stroke="#a48ad6" stroke-width="1.8" transform="rotate(-20 49 44)"/>
<path d="M32 62 l-2 11 M38 62 l2 11" {_s(2.2)}/>
<path d="M35 36 L49 64 Q35 69 21 64 Z" fill="{LILA_H}" {_s()}/>
<path d="M21 64 Q35 69 49 64" stroke="{GOLD}" stroke-width="2" fill="none"/>
<circle cx="30" cy="54" r="1.3" fill="#fff"/><circle cx="40" cy="50" r="1.3" fill="#fff"/><circle cx="36" cy="60" r="1.3" fill="#fff"/>
<path d="M42 44 L57 28" stroke="#c69c6d" stroke-width="2.4" stroke-linecap="round"/>
<path d="M57 20 l2.2 4.4 4.8 .7 -3.5 3.3 .9 4.8 -4.4 -2.4 -4.3 2.4 .9 -4.8 -3.5 -3.3 4.8 -.7z" fill="{GOLD_H}" {_s(1.4)}/>
<circle cx="35" cy="13" r="6.5" fill="#ffd166" {_s()}/>
<circle cx="35" cy="26" r="11" fill="{HAUT}" {_s()}/>
<path d="M24 25 q1 -10 11 -10 q10 0 11 10 q-5 -5 -11 -5 q-6 0 -11 5z" fill="#ffd166" {_s(2)}/>
{gesicht(emo, [(31, 27), (39, 27)], 2, (35, 32.5, 5), [(27.5, 31, 2), (42.5, 31, 2)])}
"""


def knurz(emo):
    froh = emo in ("lacht", "jubel", "froh", "stolz", "staunt")
    arme = "" if froh else f'<rect x="24" y="74" width="52" height="14" rx="7" fill="#7fb77e" {_s()}/><path d="M50 74 v14" {_s(1.6)}/>'
    arme_hoch = (f'<path d="M24 74 q-14 -10 -16 -26" stroke="{INK}" stroke-width="14" fill="none" stroke-linecap="round"/>'
                 f'<path d="M24 74 q-14 -10 -16 -26" stroke="#7fb77e" stroke-width="10" fill="none" stroke-linecap="round"/>'
                 f'<path d="M76 74 q14 -10 16 -26" stroke="{INK}" stroke-width="14" fill="none" stroke-linecap="round"/>'
                 f'<path d="M76 74 q14 -10 16 -26" stroke="#7fb77e" stroke-width="10" fill="none" stroke-linecap="round"/>') if froh else ""
    return f"""
<ellipse cx="33" cy="114" rx="16" ry="7" fill="#6aa36a" {_s()}/><ellipse cx="67" cy="114" rx="16" ry="7" fill="#6aa36a" {_s()}/>
<path d="M22 112 Q8 70 32 52 L68 52 Q92 70 78 112 Z" fill="#7fb77e" {_s()}/>
<path d="M60 52 L68 52 Q92 70 78 112 L66 112 Q78 78 60 52Z" fill="#5e9e5e" opacity=".6"/>
<ellipse cx="50" cy="92" rx="18" ry="17" fill="#a6d4a0"/>
{arme_hoch}
<path d="M24 26 l-10 -7 l11 1z M76 26 l10 -7 l-11 1z" fill="#7fb77e" {_s()}/>
<circle cx="50" cy="40" r="28" fill="#7fb77e" {_s()}/>
<path d="M66 18 a28 28 0 0 1 10 34 a24 24 0 0 0 -10 -34z" fill="#5e9e5e" opacity=".5"/>
<path d="M30 18 l-2 -12 l8 8 l4 -12 l6 10 l4 -12 l5 12 l6 -9 l2 12 l7 -7 l-2 12" fill="#8b5e3c" {_s()}/>
{gesicht(emo, [(39, 35), (61, 35)], 3.6, (50, 60, 18), [(33, 49, 4), (67, 49, 4)])}
<ellipse cx="50" cy="49" rx="11" ry="8.5" fill="#5e9e5e" {_s()}/>
<circle cx="46" cy="49" r="1.5" fill="{INK}" opacity=".5"/><circle cx="54" cy="49" r="1.5" fill="{INK}" opacity=".5"/>
{arme}
"""


_WK = [(44, 66, 28), (76, 44, 32), (114, 48, 30), (140, 70, 24), (92, 76, 30), (24, 78, 18)]


def wolke(emo, grau=True):
    f = "#a3a9b5" if grau else "#ffffff"
    rand = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}" stroke="{INK}" stroke-width="5"/>' for x, y, r in _WK)
    innen = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>' for x, y, r in _WK)
    schatten = f'<path d="M18 86 Q60 100 150 84 L150 92 Q80 104 18 92Z" fill="{INK}" opacity=".12"/>' if grau else ""
    glanz = '<ellipse cx="70" cy="30" rx="14" ry="7" fill="#fff" opacity=".35"/>'
    return (rand + innen + f'<rect x="24" y="74" width="120" height="20" fill="{f}"/>'
            f'<path d="M14 80 Q14 98 34 98 H134 Q158 96 160 76" fill="{f}" {_s()}/>' + schatten + glanz
            + gesicht(emo, [(70, 60), (104, 60)], 5.5, (87, 76, 22), [(58, 72, 6), (116, 72, 6)]))


def sinki(emo):
    """Der lila Zauberschirm – nach dem PurpleSync-Logo."""
    pkt = [(4, 52), (26, 46), (50, 44), (74, 46), (96, 52)]
    # Bogenkante von rechts nach links, damit die Fläche geschlossen ist
    rueck = "M96 52"
    for (x1, y1), (x2, y2) in zip(reversed(pkt), list(reversed(pkt))[1:]):
        rueck += f" Q{(x1 + x2) / 2} {min(y1, y2) - 9} {x2} {y2}"
    dach = f"M4 52 C6 22 30 6 50 6 C70 6 94 22 96 52" + rueck[6:] + " Z"
    rippen = "".join(f'<path d="M50 7 Q{50 + (x - 50) * .55} {20} {x} {y}" stroke="{GOLD}" stroke-width="2.2" fill="none"/>' for x, y in pkt[1:-1])
    return f"""
<defs><linearGradient id="sinkigrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a85cc"/><stop offset="1" stop-color="{LILA}"/></linearGradient></defs>
<path d="M50 50 L50 96" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
<path d="M50 50 L50 96" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>
<path d="M50 94 v8 q0 9 -8 9 q-7 0 -7 -7" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M50 94 v8 q0 9 -8 9 q-7 0 -7 -7" stroke="#3a3238" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="{dach}" fill="url(#sinkigrad)" {_s()}/>
<path d="M50 6 C70 6 94 22 96 52 Q85 43 74 46 Q70 24 50 6Z" fill="{LILA_D}" opacity=".35"/>
{rippen}
<path d="M24 22 Q34 12 46 10" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" opacity=".5"/>
<path d="M50 6 v-6" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M50 6 v-6" stroke="{GOLD}" stroke-width="2.6" stroke-linecap="round"/>
{gesicht(emo, [(40, 30), (60, 30)], 3.6, (50, 38, 10), [(33, 37, 3.4), (67, 37, 3.4)])}
"""


FIGUREN = {
    "lotti": ("0 0 80 120", lotti, (80, 120)),
    "pupsi": ("0 0 130 110", pupsi, (130, 110)),
    "pupsigrau": ("0 0 130 110", lambda e: pupsi(e, True), (130, 110)),
    "fips": ("0 0 60 92", fips, (60, 92)),
    "hermes": ("0 0 80 104", hermes, (80, 104)),
    "fee": ("0 0 70 76", fee, (70, 76)),
    "knurz": ("0 0 100 122", knurz, (100, 122)),
    "wolke": ("0 0 170 104", wolke, (170, 104)),
    "wolkefroh": ("0 0 170 104", lambda e: wolke(e, False), (170, 104)),
    "sinki": ("0 0 100 112", sinki, (100, 112)),
}
# Höhe einer Figur relativ zur Panelhöhe, und ob sie schwebt
GROESSE = {"lotti": .60, "pupsi": .50, "pupsigrau": .50, "fips": .40, "hermes": .46, "fee": .24, "knurz": .74,
           "wolke": .62, "wolkefroh": .62, "sinki": .36, "baer": .58, "schnecke": .2, "brummel": .12, "ameise": .07,
           "fisch": .16}
SCHWEBT = {"fee": .52, "sinki": .50, "brummel": .45, "wolke": .80, "wolkefroh": .80}
SEITLICH = {"pupsi", "pupsigrau", "schnecke", "brummel", "fisch", "ameise"}  # schauen nach rechts


def figuren_symbole():
    out = []
    for name, (vb, fn, _) in FIGUREN.items():
        for e in EMOS:
            out.append(_sym(f"{name}_{e}", vb, fn(e)))
    return "".join(out)


# ------------------------------------------------------------------ Effekte
def starburst(cx, cy, rx, ry, text, farbe=GOLD_H, rot=-6, spitzen=14, seed=1, groesse=None):
    r = random.Random(seed)
    pts = []
    for i in range(spitzen * 2):
        a = math.pi * 2 * i / (spitzen * 2)
        k = 1 if i % 2 == 0 else r.uniform(.62, .74)
        pts.append(f"{cx + math.cos(a) * rx * k:.1f},{cy + math.sin(a) * ry * k:.1f}")
    fs = groesse or min(ry * .62, rx * 2.1 / max(3, len(text)) * 1.7)
    return (f'<g transform="rotate({rot} {cx} {cy})"><polygon points="{" ".join(pts)}" fill="{farbe}" {_s(3)}/>'
            f'<text x="{cx}" y="{cy + fs * .36}" font-size="{fs:.1f}" class="sfx">{text}</text></g>')


def speedlines(W, H, cx=None, cy=None, n=40, seed=2):
    r = random.Random(seed)
    cx, cy = cx or W / 2, cy or H / 2
    out = []
    R = math.hypot(W, H)
    for i in range(n):
        a = r.uniform(0, math.pi * 2)
        w = r.uniform(.006, .02)
        r0 = R * r.uniform(.32, .45)
        p1 = (cx + math.cos(a - w) * r0, cy + math.sin(a - w) * r0)
        p2 = (cx + math.cos(a + w) * r0, cy + math.sin(a + w) * r0)
        p3 = (cx + math.cos(a) * R, cy + math.sin(a) * R)
        out.append(f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="{INK}" opacity=".55"/>')
    return "".join(out)


def regen(W, H, seed=3, farbe="#8d93a0"):
    r = random.Random(seed)
    return "".join(
        f'<path d="M{x:.1f} {y:.1f} l{-H * .03:.1f} {H * .09:.1f}" stroke="{farbe}" stroke-width="{W * .006:.1f}" stroke-linecap="round" opacity=".8"/>'
        for x, y in ((r.uniform(0, W * 1.05), r.uniform(-H * .05, H)) for _ in range(70)))


def glow(x, y, rad, farbe):
    gid = f"gl{abs(hash((x, y, rad, farbe))) % 10 ** 8}"
    return (f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{farbe}" stop-opacity=".85"/>'
            f'<stop offset="1" stop-color="{farbe}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{x}" cy="{y}" r="{rad}" fill="url(#{gid})"/>')


def herzen(x, y, s):
    return "".join(f'<use href="#herz" x="{x + dx * s:.1f}" y="{y + dy * s:.1f}" width="{w * s:.1f}" height="{w * s * .9:.1f}"/>'
                   for dx, dy, w in [(0, 0, 1), (1.3, -1.1, .7), (-1.1, -1.4, .55)])


def zzz(x, y, s):
    return "".join(f'<text x="{x + i * s * .7:.1f}" y="{y - i * s * .8:.1f}" font-size="{s * (1 - i * .2):.1f}" class="sfx" '
                   f'style="fill:#fff">Z</text>' for i in range(3))


# ------------------------------------------------------------------ Zusätzliche Hintergründe (200 x 200)
def halbton(id_="ht", farbe=INK, a=.07):
    return (f'<defs><pattern id="{id_}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">'
            f'<circle cx="2.5" cy="2.5" r="1" fill="{farbe}" opacity="{a}"/></pattern></defs>'
            f'<rect width="200" height="200" fill="url(#{id_})"/>')


def burst_bg(farbe1, farbe2, n=24):
    out = [f'<rect width="200" height="200" fill="{farbe1}"/>']
    for i in range(n):
        a1, a2 = math.pi * 2 * i / n, math.pi * 2 * (i + .5) / n
        out.append(f'<polygon points="100,110 {100 + math.cos(a1) * 300:.0f},{110 + math.sin(a1) * 300:.0f} '
                   f'{100 + math.cos(a2) * 300:.0f},{110 + math.sin(a2) * 300:.0f}" fill="{farbe2}"/>')
    return "".join(out)


def extra_hintergrund(name):
    if name.startswith("burst"):
        teile = name.split(":")
        f = teile[1] if len(teile) > 1 else GOLD_H
        return burst_bg(f, "#ffffff55") + halbton("htb", "#ffffff", .25)
    if name.startswith("farbe"):
        f = name.split(":")[1]
        return f'<rect width="200" height="200" fill="{f}"/>' + halbton("htf", "#ffffff", .3)
    if name == "dachboden":
        b = '<rect width="200" height="200" fill="#8a6244"/>'
        b += "".join(f'<rect x="{x}" y="0" width="38" height="200" fill="{c}" stroke="{INK}" stroke-width=".8"/>'
                     for x, c in [(0, "#93694a"), (38, "#87603f"), (76, "#9a704f"), (114, "#8a6244"), (152, "#93694a")])
        b += f'<path d="M0 40 L100 0 L200 40" stroke="#5b3d29" stroke-width="12" fill="none"/>'
        b += f'<circle cx="150" cy="70" r="24" fill="#9aa3b3" stroke="{INK}" stroke-width="3"/><path d="M126 70 h48 M150 46 v48" stroke="#5b3d29" stroke-width="4"/>'
        b += "".join(f'<path d="M{140 + i * 6} {52 + (i % 3) * 8} l-2 7" stroke="#e6ebf2" stroke-width="1.2"/>' for i in range(5))
        b += f'<path d="M6 6 L40 6 M6 6 L6 40 M6 6 L30 30 M14 6 Q16 16 6 16 M24 6 Q26 26 6 24" stroke="#ddd" stroke-width=".8" fill="none" opacity=".7"/>'
        b += f'<rect x="10" y="130" width="60" height="40" rx="4" fill="#6b4a32" stroke="{INK}" stroke-width="2"/><rect x="10" y="126" width="60" height="12" rx="4" fill="#7d573b" stroke="{INK}" stroke-width="2"/>'
        b += f'<rect x="36" y="136" width="8" height="10" fill="{GOLD_H}" stroke="{INK}" stroke-width="1.4"/>'
        b += '<rect x="0" y="168" width="200" height="32" fill="#6b4a32"/>'
        return b
    if name == "zimmer":
        b = f'<rect width="200" height="200" fill="#e8ddfa"/>' + halbton("htz", LILA, .12)
        b += f'<rect x="110" y="30" width="70" height="80" rx="35" fill="#a9b0bd" stroke="{INK}" stroke-width="3"/>'
        b += f'<path d="M145 30 v80 M110 75 h70" stroke="#fff" stroke-width="4"/>'
        b += "".join(f'<path d="M{118 + i * 9} {44 + (i % 3) * 14} l-2 8" stroke="#eef" stroke-width="1.4"/>' for i in range(7))
        b += f'<rect x="0" y="150" width="200" height="50" fill="#c9b6ea"/>'
        b += f'<rect x="8" y="120" width="80" height="40" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.4"/><rect x="8" y="112" width="24" height="16" rx="6" fill="{LILA_H}" stroke="{INK}" stroke-width="2"/>'
        return b
    if name == "dornen":
        b = f'<rect width="200" height="200" fill="#c9ccd4"/>'
        r = random.Random(7)
        for row in range(6):
            pts = " ".join(f"{x},{40 + row * 30 + (r.uniform(-14, 0) if x % 20 else r.uniform(-30, -16))}" for x in range(-10, 220, 10))
            b += f'<polyline points="-10,220 {pts} 220,220" fill="{["#6d7480", "#7d8490", "#5e6571"][row % 3]}" stroke="{INK}" stroke-width="2"/>'
        return b
    if name == "sturm":
        b = (f'<defs><linearGradient id="sturmh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d3a52"/>'
             f'<stop offset="1" stop-color="#8b8ea0"/></linearGradient></defs><rect width="200" height="200" fill="url(#sturmh)"/>')
        b += f'<path d="M120 0 l-14 40 h12 l-18 44 l34 -54 h-14 l14 -30z" fill="{GOLD_H}" stroke="{INK}" stroke-width="2"/>'
        b += '<path d="M0 160 Q100 140 200 160 V200 H0Z" fill="#5a6b5d"/>'
        return b
    if name == "nebel":
        b = '<rect width="200" height="200" fill="#c7d3df"/>'
        b += '<rect x="0" y="120" width="200" height="40" fill="#9fb4c9"/><path d="M0 160 Q100 150 200 160 V200 H0Z" fill="#a9b8a6"/>'
        b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .3}" fill="#fff" opacity=".55"/>'
                     for x, y, w in [(30, 60, 50), (150, 50, 60), (90, 100, 70), (20, 140, 40), (170, 130, 50), (100, 30, 40)])
        return b
    if name == "fest":
        b = (f'<defs><linearGradient id="festh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd6a5"/>'
             f'<stop offset="1" stop-color="#fff3e0"/></linearGradient></defs><rect width="200" height="200" fill="url(#festh)"/>')
        farben = ["#E5484D", "#F07F1A", "#F6C343", "#36A148", "#2F80ED", "#4B3FA8", "#9B4DCA"]
        for row, yy in enumerate([20, 44]):
            b += f'<path d="M0 {yy} Q50 {yy + 16} 100 {yy} T200 {yy}" stroke="{INK}" stroke-width="1" fill="none"/>'
            b += "".join(f'<polygon points="{x},{yy + 6 * math.sin(x / 100 * math.pi) + 2} {x + 8},{yy + 6 * math.sin(x / 100 * math.pi) + 2} {x + 4},{yy + 14 + 6 * math.sin(x / 100 * math.pi)}" fill="{farben[(i + row) % 7]}" stroke="{INK}" stroke-width=".8"/>'
                         for i, x in enumerate(range(4, 200, 14)))
        b += '<path d="M0 150 Q100 134 200 150 V200 H0Z" fill="#8dcb6a"/>'
        return b
    return None


EXTRA_PROPS = _sym("seerose", "0 0 60 24", f"""
<ellipse cx="30" cy="14" rx="28" ry="9" fill="#5fad56" {_s(2)}/><path d="M30 14 L48 8" stroke="#3e8e3a" stroke-width="2"/>
<path d="M30 14 l10 -2 M30 14 l-12 -3 M30 14 l-4 7 M30 14 l14 5" stroke="#3e8e3a" stroke-width="1.2"/>
<path d="M14 10 q3 -9 6 0 q3 -9 6 0 q-6 4 -12 0z" fill="#ff9ec7" {_s(1.4)}/>""") + _sym("heu", "0 0 80 40", f"""
<path d="M4 40 Q10 4 40 4 Q70 4 76 40Z" fill="#f2c94c" {_s(2.2)}/>
<path d="M20 16 l6 10 M34 10 l2 14 M50 12 l-4 12 M62 20 l-6 8 M28 30 l4 8 M46 30 l-2 8" stroke="#c9a227" stroke-width="1.6"/>""")
