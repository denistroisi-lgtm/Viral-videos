"""Figuren und Requisiten als SVG-Symbole für das Kinderbuch.

Jede Figur ist ein <symbol> mit eigener viewBox. Szenen setzen sie per <use> ein.
"""

O = "#1d1430"  # Umrissfarbe
SW = 'stroke="#1d1430" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round"'

FARBEN = {
    "grau": ("#8E8E9A", "#ECECF1"),
    "rot": ("#E5484D", "#FFE6E4"),
    "orange": ("#F07F1A", "#FFEBD6"),
    "gelb": ("#E0A800", "#FFF5C7"),
    "gruen": ("#36A148", "#E1F5DC"),
    "blau": ("#2F80ED", "#DDEBFF"),
    "indigo": ("#4B3FA8", "#E6E3FA"),
    "violett": ("#9B4DCA", "#F3E4FB"),
    "regenbogen": ("#E5484D", "#FFF3F6"),
}
REGENBOGEN = ["#E5484D", "#F07F1A", "#F6C343", "#36A148", "#2F80ED", "#4B3FA8", "#9B4DCA"]


def _sym(id_, vb, body):
    return f'<symbol id="{id_}" viewBox="{vb}" overflow="visible">{body}</symbol>'


# ----------------------------------------------------------------- Hauptfiguren

LOTTI = _sym("lotti", "0 0 60 110", f"""
<circle cx="10" cy="35" r="7.5" fill="#C8553D" {SW}/>
<circle cx="50" cy="35" r="7.5" fill="#C8553D" {SW}/>
<path d="M12 27 l-7 -4 l1 8z M12 27 l6 -5 l0 9z" fill="#FFC93C" {SW} stroke-width="1"/>
<path d="M48 27 l7 -4 l-1 8z M48 27 l-6 -5 l0 9z" fill="#FFC93C" {SW} stroke-width="1"/>
<path d="M21 55 q-11 9 -13 21" stroke="#3b2f4a" stroke-width="6.6" fill="none" stroke-linecap="round"/>
<path d="M21 55 q-11 9 -13 21" stroke="#FFE0CC" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M39 55 q11 9 13 21" stroke="#3b2f4a" stroke-width="6.6" fill="none" stroke-linecap="round"/>
<path d="M39 55 q11 9 13 21" stroke="#FFE0CC" stroke-width="4" fill="none" stroke-linecap="round"/>
<rect x="22.5" y="84" width="5" height="12" fill="#FFE0CC" {SW} stroke-width="1"/>
<rect x="32.5" y="84" width="5" height="12" fill="#FFE0CC" {SW} stroke-width="1"/>
<path d="M19 93 h10 v13 h-13 q-1 -4 3 -5z" fill="#FFC93C" {SW}/>
<path d="M31 93 h10 v8 q4 1 3 5 h-13z" fill="#FFC93C" {SW}/>
<path d="M21 47 h18 l14 40 q-23 7 -46 0z" fill="#F49AC1" {SW}/>
<path d="M21 47 h18 l2 7 q-11 4 -22 0z" fill="#E77FB0"/>
<circle cx="22" cy="68" r="1.6" fill="#fff" opacity=".85"/><circle cx="33" cy="62" r="1.6" fill="#fff" opacity=".85"/>
<circle cx="40" cy="76" r="1.6" fill="#fff" opacity=".85"/><circle cx="18" cy="81" r="1.6" fill="#fff" opacity=".85"/>
<circle cx="29" cy="80" r="1.6" fill="#fff" opacity=".85"/><circle cx="44" cy="86" r="1.4" fill="#fff" opacity=".85"/>
<circle cx="30" cy="31" r="16" fill="#FFE0CC" {SW}/>
<path d="M14 31 q0 -17 16 -17 q16 0 16 17 q-4 -9 -13 -9 q-3 4 -9 5 q-6 0 -10 4z" fill="#C8553D" {SW}/>
<ellipse cx="24" cy="33" rx="2" ry="2.4" fill="{O}"/><ellipse cx="36" cy="33" rx="2" ry="2.4" fill="{O}"/>
<circle cx="24.7" cy="32.2" r=".7" fill="#fff"/><circle cx="36.7" cy="32.2" r=".7" fill="#fff"/>
<circle cx="20" cy="38" r="2.8" fill="#FF7F9C" opacity=".5"/><circle cx="40" cy="38" r="2.8" fill="#FF7F9C" opacity=".5"/>
<path d="M26 39 q4 4.5 8 0" stroke="{O}" stroke-width="1.6" fill="none" stroke-linecap="round"/>
<g transform="rotate(-16 30 14)"><path d="M20 18 l1.5 -11 l5.5 6 l3 -9 l3 9 l5.5 -6 l1.5 11z" fill="#F6C343" {SW} stroke-width="1.3"/>
<circle cx="30" cy="13" r="1.6" fill="#E5484D"/><circle cx="24" cy="15" r="1" fill="#2F80ED"/><circle cx="36" cy="15" r="1" fill="#36A148"/></g>
""")

_PUPSI_BASE = f"""
<path d="M27 48 q-18 -6 -20 10 q-1 10 8 14 q-4 -10 6 -14z" fill="#FF9EC7" {SW}/>
<path d="M27 50 q-14 0 -14 14 q0 8 6 10 q-2 -10 9 -16z" fill="#FFE27A" {SW}/>
<path d="M28 54 q-9 4 -7 14 q1 6 6 7 q-2 -10 4 -15z" fill="#9EE6C9" {SW}/>
<rect x="34" y="60" width="9" height="30" rx="4.5" fill="#F3EEF8" {SW}/>
<rect x="64" y="62" width="9" height="28" rx="4.5" fill="#F3EEF8" {SW}/>
<rect x="34" y="85" width="9" height="6" rx="2.5" fill="#C9B6E4" {SW} stroke-width="1.2"/>
<rect x="64" y="85" width="9" height="6" rx="2.5" fill="#C9B6E4" {SW} stroke-width="1.2"/>
<ellipse cx="55" cy="56" rx="30" ry="19" fill="#FFFFFF" {SW}/>
<rect x="44" y="62" width="9" height="29" rx="4.5" fill="#FFFFFF" {SW}/>
<rect x="73" y="60" width="9" height="31" rx="4.5" fill="#FFFFFF" {SW}/>
<rect x="44" y="86" width="9" height="6" rx="2.5" fill="#C9B6E4" {SW} stroke-width="1.2"/>
<rect x="73" y="86" width="9" height="6" rx="2.5" fill="#C9B6E4" {SW} stroke-width="1.2"/>
<circle cx="80" cy="20" r="6" fill="#FF9EC7" {SW}/><circle cx="76" cy="29" r="6" fill="#FFE27A" {SW}/>
<circle cx="73" cy="38" r="6" fill="#9EE6C9" {SW}/><circle cx="71" cy="47" r="5.5" fill="#9CD3FF" {SW}/>
<circle cx="72" cy="55" r="5" fill="#D4B5FF" {SW}/>
<path d="M72 54 Q76 32 84 21 L99 29 Q92 44 87 60 Z" fill="#FFFFFF" {SW}/>
<path d="M83 19 L84 5 L92 15 Z" fill="#FFFFFF" {SW}/><path d="M85 15 L85.5 9 L89 14 Z" fill="#FFC4DD"/>
<path d="M91 16 C88 8 91 2 97 2 C101 2 101 7 97 7.5 C94.5 8 95.5 12 96 16 Z" fill="#F6C343" {SW}/>
<path d="M90.5 12 l5 -1 M90 8.5 l5 -2" stroke="#E0A800" stroke-width="1.1"/>
<ellipse cx="94" cy="28" rx="15" ry="13" fill="#FFFFFF" {SW}/>
<ellipse cx="105" cy="34" rx="10" ry="8.5" fill="#FFE6F2" {SW}/>
<circle cx="109" cy="32" r="1.1" fill="{O}"/>
<circle cx="88" cy="15" r="4.5" fill="#FF9EC7" {SW}/>
<ellipse cx="94" cy="25" rx="2.6" ry="3.3" fill="{O}"/><circle cx="95" cy="23.8" r="1" fill="#fff"/>
<path d="M91 22 l-2 -2 M92.5 21.2 l-1 -2.4" stroke="{O}" stroke-width="1.1" stroke-linecap="round"/>
<circle cx="98" cy="32" r="3.2" fill="#FF8FB8" opacity=".55"/>
"""
PUPSI = (_sym("pupsi_base", "0 0 120 100", _PUPSI_BASE)
         + _sym("pupsi", "0 0 120 100", '<use href="#pupsi_base" width="120" height="100"/>'
                f'<path d="M101 38.5 q4 3.5 8 0" stroke="{O}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
         + _sym("pupsi_grau", "0 0 120 100", '<g filter="url(#grauf)"><use href="#pupsi_base" width="120" height="100"/></g>'
                f'<path d="M101 40.5 q4 -3 8 0" stroke="{O}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
                '<path d="M92 30 q-1 3 0 4" stroke="#7FB8E8" stroke-width="2" fill="none" stroke-linecap="round"/>'))

FIPS = _sym("fips", "0 0 50 80", f"""
<path d="M19 62 v10 q-6 1 -8 -2" stroke="{O}" stroke-width="3.4" fill="none" stroke-linecap="round"/>
<path d="M31 62 v10 q6 1 8 -2" stroke="{O}" stroke-width="3.4" fill="none" stroke-linecap="round"/>
<path d="M16 42 q-8 4 -10 -4" stroke="#3b2f4a" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M16 42 q-8 4 -10 -4" stroke="#FFE0CC" stroke-width="2.8" fill="none" stroke-linecap="round"/>
<path d="M34 42 q8 4 10 -4" stroke="#3b2f4a" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M34 42 q8 4 10 -4" stroke="#FFE0CC" stroke-width="2.8" fill="none" stroke-linecap="round"/>
<path d="M17 38 h16 l4 24 l-4 -3 l-4 3 l-4 -3 l-4 3 l-4 -3 l-4 3z" fill="#5FAD56" {SW}/>
<rect x="17" y="49" width="16" height="3" fill="#8B5E3C"/>
<path d="M14 29 L2 21 L15 25 Z" fill="#FFE0CC" {SW}/><path d="M36 29 L48 21 L35 25 Z" fill="#FFE0CC" {SW}/>
<circle cx="25" cy="29" r="11" fill="#FFE0CC" {SW}/>
<path d="M13 26 Q20 -2 42 4 Q34 8 37 24 Q25 20 13 26Z" fill="#5FAD56" {SW}/>
<path d="M16 23 Q25 19 36 22" stroke="#3E8E3A" stroke-width="1.4" fill="none"/>
<circle cx="42" cy="4" r="3" fill="#E5484D" {SW} stroke-width="1.2"/>
<ellipse cx="21" cy="29" rx="1.6" ry="2" fill="{O}"/><ellipse cx="29" cy="29" rx="1.6" ry="2" fill="{O}"/>
<circle cx="21.5" cy="28.3" r=".6" fill="#fff"/><circle cx="29.5" cy="28.3" r=".6" fill="#fff"/>
<path d="M20 33.5 q5 5 10 0 z" fill="#fff" {SW} stroke-width="1.2"/>
<circle cx="17.5" cy="33" r="2" fill="#FF7F9C" opacity=".5"/><circle cx="32.5" cy="33" r="2" fill="#FF7F9C" opacity=".5"/>
""")

HERMES = _sym("hermes", "0 0 70 90", f"""
<path d="M44 78 q20 2 22 -16 q1 -10 -6 -14" stroke="{O}" stroke-width="9.5" fill="none" stroke-linecap="round"/>
<path d="M44 78 q20 2 22 -16 q1 -10 -6 -14" stroke="#FFFFFF" stroke-width="6.5" fill="none" stroke-linecap="round"/>
<path d="M61 52 q-3 -4 -1 -6" stroke="{O}" stroke-width="7" stroke-linecap="round"/>
<ellipse cx="24" cy="86" rx="7" ry="3.5" fill="#FFFFFF" {SW}/><ellipse cx="42" cy="86" rx="7" ry="3.5" fill="#FFFFFF" {SW}/>
<ellipse cx="33" cy="62" rx="17" ry="24" fill="#FFFFFF" {SW}/>
<ellipse cx="33" cy="66" rx="10" ry="16" fill="#FFF6E8"/>
<rect x="22" y="52" width="22" height="16" rx="2" fill="#2FA36B" {SW} transform="rotate(-6 33 60)"/>
<path d="M33 53 l0 14" stroke="#1E7A4E" stroke-width="1.2" transform="rotate(-6 33 60)"/>
<path d="M27 58 l1.2 2.4 l2.6 .4 l-1.9 1.8 l.5 2.6 l-2.4 -1.3 l-2.3 1.3 l.4 -2.6 l-1.9 -1.8 l2.7 -.4z" fill="#F6C343" transform="rotate(-6 33 60)"/>
<ellipse cx="21" cy="58" rx="4" ry="5" fill="#FFFFFF" {SW}/><ellipse cx="45" cy="57" rx="4" ry="5" fill="#FFFFFF" {SW}/>
<circle cx="21" cy="16" r="5" fill="#FFFFFF" {SW}/><circle cx="21" cy="16" r="2.4" fill="#FFC4DD"/>
<circle cx="45" cy="16" r="5" fill="#FFFFFF" {SW}/><circle cx="45" cy="16" r="2.4" fill="#FFC4DD"/>
<ellipse cx="33" cy="27" rx="15" ry="13" fill="#FFFFFF" {SW}/>
<ellipse cx="33" cy="33" rx="7" ry="5" fill="#FFF6E8"/>
<circle cx="27" cy="25" r="1.8" fill="{O}"/><circle cx="39" cy="25" r="1.8" fill="{O}"/>
<circle cx="27" cy="25" r="5.2" fill="#ffffff" fill-opacity=".25" stroke="#8B5E3C" stroke-width="1.5"/>
<circle cx="39" cy="25" r="5.2" fill="#ffffff" fill-opacity=".25" stroke="#8B5E3C" stroke-width="1.5"/>
<path d="M32 25 q1 -1.4 2 0" stroke="#8B5E3C" stroke-width="1.5" fill="none"/>
<ellipse cx="33" cy="31" rx="2.4" ry="1.8" fill="{O}"/>
<path d="M30.5 34 q1.2 1.6 2.5 0 q1.3 1.6 2.5 0" stroke="{O}" stroke-width="1.1" fill="none" stroke-linecap="round"/>
<path d="M24 32 l-8 -1 M24 34 l-7 2 M42 32 l8 -1 M42 34 l7 2" stroke="#b9aec4" stroke-width=".9" stroke-linecap="round"/>
<circle cx="23" cy="30" r="2" fill="#FF8FB8" opacity=".45"/><circle cx="43" cy="30" r="2" fill="#FF8FB8" opacity=".45"/>
""")

FEE = _sym("fee", "0 0 60 70", f"""
<ellipse cx="17" cy="24" rx="13" ry="9" fill="#CDEFFF" fill-opacity=".85" stroke="#7FB8E8" stroke-width="1.2" transform="rotate(-25 17 24)"/>
<ellipse cx="43" cy="24" rx="13" ry="9" fill="#CDEFFF" fill-opacity=".85" stroke="#7FB8E8" stroke-width="1.2" transform="rotate(25 43 24)"/>
<ellipse cx="19" cy="38" rx="9" ry="6" fill="#E6D4FF" fill-opacity=".85" stroke="#B49AE0" stroke-width="1.2" transform="rotate(20 19 38)"/>
<ellipse cx="41" cy="38" rx="9" ry="6" fill="#E6D4FF" fill-opacity=".85" stroke="#B49AE0" stroke-width="1.2" transform="rotate(-20 41 38)"/>
<path d="M27 54 l-2 9 M33 54 l2 9" stroke="{O}" stroke-width="1.6" stroke-linecap="round"/>
<path d="M30 28 L42 55 Q30 59 18 55 Z" fill="#B07CF0" {SW}/>
<circle cx="24" cy="47" r="1" fill="#fff"/><circle cx="34" cy="43" r="1" fill="#fff"/><circle cx="31" cy="51" r="1" fill="#fff"/>
<path d="M36 36 L48 22" stroke="#C69C6D" stroke-width="1.6" stroke-linecap="round"/>
<path d="M48 16 l1.7 3.6 l3.9 .5 l-2.9 2.7 l.8 3.9 l-3.5 -2 l-3.5 2 l.8 -3.9 l-2.9 -2.7 l3.9 -.5z" fill="#FFD23F" {SW} stroke-width="1"/>
<circle cx="30" cy="12" r="5.5" fill="#FFD166" {SW}/>
<circle cx="30" cy="22" r="8.5" fill="#FFE0CC" {SW}/>
<path d="M21.5 21 q1 -8 8.5 -8 q7.5 0 8.5 8 q-4 -4 -8.5 -4 q-4.5 0 -8.5 4z" fill="#FFD166" {SW} stroke-width="1.2"/>
<circle cx="27" cy="23" r="1.2" fill="{O}"/><circle cx="33" cy="23" r="1.2" fill="{O}"/>
<path d="M27.5 26.5 q2.5 2.5 5 0" stroke="{O}" stroke-width="1.2" fill="none" stroke-linecap="round"/>
<circle cx="25" cy="26" r="1.5" fill="#FF7F9C" opacity=".5"/><circle cx="35" cy="26" r="1.5" fill="#FF7F9C" opacity=".5"/>
<path d="M54 30 l1 2 l2 1 l-2 1 l-1 2 l-1 -2 l-2 -1 l2 -1z M8 52 l.8 1.6 l1.6 .8 l-1.6 .8 l-.8 1.6 l-.8 -1.6 l-1.6 -.8 l1.6 -.8z" fill="#FFD23F"/>
""")

_WOLKE_KREISE = [(42, 62, 26), (72, 42, 30), (108, 46, 28), (132, 66, 22), (86, 72, 28), (24, 74, 16)]


def _wolke(fill):
    rand = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{O}" stroke="{O}" stroke-width="3.2"/>' for x, y, r in _WOLKE_KREISE)
    innen = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>' for x, y, r in _WOLKE_KREISE)
    return rand + innen + f'<rect x="24" y="70" width="110" height="18" fill="{fill}"/>' \
        f'<path d="M16 76 Q16 92 34 92 H126 Q148 90 150 72" fill="{fill}" stroke="{O}" stroke-width="1.6"/>'


WOLKEN = _sym("wolke_grau", "0 0 160 100", _wolke("#A9AFBA") + f"""
<path d="M62 54 q6 -5 12 0 M92 54 q6 -5 12 0" stroke="{O}" stroke-width="2" fill="none" stroke-linecap="round" transform="rotate(180 83 54) translate(0 -4)"/>
<path d="M72 74 q11 -8 22 0" stroke="{O}" stroke-width="2.2" fill="none" stroke-linecap="round"/>
<path d="M66 60 q-3 7 0 9 q3 -2 0 -9z M101 60 q-3 7 0 9 q3 -2 0 -9z" fill="#6FB6F0"/>
<path d="M50 96 q-3 6 0 8 q3 -2 0 -8z M80 98 q-3 6 0 8 q3 -2 0 -8z M112 96 q-3 6 0 8 q3 -2 0 -8z" fill="#6FB6F0"/>
""") + _sym("wolke_froh", "0 0 160 100", _wolke("#FFFFFF") + f"""
<path d="M62 56 q6 -6 12 0 M92 56 q6 -6 12 0" stroke="{O}" stroke-width="2.2" fill="none" stroke-linecap="round"/>
<path d="M70 68 q13 12 26 0 z" fill="#FF8FA3" {SW}/>
<circle cx="58" cy="66" r="5" fill="#FF8FB8" opacity=".55"/><circle cx="108" cy="66" r="5" fill="#FF8FB8" opacity=".55"/>
""")

_KNURZ_BASE = f"""
<ellipse cx="30" cy="104" rx="14" ry="6" fill="#6AA36A" {SW}/><ellipse cx="60" cy="104" rx="14" ry="6" fill="#6AA36A" {SW}/>
<path d="M20 102 Q8 64 28 46 L62 46 Q82 64 70 102 Z" fill="#7FB77E" {SW}/>
<ellipse cx="45" cy="82" rx="16" ry="16" fill="#A6D4A0"/>
<path d="M22 22 l-8 -6 l9 1z M68 22 l8 -6 l-9 1z" fill="#7FB77E" {SW}/>
<circle cx="45" cy="36" r="25" fill="#7FB77E" {SW}/>
<path d="M28 16 l-2 -10 l7 7 l3 -10 l5 9 l4 -10 l4 10 l5 -8 l2 10 l6 -6 l-2 10" fill="#8B5E3C" {SW}/>
<ellipse cx="45" cy="46" rx="10" ry="8" fill="#5E9E5E" {SW}/>
<circle cx="41" cy="44" r="1.3" fill="#3b2f4a" opacity=".5"/><circle cx="49" cy="44" r="1.3" fill="#3b2f4a" opacity=".5"/>
"""
KNURZ = (_sym("knurz_base", "0 0 90 110", _KNURZ_BASE)
         + _sym("knurz", "0 0 90 110", '<use href="#knurz_base" width="90" height="110"/>' + f"""
<path d="M30 28 l10 4 M60 28 l-10 4" stroke="{O}" stroke-width="3" stroke-linecap="round"/>
<circle cx="36" cy="35" r="2.2" fill="{O}"/><circle cx="54" cy="35" r="2.2" fill="{O}"/>
<path d="M36 57 q9 -4 18 0" stroke="{O}" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M39 56 l2 3 l2 -3.4" fill="#fff" {SW} stroke-width="1"/>
<rect x="22" y="64" width="46" height="12" rx="6" fill="#7FB77E" {SW}/>
<path d="M45 64 v12" stroke="{O}" stroke-width="1.2"/>
""")
         + _sym("knurz_lacht", "0 0 90 110", '<use href="#knurz_base" width="90" height="110"/>' + f"""
<path d="M31 34 q5 -5 10 0 M49 34 q5 -5 10 0" stroke="{O}" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<path d="M33 54 q12 18 24 0 z" fill="#C0392B" {SW}/><path d="M38 61 q7 5 14 0 q-7 -3 -14 0z" fill="#FF8FA3"/>
<path d="M28 40 q-5 6 -2 9 q4 -2 2 -9z M62 40 q5 6 2 9 q-4 -2 -2 -9z" fill="#6FB6F0"/>
<path d="M21 62 q-12 -8 -14 -22" stroke="{O}" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M21 62 q-12 -8 -14 -22" stroke="#7FB77E" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M69 62 q12 -8 14 -22" stroke="{O}" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M69 62 q12 -8 14 -22" stroke="#7FB77E" stroke-width="7" fill="none" stroke-linecap="round"/>
<circle cx="31" cy="46" r="3" fill="#FF8FB8" opacity=".5"/><circle cx="59" cy="46" r="3" fill="#FF8FB8" opacity=".5"/>
"""))

BRUMMEL = _sym("brummel", "0 0 44 32", f"""
<ellipse cx="18" cy="8" rx="8" ry="6" fill="#E8F6FF" fill-opacity=".9" stroke="#8fbfe0" stroke-width="1" transform="rotate(-20 18 8)"/>
<ellipse cx="27" cy="7" rx="7" ry="5" fill="#E8F6FF" fill-opacity=".9" stroke="#8fbfe0" stroke-width="1" transform="rotate(20 27 7)"/>
<ellipse cx="20" cy="19" rx="14" ry="10" fill="#FFC93C" {SW}/>
<path d="M14 10 q-2 9 0 18 M21 9 q-2 10 0 20" stroke="{O}" stroke-width="3"/>
<circle cx="34" cy="17" r="7" fill="#4a3c5a" {SW}/>
<circle cx="36" cy="15.5" r="1.4" fill="#fff"/><path d="M34 20 q2 1.6 4 0" stroke="#fff" stroke-width="1" fill="none" stroke-linecap="round"/>
<path d="M35 10 q1 -5 4 -6 M31 10 q-1 -5 1 -7" stroke="{O}" stroke-width="1.1" fill="none" stroke-linecap="round"/>
<path d="M6 20 l-4 1" stroke="{O}" stroke-width="1.4" stroke-linecap="round"/>
""")

BAER = _sym("baer", "0 0 80 90", f"""
<ellipse cx="40" cy="64" rx="28" ry="24" fill="#A0673F" {SW}/>
<ellipse cx="40" cy="70" rx="15" ry="14" fill="#D9A877"/>
<ellipse cx="20" cy="86" rx="9" ry="5" fill="#A0673F" {SW}/><ellipse cx="60" cy="86" rx="9" ry="5" fill="#A0673F" {SW}/>
<circle cx="20" cy="14" r="8" fill="#A0673F" {SW}/><circle cx="20" cy="14" r="4" fill="#D9A877"/>
<circle cx="60" cy="14" r="8" fill="#A0673F" {SW}/><circle cx="60" cy="14" r="4" fill="#D9A877"/>
<circle cx="40" cy="30" r="22" fill="#A0673F" {SW}/>
<ellipse cx="40" cy="38" rx="11" ry="8.5" fill="#D9A877" {SW} stroke-width="1.2"/>
<ellipse cx="40" cy="34" rx="4" ry="3" fill="{O}"/>
<path d="M36 41 q4 3 8 0" stroke="{O}" stroke-width="1.4" fill="none" stroke-linecap="round"/>
<path d="M28 26 q3 -3 6 0 M46 26 q3 -3 6 0" stroke="{O}" stroke-width="2" fill="none" stroke-linecap="round"/>
<circle cx="27" cy="34" r="3" fill="#FF8FB8" opacity=".45"/><circle cx="53" cy="34" r="3" fill="#FF8FB8" opacity=".45"/>
""")

SCHNECKE = _sym("schnecke", "0 0 70 46", f"""
<path d="M6 42 Q4 34 14 34 L56 34 Q66 30 64 20 L60 8" fill="none" stroke="{O}" stroke-width="1.6"/>
<path d="M4 42 Q2 32 16 32 L52 32 Q60 30 60 20 Q60 12 62 8 Q68 10 68 20 Q70 34 60 40 Q56 43 50 43 L8 43 Z" fill="#CFE6B8" {SW}/>
<path d="M60 10 l-3 -8 M65 11 l2 -8" stroke="{O}" stroke-width="1.4" stroke-linecap="round"/>
<circle cx="57" cy="2" r="2" fill="#CFE6B8" {SW} stroke-width="1"/><circle cx="67" cy="3" r="2" fill="#CFE6B8" {SW} stroke-width="1"/>
<circle cx="61" cy="18" r="1.3" fill="{O}"/><path d="M60 24 q3 2 5 0" stroke="{O}" stroke-width="1.1" fill="none" stroke-linecap="round"/>
<circle cx="30" cy="20" r="17" fill="#E9A05C" {SW}/>
<path d="M30 20 m-1 0 a2 2 0 1 1 3 1 a5 5 0 1 1 -8 -3 a9 9 0 1 1 13 9 a13 13 0 1 1 -18 -15" fill="none" stroke="#9C5A26" stroke-width="2" stroke-linecap="round"/>
""")

AMEISE = _sym("ameise", "0 0 30 18", f"""
<path d="M10 10 l-4 6 M15 10 l0 7 M20 10 l4 6 M10 9 l-5 -3 M20 9 l5 -3" stroke="{O}" stroke-width="1.3" stroke-linecap="round" fill="none"/>
<ellipse cx="7" cy="9" rx="6" ry="4.5" fill="#5a3b2e" stroke="{O}"/>
<circle cx="15" cy="9" r="3" fill="#5a3b2e" stroke="{O}"/>
<circle cx="23" cy="8" r="4.2" fill="#5a3b2e" stroke="{O}"/>
<circle cx="25" cy="7" r="1.2" fill="#fff"/>
<path d="M25 4 q2 -4 5 -3 M23 4 q0 -4 3 -4" stroke="{O}" stroke-width="1" fill="none"/>
""")

# ----------------------------------------------------------------- Requisiten

PROPS = "".join([
    _sym("baum", "0 0 60 90", f"""
<path d="M26 88 L27 50 L33 50 L34 88 Z" fill="#9C6B43" {SW}/>
<circle cx="30" cy="30" r="22" fill="#6DBE5B" {SW}/><circle cx="16" cy="42" r="13" fill="#6DBE5B" {SW}/>
<circle cx="44" cy="42" r="13" fill="#6DBE5B" {SW}/><circle cx="30" cy="40" r="16" fill="#6DBE5B"/>
<circle cx="22" cy="24" r="5" fill="#8FD47A" opacity=".8"/>"""),
    _sym("farn", "0 0 100 60", "".join(
        f'<path d="M50 60 Q{50 + dx * .5} {30 - abs(dx) * .1} {50 + dx} {20 + abs(dx) * .4}" stroke="#4E9E48" stroke-width="5" fill="none" stroke-linecap="round"/>'
        for dx in (-46, -30, -14, 0, 14, 30, 46))),
    _sym("pilz", "0 0 40 40", f"""
<path d="M15 38 Q14 26 16 22 H24 Q26 26 25 38 Z" fill="#FFF3DC" {SW}/>
<path d="M2 24 Q4 4 20 4 Q36 4 38 24 Z" fill="#E5484D" {SW}/>
<circle cx="12" cy="14" r="3" fill="#fff"/><circle cx="24" cy="10" r="2.5" fill="#fff"/><circle cx="30" cy="18" r="2.6" fill="#fff"/>"""),
    _sym("blume", "0 0 20 40", f"""
<path d="M10 40 V16" stroke="#4E9E48" stroke-width="2"/><path d="M10 30 q-6 -1 -7 -6 q6 0 7 6z" fill="#6DBE5B"/>
<g fill="currentColor" stroke="{O}" stroke-width="1"><circle cx="10" cy="5" r="4"/><circle cx="15" cy="9" r="4"/>
<circle cx="13" cy="15" r="4"/><circle cx="7" cy="15" r="4"/><circle cx="5" cy="9" r="4"/></g>
<circle cx="10" cy="10" r="3" fill="#FFD23F" stroke="{O}" stroke-width="1"/>"""),
    _sym("tulpe", "0 0 20 40", f"""
<path d="M10 40 V18" stroke="#4E9E48" stroke-width="2"/><path d="M10 34 q-7 -2 -8 -10 q7 2 8 10z" fill="#6DBE5B"/>
<path d="M3 8 L6 13 L10 6 L14 13 L17 8 Q18 20 10 20 Q2 20 3 8Z" fill="#E5484D" {SW} stroke-width="1.2"/>"""),
    _sym("rose", "0 0 60 80", f"""
<path d="M30 80 V36" stroke="#3E8E3A" stroke-width="3"/>
<path d="M30 62 q-16 -2 -18 -14 q14 0 18 14z M30 52 q14 -2 16 -12 q-12 0 -16 12z" fill="#5FAD56" {SW} stroke-width="1.2"/>
<circle cx="30" cy="22" r="20" fill="#E5484D" {SW}/>
<path d="M14 24 q2 14 16 16 q14 -2 16 -16" fill="#C93A3F" stroke="{O}" stroke-width="1.2"/>
<path d="M18 20 q6 -12 14 -8 q8 4 2 12 q-6 6 -10 0 q-2 -6 4 -6" fill="none" stroke="#9E2A2F" stroke-width="1.8" stroke-linecap="round"/>
<circle cx="22" cy="14" r="3" fill="#fff" opacity=".3"/>"""),
    _sym("distel", "0 0 40 60", f"""
<path d="M20 60 V28" stroke="#7a7f88" stroke-width="3"/>
<path d="M20 48 l-12 -6 l4 -2 l-6 -6 l8 2 M20 42 l12 -6 l-4 -2 l6 -6 l-8 2" stroke="#7a7f88" stroke-width="2" fill="none" stroke-linejoin="round"/>
<ellipse cx="20" cy="26" rx="9" ry="8" fill="#9aa0a8" {SW}/>
<path d="M12 20 l-6 -12 M16 18 l-3 -14 M20 17 l0 -15 M24 18 l3 -14 M28 20 l6 -12" stroke="#7a7f88" stroke-width="2.2" stroke-linecap="round"/>
<path d="M14 26 l12 0 M15 30 l10 0 M17 22 l6 0" stroke="#7a7f88" stroke-width="1"/>
<path d="M15 29 q2 -3 4 0 M21 29 q2 -3 4 0" stroke="{O}" stroke-width="1" fill="none" transform="rotate(180 20 28)"/>"""),
    _sym("sonne", "0 0 60 60", "".join(
        f'<path d="M30 30 L{30 + 28 * c:.1f} {30 + 28 * s:.1f}" stroke="#F6C343" stroke-width="4" stroke-linecap="round"/>'
        for c, s in [(1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)])
        + f'<circle cx="30" cy="30" r="17" fill="#FFD23F" {SW}/>'
        f'<path d="M24 28 q2 -2 4 0 M32 28 q2 -2 4 0" stroke="{O}" stroke-width="1.5" fill="none"/>'
        f'<path d="M25 34 q5 5 10 0" stroke="{O}" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
        '<circle cx="21" cy="33" r="2.4" fill="#FF8FA3" opacity=".5"/><circle cx="39" cy="33" r="2.4" fill="#FF8FA3" opacity=".5"/>'),
    _sym("mond", "0 0 60 60", f"""
<path d="M38 4 A27 27 0 1 0 56 44 A22 22 0 1 1 38 4 Z" fill="#FFE9A8" {SW}/>
<path d="M18 30 q3 3 6 0" stroke="{O}" stroke-width="1.5" fill="none" stroke-linecap="round"/>
<path d="M20 38 q4 3 8 0" stroke="{O}" stroke-width="1.4" fill="none" stroke-linecap="round"/>
<circle cx="16" cy="36" r="2.4" fill="#FF8FA3" opacity=".45"/>
<circle cx="24" cy="18" r="2.2" fill="#F4D77E"/><circle cx="14" cy="46" r="1.6" fill="#F4D77E"/>"""),
    _sym("stern", "0 0 20 20", f'<path d="M10 1 l2.6 5.6 l6.1 .7 l-4.5 4.2 l1.2 6 l-5.4 -3 l-5.4 3 l1.2 -6 l-4.5 -4.2 l6.1 -.7z" fill="#FFD23F" {SW} stroke-width="1"/>'),
    _sym("schluessel", "0 0 64 30", f"""
<circle cx="13" cy="15" r="11" fill="currentColor" {SW}/><circle cx="13" cy="15" r="4.5" fill="#fff" {SW} stroke-width="1.2"/>
<rect x="22" y="12" width="38" height="6" rx="2" fill="currentColor" {SW}/>
<path d="M46 18 v7 h5 v-7 M54 18 v5 h4 v-5" fill="currentColor" {SW} stroke-width="1.3"/>
<path d="M8 8 q3 -3 7 -2" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" opacity=".7"/>
<circle cx="13" cy="4" r="0" />"""),
    _sym("funkeln", "0 0 100 100", "".join(
        f'<path transform="translate({x} {y}) scale({s})" d="M0 -10 Q1.5 -1.5 10 0 Q1.5 1.5 0 10 Q-1.5 1.5 -10 0 Q-1.5 -1.5 0 -10Z" fill="currentColor" opacity=".85"/>'
        for x, y, s in [(14, 20, 1), (86, 18, .8), (90, 74, 1.1), (10, 78, .7), (50, 6, .6), (50, 94, .7), (28, 50, .45), (72, 50, .5)])),
    _sym("herz", "0 0 20 18", f'<path d="M10 17 C-6 7 2 -4 10 4 C18 -4 26 7 10 17Z" fill="#FF6B8B" {SW} stroke-width="1.1"/>'),
    _sym("giesskanne", "0 0 64 44", f"""
<path d="M42 22 L62 8" stroke="{O}" stroke-width="7" stroke-linecap="round"/><path d="M42 22 L62 8" stroke="#E5484D" stroke-width="4.4" stroke-linecap="round"/>
<path d="M10 14 h32 l-3 28 h-26 z" fill="#E5484D" {SW}/>
<path d="M10 20 q-10 4 0 16" stroke="{O}" stroke-width="2.4" fill="none"/>
<ellipse cx="26" cy="14" rx="16" ry="3" fill="#C93A3F" {SW}/>
<circle cx="20" cy="28" r="4" fill="#fff" opacity=".35"/>"""),
    _sym("pupswolke", "0 0 50 40", f"""
<g fill="currentColor" fill-opacity=".55" stroke="currentColor" stroke-width="1.2">
<circle cx="15" cy="24" r="10"/><circle cx="28" cy="16" r="12"/><circle cx="38" cy="26" r="9"/><circle cx="25" cy="29" r="9"/></g>
<path d="M18 22 q4 -6 9 -1 q4 4 -1 6" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/>
<path d="M44 8 l1 2 l2 1 l-2 1 l-1 2 l-1 -2 l-2 -1 l2 -1z M6 8 l.8 1.6 l1.6 .8 l-1.6 .8 l-.8 1.6 l-.8 -1.6 l-1.6 -.8 l1.6 -.8z" fill="#FFD23F"/>"""),
    _sym("noten", "0 0 60 50", "".join(
        f'<g transform="translate({x} {y}) rotate({r})"><ellipse cx="0" cy="0" rx="5" ry="3.8" fill="{c}" stroke="{O}" stroke-width="1.2" transform="rotate(-20)"/>'
        f'<path d="M4.5 -1 V-18 q5 2 7 7" stroke="{O}" stroke-width="1.8" fill="none" stroke-linecap="round"/></g>'
        for x, y, r, c in [(8, 44, -10, "#E5484D"), (26, 30, 8, "#F6C343"), (44, 40, -6, "#2F80ED"), (40, 18, 12, "#9B4DCA"), (14, 22, 0, "#36A148")])),
    _sym("fisch", "0 0 56 36", f"""
<path d="M40 18 L56 6 Q52 18 56 30 Z" fill="#F07F1A" {SW}/>
<ellipse cx="24" cy="18" rx="20" ry="13" fill="#F79B3A" {SW}/>
<path d="M22 6 q6 -6 12 0" fill="#F07F1A" {SW} stroke-width="1.2"/>
<path d="M30 10 q4 8 0 16 M24 9 q4 9 0 18" stroke="#E06A0A" stroke-width="1.2" fill="none"/>
<circle cx="12" cy="15" r="3" fill="#fff" {SW} stroke-width="1"/><circle cx="11.5" cy="15" r="1.5" fill="{O}"/>
<path d="M5 21 q3 2 5 0" stroke="{O}" stroke-width="1.2" fill="none" stroke-linecap="round"/>"""),
    _sym("welle", "0 0 100 40", "".join(
        f'<path d="M0 {y} q12.5 -10 25 0 t25 0 t25 0 t25 0 V40 H0 Z" fill="{c}" stroke="{O}" stroke-width="1.4"/>'
        for y, c in [(14, "#7CC6F2"), (24, "#4EA6E6"), (32, "#2F80ED")])),
    _sym("schaukel", "0 0 100 100", f"""
<path d="M0 8 Q50 -2 100 10" stroke="#8B5E3C" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M0 8 Q50 -2 100 10" stroke="#A97A52" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M12 10 q-6 30 4 50 M88 12 q6 30 -4 50 M30 6 q-4 20 2 36 M72 6 q4 20 -2 36" stroke="#6DBE5B" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".8"/>
<path d="M30 7 L26 64 M70 7 L74 64" stroke="#8B5E3C" stroke-width="1.6"/>
<rect x="20" y="62" width="60" height="6" rx="3" fill="#C98B54" {SW}/>"""),
    _sym("feder", "0 0 30 50", f"""
<path d="M24 2 Q2 10 4 44 Q20 30 24 2Z" fill="#FFF3FA" {SW}/>
<path d="M22 6 Q10 24 4 46" stroke="{O}" stroke-width="1.2" fill="none"/>
<path d="M17 14 l-6 2 M14 22 l-6 2 M11 30 l-5 2 M18 16 l3 4 M15 24 l3 4" stroke="#E7A9CE" stroke-width="1.2"/>"""),
    _sym("bohne", "0 0 40 30", "".join(
        f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0 q8 -10 16 0 q-2 6 -8 4 q-6 -2 -8 -4z" fill="#6DBE5B" stroke="{O}" stroke-width="1.2"/>'
        f'<circle cx="11" cy="-2" r="1" fill="#fff"/></g>' for x, y, r in [(4, 14, -10), (18, 22, 15), (14, 8, 30)])),
    _sym("raketenspur", "0 0 100 60", "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".85"/>'
        for x, y, r, c in [(6, 56, 7, "#9B4DCA"), (18, 48, 8, "#4B3FA8"), (32, 40, 9, "#2F80ED"), (46, 32, 9, "#36A148"),
                           (60, 24, 9, "#F6C343"), (74, 16, 8, "#F07F1A"), (88, 8, 7, "#E5484D")])
        + "".join(f'<path transform="translate({x} {y})" d="M0 -5 Q.8 -.8 5 0 Q.8 .8 0 5 Q-.8 .8 -5 0 Q-.8 -.8 0 -5Z" fill="#FFD23F"/>'
                  for x, y in [(10, 36), (40, 54), (70, 40), (26, 22), (90, 26)])),
    _sym("honigtopf", "0 0 40 40", f"""
<path d="M6 12 Q2 36 20 38 Q38 36 34 12 Z" fill="#E9A05C" {SW}/>
<rect x="6" y="8" width="28" height="6" rx="3" fill="#C98B54" {SW}/>
<path d="M8 13 q3 8 6 0 q3 10 6 0 q3 6 6 0 q3 9 6 0" fill="#FFC93C" stroke="{O}" stroke-width="1"/>
<rect x="11" y="20" width="18" height="10" rx="2" fill="#FFF3DC" {SW} stroke-width="1"/>
<path d="M14 25 h12" stroke="#E0A800" stroke-width="2"/>"""),
    _sym("bumerang", "0 0 64 44", f"""
<path d="M6 38 Q28 2 58 6 Q60 12 54 14 Q30 14 14 40 Q8 44 6 38Z" fill="#4B3FA8" {SW}/>
<path d="M14 32 Q30 10 50 9" stroke="#8C82E0" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M2 20 q6 -4 12 -2 M0 28 q5 -2 9 0" stroke="#4B3FA8" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".6"/>"""),
    _sym("sonnemond", "0 0 90 50", "".join(
        f'<path d="M28 25 L{28 + 24 * c:.1f} {25 + 24 * s:.1f}" stroke="#F6C343" stroke-width="3.4" stroke-linecap="round"/>'
        for c, s in [(-1, 0), (-.707, .707), (0, 1), (-.707, -.707), (0, -1), (.6, -.8), (.6, .8)])
        + f'<circle cx="28" cy="25" r="15" fill="#FFD23F" {SW}/>'
        + f'<path d="M66 4 A21 21 0 1 0 82 40 A17 17 0 1 1 66 4 Z" fill="#FFE9A8" {SW}/>'
        + f'<path d="M22 24 q2 -2 4 0 M30 24 q2 -2 4 0" stroke="{O}" stroke-width="1.3" fill="none"/>'
        + f'<path d="M23 30 q5 4 10 0" stroke="{O}" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
        + f'<path d="M55 24 q2.5 2.5 5 0" stroke="{O}" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
        + f'<path d="M41 33 q5 -4 10 0" stroke="#FF6B8B" stroke-width="3" fill="none" stroke-linecap="round"/>'),
    _sym("sternenboot", "0 0 120 90", f"""
<path d="M60 70 V10" stroke="#8B5E3C" stroke-width="3"/>
<path d="M62 12 Q100 22 96 58 Q80 54 62 58 Z" fill="#FFFFFF" {SW}/>
<path d="M58 16 Q30 30 34 58 Q46 54 58 58 Z" fill="#F3E4FB" {SW}/>
<circle cx="80" cy="34" r="3" fill="#FFD23F"/><circle cx="46" cy="40" r="2.4" fill="#FFD23F"/>
<path d="M60 10 l10 4 l-10 4" fill="#E5484D" {SW} stroke-width="1"/>
<path d="M4 58 Q60 98 116 58 Q100 66 60 66 Q20 66 4 58Z" fill="#9B4DCA" {SW}/>
<path d="M14 64 Q60 86 106 64" stroke="#F6C343" stroke-width="2" fill="none"/>
<path d="M10 60 Q-8 48 2 36 Q8 50 22 56Z M110 60 Q128 48 118 36 Q112 50 98 56Z" fill="#DDEBFF" fill-opacity=".9" stroke="#7FB8E8" stroke-width="1.2"/>
<circle cx="30" cy="70" r="2" fill="#FFD23F"/><circle cx="60" cy="76" r="2" fill="#FFD23F"/><circle cx="90" cy="70" r="2" fill="#FFD23F"/>
<path d="M104 56 q4 -4 8 0 l-1 4 h-6z" fill="#F6C343" {SW} stroke-width="1"/>"""),
    _sym("bretter", "0 0 80 30", f"""
<rect x="4" y="18" width="60" height="7" rx="2" fill="#C98B54" {SW} transform="rotate(4 30 20)"/>
<rect x="12" y="10" width="56" height="7" rx="2" fill="#B57A45" {SW} transform="rotate(-8 40 14)"/>
<rect x="20" y="4" width="40" height="7" rx="2" fill="#D9A06A" {SW} transform="rotate(14 40 8)"/>
<path d="M66 24 l6 -10 l3 2 l-6 10z" fill="#8a8f98" {SW} stroke-width="1"/>"""),
    _sym("gedankenblase", "0 0 100 80", f"""
<circle cx="14" cy="76" r="3" fill="#fff" {SW}/><circle cx="22" cy="66" r="5" fill="#fff" {SW}/>
<path d="M20 30 Q14 10 36 10 Q44 0 60 6 Q78 0 86 14 Q100 20 94 36 Q100 52 82 56 Q74 66 56 60 Q42 68 32 58 Q14 58 20 44 Q8 38 20 30Z" fill="#fff" {SW}/>
<use href="#sternenboot" x="30" y="10" width="52" height="40"/>"""),
    _sym("tropfen", "0 0 100 100", f"""
<defs><clipPath id="tropfclip"><circle cx="50" cy="46" r="36"/></clipPath>
<radialGradient id="tropfglanz" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff" stop-opacity=".75"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".1"/><stop offset="1" stop-color="#5aa9e6" stop-opacity=".35"/></radialGradient></defs>
<path d="M2 96 Q30 70 98 92 Q60 104 2 96Z" fill="#6DBE5B" {SW}/>
<path d="M10 95 Q50 86 92 92" stroke="#3E8E3A" stroke-width="1.2" fill="none"/>
<g clip-path="url(#tropfclip)"><rect x="0" y="0" width="100" height="100" fill="#BFE6FF"/>
<circle cx="66" cy="26" r="8" fill="#FFD23F"/><path d="M10 62 Q50 50 92 62 V100 H10Z" fill="#8DCB6A"/>
<use href="#baum" x="20" y="34" width="20" height="30"/><use href="#baum" x="56" y="38" width="16" height="24"/>
<use href="#baum" x="40" y="44" width="12" height="18"/></g>
<circle cx="50" cy="46" r="36" fill="url(#tropfglanz)" stroke="#5aa9e6" stroke-width="1.8"/>
<ellipse cx="36" cy="28" rx="9" ry="5" fill="#fff" opacity=".7" transform="rotate(-30 36 28)"/>"""),
    _sym("regenbogen", "0 0 200 100", "".join(
        f'<path d="M{10 + i * 7} 100 A{90 - i * 7} {90 - i * 7} 0 0 1 {190 - i * 7} 100" stroke="{c}" stroke-width="7.4" fill="none"/>'
        for i, c in enumerate(REGENBOGEN))),
    _sym("ameisenbruecke", "0 0 200 50", "".join(
        f'<use href="#ameise" x="{x - 7}" y="{y - 5}" width="14" height="9" transform="rotate({r} {x} {y})"/>'
        for x, y, r in [(10 + i * 9, 44 - 30 * (1 - ((10 + i * 9 - 100) / 92) ** 2), 0) for i in range(21)])),
])

ALLE_SYMBOLE = LOTTI + PUPSI + FIPS + HERMES + FEE + WOLKEN + KNURZ + BRUMMEL + BAER + SCHNECKE + AMEISE + PROPS

# Seitenverhältnis (Höhe / Breite) jeder Figur
VB = {
    "lotti": (60, 110), "pupsi": (120, 100), "pupsi_grau": (120, 100), "fips": (50, 80), "hermes": (70, 90),
    "fee": (60, 70), "wolke_grau": (160, 100), "wolke_froh": (160, 100), "knurz": (90, 110), "knurz_lacht": (90, 110),
    "brummel": (44, 32), "baer": (80, 90), "schnecke": (70, 46), "ameise": (30, 18), "baum": (60, 90), "farn": (100, 60),
    "pilz": (40, 40), "blume": (20, 40), "tulpe": (20, 40), "rose": (60, 80), "distel": (40, 60), "sonne": (60, 60),
    "mond": (60, 60), "stern": (20, 20), "schluessel": (64, 30), "funkeln": (100, 100), "herz": (20, 18),
    "giesskanne": (64, 44), "pupswolke": (50, 40), "noten": (60, 50), "fisch": (56, 36), "welle": (100, 40),
    "schaukel": (100, 100), "feder": (30, 50), "bohne": (40, 30), "raketenspur": (100, 60), "honigtopf": (40, 40),
    "bumerang": (64, 44), "sonnemond": (90, 50), "sternenboot": (120, 90), "bretter": (80, 30),
    "gedankenblase": (100, 80), "tropfen": (100, 100), "regenbogen": (200, 100), "ameisenbruecke": (200, 50),
}
ZENTRIERT = {"funkeln", "schluessel", "sonne", "mond", "herz", "stern", "fee", "brummel", "pupswolke", "noten", "fisch"}


def figur(name, x, y, w, extra=(), box=200):
    """<use>-Element für eine Figur. x, y, w in Prozent der Szene (y = Fußpunkt)."""
    flip = "flip" in extra
    farbe = next((e for e in extra if e != "flip"), None)
    spiegel = name == "fips_spiegel"
    if spiegel:
        name = "fips"
    if name.startswith("schluessel_"):
        farbe, name = name.split("_", 1)[1], "schluessel"
    vw, vh = VB[name]
    W = w / 100 * box
    H = W * vh / vw
    cx = x / 100 * box
    yb = y / 100 * box
    top = yb - H / 2 if name in ZENTRIERT else yb - H
    color = ""
    if farbe:
        c = "#9aa0a8" if farbe == "grau" else FARBEN.get(farbe, (farbe,))[0]
        color = f' color="{c}"'
    elif name in ("schluessel", "funkeln", "blume", "pupswolke"):
        color = ' color="#FF6FAE"'
    use = f'<use href="#{name}" x="{-W / 2:.2f}" y="0" width="{W:.2f}" height="{H:.2f}"{color}/>'
    if spiegel:
        return (f'<g transform="translate({cx:.2f} {yb:.2f}) scale(1 -1) translate(0 {-H:.2f})" opacity=".42">'
                f'{use}</g>')
    sx = -1 if flip else 1
    return f'<g transform="translate({cx:.2f} {top:.2f}) scale({sx} 1)">{use}</g>'


# ----------------------------------------------------------------- Hintergründe (200 x 200)

def _himmel(id_, oben, unten):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{oben}"/>'
            f'<stop offset="1" stop-color="{unten}"/></linearGradient></defs><rect width="200" height="200" fill="url(#{id_})"/>')


def _boden(farbe="#8DCB6A", hinten="#6FB35A", hoehe=150):
    return (f'<path d="M0 {hoehe - 18} Q60 {hoehe - 40} 120 {hoehe - 20} T200 {hoehe - 26} V200 H0Z" fill="{hinten}"/>'
            f'<path d="M0 {hoehe} Q50 {hoehe - 14} 100 {hoehe - 2} T200 {hoehe - 6} V200 H0Z" fill="{farbe}"/>')


def _wolkchen(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity=".9"><circle cx="0" cy="0" r="8"/>'
            f'<circle cx="10" cy="-4" r="10"/><circle cx="22" cy="0" r="8"/><rect x="0" y="0" width="22" height="8"/></g>')


def _sterne(n, seed=3, ymax=120):
    import random
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, s = r.uniform(4, 196), r.uniform(4, ymax), r.uniform(.5, 1.6)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s:.2f}" fill="#FFF7D6" opacity="{r.uniform(.5, 1):.2f}"/>')
    for _ in range(n // 8):
        x, y = r.uniform(10, 190), r.uniform(8, ymax)
        out.append(f'<use href="#stern" x="{x:.1f}" y="{y:.1f}" width="6" height="6"/>')
    return "".join(out)


def _blumen(seed=5, n=14, y0=160):
    import random
    r = random.Random(seed)
    farben = ["#FF6FAE", "#FFD23F", "#9B4DCA", "#2F80ED", "#E5484D", "#ffffff"]
    return "".join(
        f'<use href="#blume" x="{r.uniform(2, 190):.1f}" y="{r.uniform(y0, 186):.1f}" width="6" height="12" color="{r.choice(farben)}"/>'
        for _ in range(n))


def szene_hintergrund(name):
    tag = _himmel("himmel_tag", "#9ED8F5", "#FFF4E0")
    if name == "wald":
        b = tag + _wolkchen(30, 30) + _wolkchen(140, 22, .8)
        b += "".join(f'<use href="#baum" x="{x}" y="{y}" width="{w}" height="{w * 1.5}"/>'
                     for x, y, w in [(-10, 60, 50), (30, 70, 40), (120, 58, 52), (160, 70, 44), (75, 80, 34)])
        return b + _boden() + _blumen(7, 8, 170)
    if name == "wiese":
        return tag + _wolkchen(24, 34) + _wolkchen(120, 20, .9) + _boden("#9BD46F", "#7CC35A", 146) + _blumen(11, 22, 150)
    if name == "garten":
        b = tag + _wolkchen(140, 26)
        b += '<rect x="0" y="96" width="200" height="40" fill="#5FA34F"/>'
        b += "".join(f'<circle cx="{x}" cy="98" r="14" fill="#5FA34F"/>' for x in range(0, 210, 22))
        b += "".join(f'<path d="M{x} 132 v-22 l3 -4 l3 4 v22" fill="#E8D3B0" stroke="#3b2f4a" stroke-width=".8"/>' for x in range(4, 200, 10))
        b += '<rect x="0" y="118" width="200" height="4" fill="#E8D3B0" stroke="#3b2f4a" stroke-width=".8"/>'
        b += _boden("#8DCB6A", "#8DCB6A", 150)
        b += '<ellipse cx="50" cy="176" rx="40" ry="8" fill="#A8744C"/><ellipse cx="150" cy="178" rx="40" ry="8" fill="#A8744C"/>'
        return b
    if name == "teich":
        b = tag + _wolkchen(20, 24) + _wolkchen(150, 34, .8)
        b += "".join(f'<use href="#baum" x="{x}" y="{y}" width="{w}" height="{w * 1.5}"/>' for x, y, w in [(-12, 64, 44), (156, 60, 50)])
        b += _boden("#8DCB6A", "#6FB35A", 132)
        b += '<ellipse cx="100" cy="166" rx="86" ry="30" fill="#5DB3E6" stroke="#3b2f4a" stroke-width="1.4"/>'
        b += '<ellipse cx="100" cy="166" rx="70" ry="22" fill="#7CC6F2"/>'
        b += '<path d="M40 160 q10 -4 20 0 M120 176 q10 -4 20 0 M80 184 q8 -3 16 0" stroke="#fff" stroke-width="1.4" fill="none" opacity=".7"/>'
        b += '<ellipse cx="30" cy="178" rx="9" ry="3" fill="#4E9E48"/><ellipse cx="168" cy="160" rx="8" ry="3" fill="#4E9E48"/>'
        return b
    if name == "bach":
        b = tag + _wolkchen(150, 24)
        b += "".join(f'<use href="#baum" x="{x}" y="{y}" width="{w}" height="{w * 1.5}"/>' for x, y, w in [(-6, 70, 40), (164, 66, 44)])
        b += _boden("#8DCB6A", "#6FB35A", 140)
        b += ('<defs><linearGradient id="bachgrad" x1="0" x2="1"><stop offset="0" stop-color="#FFB38A"/>'
              '<stop offset=".5" stop-color="#9FD6F5"/><stop offset="1" stop-color="#D8F2FF"/></linearGradient></defs>')
        b += '<path d="M0 156 Q100 148 200 156 V184 Q100 178 0 184Z" fill="url(#bachgrad)" stroke="#3b2f4a" stroke-width="1.2"/>'
        b += '<path d="M150 166 l8 -3 l6 4 l-6 3z M176 172 l8 -3 l6 4 l-6 3z" fill="#fff" opacity=".85"/>'
        b += '<path d="M20 164 q4 -6 8 0 M34 170 q4 -6 8 0" stroke="#fff" stroke-width="1.2" fill="none" opacity=".8"/>'
        b += '<path d="M6 128 Q100 92 194 128" stroke="#8B5E3C" stroke-width="7" fill="none"/>'
        b += '<path d="M6 128 Q100 92 194 128" stroke="#C98B54" stroke-width="4.5" fill="none" stroke-dasharray="7 2"/>'
        b += '<path d="M6 112 Q100 76 194 112" stroke="#8B5E3C" stroke-width="1.4" fill="none"/>'
        b += "".join(f'<path d="M{x} {112 - 36 * (1 - ((x - 100) / 94) ** 2):.1f} v16" stroke="#8B5E3C" stroke-width="1.2"/>' for x in range(16, 190, 16))
        return b
    if name == "see":
        b = tag + _wolkchen(30, 30) + _wolkchen(150, 20, .8)
        b += '<path d="M0 104 Q60 90 120 100 T200 98 V120 H0Z" fill="#7FB89A"/>'
        b += '<rect x="0" y="112" width="200" height="50" fill="#6FB6E8"/>'
        b += '<path d="M10 124 q8 -4 16 0 M60 136 q8 -4 16 0 M120 128 q8 -4 16 0 M160 142 q8 -4 16 0 M90 150 q8 -4 16 0" stroke="#fff" stroke-width="1.4" fill="none"/>'
        b += _boden("#A6D98A", "#A6D98A", 168)
        b += '<path d="M0 172 Q100 160 200 172" stroke="#E8D3B0" stroke-width="6" fill="none"/>'
        return b
    if name == "nacht":
        b = _himmel("himmel_nacht", "#1E1B4B", "#5B4BA0") + _sterne(70, 9)
        b += '<path d="M0 150 Q60 112 120 140 T200 130 V200 H0Z" fill="#2E5E4E"/>'
        b += '<path d="M0 168 Q50 156 100 166 T200 160 V200 H0Z" fill="#3D7A5C"/>'
        return b
    if name == "sterne":
        return (_himmel("himmel_all", "#120F38", "#3B2F86") + _sterne(140, 21, 200)
                + '<ellipse cx="60" cy="150" rx="120" ry="30" fill="#ffffff" opacity=".06" transform="rotate(-20 100 150)"/>')
    if name == "hoehle":
        b = '<rect width="200" height="200" fill="#7A5236"/>'
        b += '<ellipse cx="100" cy="96" rx="96" ry="88" fill="#A8744C"/><ellipse cx="100" cy="100" rx="80" ry="72" fill="#C99466"/>'
        b += '<rect x="18" y="58" width="50" height="5" fill="#7A5236"/><rect x="132" y="52" width="50" height="5" fill="#7A5236"/>'
        b += "".join(f'<rect x="{x}" y="{y}" width="6" height="16" fill="{c}" stroke="#3b2f4a" stroke-width=".6"/>'
                     for x, y, c in [(22, 42, "#E5484D"), (29, 44, "#2F80ED"), (36, 42, "#F6C343"), (43, 45, "#36A148"),
                                     (136, 36, "#9B4DCA"), (143, 38, "#F07F1A"), (150, 36, "#2FA36B"), (157, 39, "#E5484D")])
        b += '<circle cx="100" cy="30" r="22" fill="#FFE7A3" opacity=".35"/><circle cx="100" cy="30" r="8" fill="#FFD23F"/>'
        b += '<path d="M100 0 v22" stroke="#3b2f4a" stroke-width="1.2"/>'
        b += '<path d="M0 168 Q100 154 200 168 V200 H0Z" fill="#8B5E3C"/>'
        b += '<ellipse cx="100" cy="182" rx="70" ry="10" fill="#E5484D" opacity=".7"/><ellipse cx="100" cy="182" rx="56" ry="6" fill="#F6C343" opacity=".6"/>'
        return b
    if name == "schloss":
        b = tag + _wolkchen(150, 30) + _wolkchen(10, 50, .7)
        b += "".join(f'<use href="#baum" x="{x}" y="{y}" width="{w}" height="{w * 1.5}"/>' for x, y, w in [(150, 70, 44), (170, 84, 36)])
        b += _boden()
        turm = [(20, 56, -6, "#F49AC1"), (36, 40, 4, "#9CD3FF"), (52, 30, -3, "#FFE27A"), (68, 44, 7, "#9EE6C9"),
                (84, 34, -8, "#D4B5FF"), (100, 50, 5, "#FFB38A"), (116, 60, -4, "#F49AC1")]
        b += '<rect x="22" y="96" width="104" height="52" fill="#F3EEF8" stroke="#3b2f4a" stroke-width="1.4"/>'
        for x, y, r, c in turm:
            b += (f'<g transform="rotate({r} {x + 6} 120)"><rect x="{x}" y="{y}" width="13" height="{120 - y}" fill="#FFF7FB" stroke="#3b2f4a" stroke-width="1.2"/>'
                  f'<path d="M{x - 3} {y} L{x + 6.5} {y - 18} L{x + 16} {y}Z" fill="{c}" stroke="#3b2f4a" stroke-width="1.2"/>'
                  f'<rect x="{x + 4}" y="{y + 10}" width="5" height="7" rx="2.5" fill="#7FB8E8"/></g>')
        b += '<path d="M64 148 v-22 a10 10 0 0 1 20 0 v22z" fill="#A97A52" stroke="#3b2f4a" stroke-width="1.2"/>'
        b += "".join(f'<rect x="{x}" y="90" width="8" height="7" fill="#F3EEF8" stroke="#3b2f4a" stroke-width="1"/>' for x in range(22, 126, 14))
        return b
    if name == "fluss":
        b = _himmel("himmel_abend", "#6C5BC4", "#FFC2A1") + _sterne(16, 4, 50)
        b += '<path d="M0 116 Q60 104 120 112 T200 108 V130 H0Z" fill="#5E8C6A"/>'
        b += '<rect x="0" y="124" width="200" height="46" fill="#3B3486"/>'
        b += '<path d="M14 136 q8 -4 16 0 M70 150 q8 -4 16 0 M120 140 q8 -4 16 0" stroke="#8C82E0" stroke-width="1.4" fill="none"/>'
        b += '<ellipse cx="176" cy="124" rx="22" ry="7" fill="#7FB77E" stroke="#3b2f4a" stroke-width="1.2"/>'
        b += '<use href="#baum" x="166" y="92" width="20" height="30"/>'
        b += _boden("#7FB77E", "#7FB77E", 176)
        return b
    raise ValueError(name)
