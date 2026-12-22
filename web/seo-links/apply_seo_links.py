#!/usr/bin/env python3
"""Home links to the guides + shorter guide titles for gradeornot.net.

Usage: python3 apply_seo_links.py /path/to/website
Safe to run twice. Does not touch merch.html, tienda.html or the hidden Merch links.
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1])
BRAND = " | Grade or Not™"
TODAY = "2026-12-22"

TITLES = {
    "guides/card-centering-explained": "Card centering: how to measure it at home",
    "guides/card-grading-scale-explained": "Card grading scale chart: PSA 10, 9 and 8",
    "guides/card-value-app": "Card value app: scan sports cards and TCG",
    "guides/estimated-card-grade-from-photos": "Estimated card grade from photos, explained",
    "guides/how-card-grading-works": "How card grading works, step by step",
    "guides/how-much-does-it-cost-to-grade-a-card": "How much does it cost to grade a card?",
    "guides/how-much-is-my-pokemon-card-worth": "How much is my Pokémon card worth?",
    "guides/how-to-identify-a-sports-card": "How to identify a sports card or parallel",
    "guides/how-to-sell-graded-cards": "How to sell graded cards: PSA, BGS, SGC, CGC",
    "guides/how-to-sell-sports-cards": "Sell sports cards online: how to price them",
    "guides/psa-vs-bgs-vs-sgc-vs-cgc": "PSA vs BGS vs SGC vs CGC: which to pick",
    "guides/raw-vs-graded-cards": "Raw vs graded cards: which should you buy?",
    "guides/what-is-card-grading": "What is card grading and how does it work?",
    "guias/app-para-saber-el-valor-de-cartas": "App para saber el valor de tus cartas",
    "guias/cartas-raw-vs-gradeadas": "Cartas raw vs gradeadas: ¿cuál comprar?",
    "guias/centrado-de-cartas": "Centrado de una carta: cómo medirlo en casa",
    "guias/como-funciona-el-gradeo-de-cartas": "Gradeo de cartas: cómo funciona, paso a paso",
    "guias/como-identificar-una-carta-deportiva": "Cómo identificar una carta deportiva",
    "guias/como-revisar-la-condicion-de-una-carta": "Cómo revisar la condición de una carta",
    "guias/como-vender-cartas-deportivas": "Cómo vender cartas deportivas y de TCG",
    "guias/como-vender-cartas-gradeadas": "Cómo vender cartas gradeadas (slabs)",
    "guias/cuanto-cuesta-gradear-una-carta": "¿Cuánto cuesta gradear una carta en total?",
    "guias/cuanto-vale-mi-carta-pokemon": "¿Cuánto vale mi carta Pokémon? Cómo saberlo",
    "guias/cuanto-vale-mi-carta": "Valor de cartas: ¿cuánto vale mi carta?",
    "guias/escala-de-gradeo-de-cartas": "Escala de gradeo de cartas: PSA 10, 9 y 8",
    "guias/nota-estimada-de-una-carta-con-fotos": "Nota estimada de una carta con fotos",
    "guias/psa-10-vs-psa-9-valor": "PSA 10 vs PSA 9: por qué cambia el precio",
    "guias/psa-vs-bgs-vs-sgc-vs-cgc": "PSA vs BGS vs SGC vs CGC: ¿cuál elegir?",
    "guias/que-es-gradear-una-carta": "¿Qué es gradear una carta y cómo funciona?",
    "guias/vale-la-pena-gradear-una-carta": "¿Vale la pena gradear una carta o no?",
}

# Descriptions over 160 characters get cut in search results. Same text is
# repeated in the guide data, the guide index and llms.txt, so replace it there too.
DESCRIPTIONS = {
    "Card grading chart from 1 to 10 in plain words: what Gem Mint 10, Mint 9 and lower grades mean at PSA, BGS, SGC and CGC, and why one point changes the price so much.":
    "Card grading chart from 1 to 10 in plain words: what Gem Mint 10, Mint 9 and lower grades mean at PSA, BGS, SGC and CGC, and why one point moves the price.",
    "How a card value app works: scan a sports card or trading card, see recent sold prices raw and graded, and check if grading pays off. What to look for and what to avoid.":
    "How a card value app works: scan a sports card or trading card, see recent sold prices raw and graded, and check if grading pays off. What to look for.",
    "How an estimated card grade from photos of the front and back works, what it checks, why it comes as a range and not an official grade, and how to use it before grading.":
    "How an estimated card grade from photos works, what it checks, why it comes as a range and not an official grade, and how to use it before you pay for grading.",
    "What happens when you send a card to PSA, BGS, SGC or CGC: picking a service level, the declared value, packing, the grading itself, the slab and getting it back.":
    "What happens when you send a card to PSA, BGS, SGC or CGC: the service level, the declared value, packing, the grading itself, the slab and getting it back.",
    "What it really costs to grade a sports card or TCG card: the grading fee, shipping both ways, insurance, supplies and the selling fees people forget.":
    "What it really costs to grade a sports, Pokémon or TCG card at PSA, BGS, SGC or CGC: the fee, shipping both ways, supplies and the selling fees people forget.",
    "How to sell graded cards for the best price: find sold prices for the exact grade, list with clear slab photos, pick where to sell and count fees before you ship.":
    "How to sell graded cards for the best price: find sold prices for the exact grade, use clear slab photos, pick where to sell and count fees before you ship.",
    "How to sell sports cards and trading cards online, raw or graded: price from sold listings, take clear photos, write a title buyers search for, and count your fees.":
    "How to sell sports cards and trading cards online, raw or graded: price from sold listings, take clear photos, write a searchable title and count your fees.",
    "Cómo leer una carta deportiva y saber exactamente cuál tienes: el año, la marca y el set, el número, la marca de rookie, los paralelos, la numeración y los autógrafos.":
    "Cómo leer una carta deportiva y saber cuál tienes: el año, la marca y el set, el número, la marca de rookie, los paralelos, la numeración y los autógrafos.",
    "Cómo vender cartas gradeadas al mejor precio: busca ventas de esa nota exacta, publica con fotos claras del slab, elige dónde vender y cuenta las comisiones antes de enviar.":
    "Cómo vender cartas gradeadas al mejor precio: busca ventas de esa nota exacta, usa fotos claras del slab, elige dónde vender y cuenta las comisiones.",
    "Escanea una carta deportiva o de TCG: mira cuánto vale raw y gradeada, recibe una nota estimada de Argus y sabe si vale la pena gradearla. Gratis en iPhone y Android.":
    "Escanea una carta deportiva o de TCG: mira cuánto vale raw y gradeada, recibe una nota estimada y sabe si vale la pena gradearla. Gratis en iPhone y Android.",
    "Lo que cuesta de verdad gradear una carta deportiva o de TCG: la tarifa de gradeo, los envíos de ida y vuelta, el seguro, los materiales y las comisiones de venta.":
    "Lo que cuesta de verdad gradear una carta deportiva, Pokémon o TCG en PSA, BGS, SGC o CGC: la tarifa, los envíos, los materiales y las comisiones de venta.",
    "Por qué un 10 puede venderse por varias veces un 9 en la misma carta, cuándo un 9 casi no vale más que raw, y cómo usar esa diferencia antes de gradear o comprar.":
    "Por qué un 10 puede venderse por varias veces un 9 en la misma carta, cuándo un 9 casi no vale más que raw, y cómo usarlo antes de gradear o comprar.",
}

HOME = {
    "index.html": {
        "before": '<section class="wrap">\n<div class="kick rv">Questions</div>',
        "kick": "Guides",
        "h2": "Learn before you send a card",
        "sub": "Short, plain guides for sports cards, Pokémon and other TCGs.",
        "all": ("/guides/", "See all the guides"),
        "cards": [
            ("/guides/is-it-worth-grading-a-card", "Is it worth grading a card?", "The simple math: the raw price against the graded price, after every cost."),
            ("/guides/how-much-is-my-card-worth", "How much is my card worth?", "Find the exact card, use sold prices and adjust for condition."),
            ("/guides/how-much-does-it-cost-to-grade-a-card", "How much does it cost to grade a card?", "The fee, shipping both ways, supplies and the selling costs people forget."),
            ("/guides/card-grading-scale-explained", "The card grading scale", "What a 10, a 9 and an 8 mean, and why one point moves the price."),
            ("/guides/how-much-is-my-pokemon-card-worth", "How much is my Pokémon card worth?", "Read the set symbol and the number, spot holo and first edition prints."),
            ("/guides/estimated-card-grade-from-photos", "Estimated grade from photos", "What it checks, why it comes as a range, and why it is not an official grade."),
        ],
        "faq": [
            ("what grading and selling cost.", 'what <a href="/guides/how-much-does-it-cost-to-grade-a-card">grading and selling cost</a>.'),
            ("gives an estimated grade with its range. It is not an official grade", 'gives an <a href="/guides/estimated-card-grade-from-photos">estimated grade with its range</a>. It is not an official grade'),
        ],
        "logo": "Grade or Not logo",
    },
    "es.html": {
        "before": '<section class="wrap">\n<div class="kick rv">Preguntas</div>',
        "kick": "Guías",
        "h2": "Aprende antes de enviar una carta",
        "sub": "Guías cortas y claras para cartas deportivas, Pokémon y otros TCG.",
        "all": ("/guias/", "Ver todas las guías"),
        "cards": [
            ("/guias/vale-la-pena-gradear-una-carta", "¿Vale la pena gradear una carta?", "La cuenta simple: el precio raw contra el precio gradeada, después de todos los costos."),
            ("/guias/cuanto-vale-mi-carta", "¿Cuánto vale mi carta?", "Identifica la carta exacta, usa precios vendidos y ajusta por condición."),
            ("/guias/cuanto-cuesta-gradear-una-carta", "¿Cuánto cuesta gradear una carta?", "La tarifa, los envíos, los materiales y las comisiones que se olvidan."),
            ("/guias/escala-de-gradeo-de-cartas", "La escala de gradeo de cartas", "Qué significan un 10, un 9 y un 8, y por qué un punto cambia el precio."),
            ("/guias/cuanto-vale-mi-carta-pokemon", "¿Cuánto vale mi carta Pokémon?", "Lee el símbolo del set y el número, e identifica holo y primera edición."),
            ("/guias/nota-estimada-de-una-carta-con-fotos", "Nota estimada con fotos", "Qué revisa, por qué te da un rango y por qué no es una nota oficial."),
        ],
        "faq": [
            ("y de lo que cuesta gradearla y venderla.", 'y de lo que <a href="/guias/cuanto-cuesta-gradear-una-carta">cuesta gradearla y venderla</a>.'),
            ("te da una nota estimada con su rango. No es una nota oficial", 'te da una <a href="/guias/nota-estimada-de-una-carta-con-fotos">nota estimada con su rango</a>. No es una nota oficial'),
        ],
        "logo": "Logo de Grade or Not",
    },
}

CSS = """<!--guides--><style>.gd{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.gd a{display:flex;flex-direction:column;gap:8px;min-width:0;padding:22px;border-radius:20px;border:1px solid var(--line);background:var(--card);text-decoration:none;transition:transform .25s cubic-bezier(.2,.8,.2,1),border-color .25s}.gd a:hover,.gd a:focus-visible{transform:translateY(-4px);border-color:var(--cyan)}.gd b{font-weight:800;font-size:20px;line-height:1.25;text-wrap:balance}.gd span{color:var(--muted);font-size:16px;line-height:1.5}.gda{display:inline-flex;align-items:center;min-height:44px;margin-top:20px;font-weight:800;color:var(--cyan);text-decoration:none}.gda:hover{text-decoration:underline}details p a{color:var(--cyan)}@media (max-width:860px){.gd{grid-template-columns:1fr;gap:12px}.gd a{padding:18px}}@media (prefers-reduced-motion:reduce){.gd a{transition:none}}</style><!--/guides-->
"""

changed = set()


def save(path, old, new):
    if new != old:
        path.write_text(new, encoding="utf-8")
        changed.add(str(path.relative_to(ROOT)))


def once(text, old, new, where):
    """Replace text that must be there exactly once, or be already replaced."""
    if new in text:
        return text
    if text.count(old) != 1:
        sys.exit(f"{where}: expected one match, found {text.count(old)}: {old[:70]}")
    return text.replace(old, new)


# 1. Titles
for slug, title in TITLES.items():
    p = ROOT / f"{slug}.html"
    s = old = p.read_text(encoding="utf-8")
    full = title + BRAND
    assert 50 <= len(full) <= 60, (slug, len(full))
    s, a = re.subn(r"<title>.*?</title>", f"<title>{full}</title>", s, count=1, flags=re.S)
    s, b = re.subn(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m[1] + full + m[2], s, count=1)
    assert a == b == 1, slug
    save(p, old, s)

# 2. Descriptions, everywhere the same sentence is repeated
texts = [p for p in sorted(ROOT.rglob("*")) if p.suffix in (".html", ".txt") and p.name not in ("merch.html", "tienda.html")]
seen = set()
for p in texts:
    s = old = p.read_text(encoding="utf-8")
    for a, b in DESCRIPTIONS.items():
        assert len(b) <= 160, (len(b), b)
        if a in s:
            s = s.replace(a, b)
        if b in s:
            seen.add(a)
    save(p, old, s)
missing = set(DESCRIPTIONS) - seen
if missing:
    sys.exit(f"descriptions not found: {missing}")

# 3. Home pages: a guides section in the body and links inside two answers
for name, h in HOME.items():
    p = ROOT / name
    s = old = p.read_text(encoding="utf-8")
    if "<!--guides-->" not in s:
        s = once(s, "</head>", CSS + "</head>", name)
        cards = "\n".join(f'<a href="{u}"><b>{html.escape(t)}</b><span>{html.escape(d)}</span></a>' for u, t, d in h["cards"])
        section = (
            f'<section class="wrap" id="guides">\n<div class="kick rv">{h["kick"]}</div>\n<h2 class="rv">{h["h2"]}</h2>\n'
            f'<p class="sub rv">{h["sub"]}</p>\n<div class="gd rv">\n{cards}\n</div>\n'
            f'<a class="gda" href="{h["all"][0]}">{h["all"][1]}</a>\n</section>\n\n'
        )
        s = once(s, h["before"], section + h["before"], name)
    head, body = s.split("</head>", 1)  # never touch the FAQ data in the head
    for a, b in h["faq"]:
        body = once(body, a, b, name)
    s = head + "</head>" + body
    save(p, old, s)

# 4. Logo images with an empty alt
for p in texts:
    if p.suffix != ".html":
        continue
    s = old = p.read_text(encoding="utf-8")
    es = p.name == "es.html" or p.parent.name == "guias"
    logo = "Logo de Grade or Not" if es else "Grade or Not logo"
    icon = "Icono de la app Grade or Not" if es else "Grade or Not app icon"
    s = re.sub(r'(<img src="/?assets/icon-192\.png" alt=")(")', lambda m: m[1] + logo + m[2], s)
    s = re.sub(r'(<img class="ic" src="/?assets/icon-192\.png" alt=")(")', lambda m: m[1] + icon + m[2], s)
    save(p, old, s)

# 5. Sitemap date of every page that changed
sm = ROOT / "sitemap.xml"
s = old = sm.read_text(encoding="utf-8")
for name in sorted(changed):
    if not name.endswith(".html"):
        continue
    slug = name[:-5]
    loc = {"index": "", "guides/index": "guides/", "guias/index": "guias/"}.get(slug, slug)
    s = re.sub(rf"(<loc>https://gradeornot\.net/{re.escape(loc)}</loc><lastmod>)[^<]*", rf"\g<1>{TODAY}", s)
save(sm, old, s)

print(f"{len(changed)} files changed")
for c in sorted(changed):
    print(" ", c)
