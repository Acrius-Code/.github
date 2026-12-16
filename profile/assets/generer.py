"""Génère les visuels SVG de la page de profil ACRIUS.

Usage : python3 profile/assets/generer.py
Aucune dépendance. Les SVG contiennent du texte, pas des pixels : ils pèsent
quelques kilo-octets et restent nets à toutes les tailles.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

ICI = Path(__file__).resolve().parent
TITRE = "Avenir Next,Avenir,Century Gothic,Futura,Segoe UI,system-ui,sans-serif"
TEXTE = "system-ui,-apple-system,Segoe UI,Roboto,Helvetica Neue,Arial,sans-serif"
DEGRADE = '<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#e08aa3"/><stop offset="1" stop-color="#9a7bd0"/></linearGradient>'

THEMES = {
    "sombre": {"fond": "#0f1b2d", "texte": "#f8fafc", "doux": "#cbd5e1", "point": "#2a3a58", "vert": "#5eead4"},
    "clair": {"fond": "#f8fafc", "texte": "#0f1b2d", "doux": "#475569", "point": "#d8dfe9", "vert": "#0d7a63"},
}


def banniere(theme: str) -> str:
    c = THEMES[theme]
    metiers = ["Schéma directeur SI", "Empreinte carbone du SI", "Audit et Label NR"]
    lignes = "".join(
        f'<text x="950" y="{104 + 40 * i}" class="m" style="animation-delay:{0.9 + 0.15 * i:.2f}s">{escape(m)}</text>'
        for i, m in enumerate(metiers))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 320" role="img" aria-labelledby="t">
<title id="t">ACRIUS : architecture SI et numérique responsable, depuis Nice</title>
<defs>{DEGRADE}<pattern id="p" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{c['point']}"/></pattern></defs>
<style>
.l{{stroke-dasharray:360;animation:trace 1.1s cubic-bezier(.6,0,.2,1) .2s backwards}}
.m{{animation:apparait .6s ease-out backwards}}
@keyframes trace{{from{{stroke-dashoffset:360}}to{{stroke-dashoffset:0}}}}
@keyframes apparait{{from{{opacity:0}}to{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.l,.m{{animation:none}}}}
text{{font-family:{TITRE}}}
.m{{font-size:21px;fill:{c['doux']}}}
</style>
<rect width="1280" height="320" fill="{c['fond']}"/>
<rect x="900" width="380" height="320" fill="url(#p)"/>
<path class="l" d="M120 236 172 84l52 152" fill="none" stroke="url(#g)" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<text x="268" y="160" fill="{c['texte']}" font-size="72" font-weight="600" letter-spacing="10">ACRIUS</text>
<text x="270" y="212" fill="{c['doux']}" font-size="22">Architecture SI et numérique responsable, depuis Nice</text>
<rect x="270" y="238" width="120" height="4" rx="2" fill="url(#g)"/>
{lignes}
<text x="950" y="224" class="m" style="animation-delay:1.35s;fill:{c['vert']}">Outils open source</text>
</svg>
"""


CHIFFRES = [
    ("20 ans", "d'architecture SI"),
    ("128", "règles SQL sourcées"),
    ("498", "courtiers en données"),
    ("32", "cibles ONR priorisées"),
    ("18", "fiches d'architecture"),
]


def chiffres(theme: str) -> str:
    c = THEMES[theme]
    largeur, pas = 1280, 256
    blocs = []
    for i, (valeur, legende) in enumerate(CHIFFRES):
        x = pas * i + pas // 2
        sep = f'<rect x="{pas * i}" y="34" width="1" height="72" fill="{c["point"]}"/>' if i else ""
        blocs.append(
            f'{sep}<text x="{x}" y="78" text-anchor="middle" font-family="{TITRE}" font-size="40" font-weight="600" fill="url(#g)">{escape(valeur)}</text>'
            f'<text x="{x}" y="108" text-anchor="middle" font-family="{TEXTE}" font-size="16" fill="{c["doux"]}">{escape(legende)}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largeur} 140" role="img" aria-labelledby="t">
<title id="t">{escape(", ".join(f"{v} {l}" for v, l in CHIFFRES))}</title>
<defs>{DEGRADE}</defs>
<rect width="{largeur}" height="140" rx="16" fill="{c['fond']}"/>
{"".join(blocs)}
</svg>
"""


# (fichier, domaine, nom, lignes de description, chiffre, légende du chiffre, licence)
CARTES = [
    ("gpc-onr", "Pilotage numérique responsable", "GPC-ONR",
     ["Par quelles cibles des Objectifs du", "Numérique Responsable commencer ?", "La grille classe vos priorités."],
     "32", "cibles", "EUPL-1.2 · CC BY 4.0"),
    ("bp-air", "Architecture responsable", "BP-AIR",
     ["Les bonnes pratiques du groupe", "Architecture responsable de l'INR,", "publiées en site web."],
     "18", "fiches", "CC BY-SA 4.0"),
    ("green-sql", "Écoconception du code", "green-sql",
     ["Audite SQL, PL/SQL, index et schémas,", "classe par gain réel et corrige", "sans changer le résultat."],
     "128", "règles", "CeCILL-2.1"),
    ("green-skills", "Écoconception du code", "green-claude · codex · vibe",
     ["Apprennent la sobriété à Claude Code,", "Codex et Mistral Vibe : RGESN, GR491", "et sobriété des tokens."],
     "3", "assistants", "Apache-2.0 · CC BY 4.0"),
    ("libroubli", "Données personnelles", "libroubli",
     ["Fait effacer vos données chez les", "courtiers, au nom du RGPD et du CCPA,", "depuis votre propre messagerie."],
     "498", "courtiers", "EUPL-1.2"),
    ("moderncmms", "Maintenance industrielle", "ModernCMMS",
     ["GMAO auto-hébergée. Les techniciens", "saisissent leurs bons de travail", "sans réseau."],
     "", "", "AGPL-3.0"),
]


def carte(domaine: str, nom: str, description: list[str], chiffre: str, legende: str, licence: str) -> str:
    gros = "" if not chiffre else (
        f'<text x="572" y="96" text-anchor="end" font-family="{TITRE}" font-size="56" font-weight="600" fill="url(#g)">{escape(chiffre)}</text>'
        f'<text x="572" y="122" text-anchor="end" font-family="{TEXTE}" font-size="14" fill="#94a3b8">{escape(legende)}</text>')
    lignes = "".join(
        f'<text x="28" y="{120 + 22 * i}" font-family="{TEXTE}" font-size="15" fill="#cbd5e1">{escape(l)}</text>'
        for i, l in enumerate(description))
    taille_nom = 30 if len(nom) <= 14 else 22
    largeur_chip = 16 + 7.4 * len(licence)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" role="img" aria-labelledby="t">
<title id="t">{escape(nom)} : {escape(" ".join(description))} Licence {escape(licence)}.</title>
<defs>{DEGRADE}<clipPath id="c"><rect width="600" height="240" rx="16"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="600" height="240" fill="#0f1b2d"/><rect width="600" height="6" fill="url(#g)"/></g>
<text x="28" y="44" font-family="{TEXTE}" font-size="14" fill="#5eead4">{escape(domaine)}</text>
<text x="28" y="84" font-family="{TITRE}" font-size="{taille_nom}" font-weight="600" fill="#f8fafc">{escape(nom)}</text>
{lignes}
{gros}
<rect x="28" y="196" width="{largeur_chip:.0f}" height="26" rx="13" fill="none" stroke="#475569"/>
<text x="{28 + largeur_chip / 2:.0f}" y="214" text-anchor="middle" font-family="{TEXTE}" font-size="13" fill="#cbd5e1">{escape(licence)}</text>
</svg>
"""


def main() -> None:
    for theme in THEMES:
        (ICI / f"banniere-{theme}.svg").write_text(banniere(theme), encoding="utf-8")
        (ICI / f"chiffres-{theme}.svg").write_text(chiffres(theme), encoding="utf-8")
    for fichier, *champs in CARTES:
        (ICI / f"carte-{fichier}.svg").write_text(carte(*champs), encoding="utf-8")


if __name__ == "__main__":
    main()
