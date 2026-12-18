#!/usr/bin/env python3
"""AEO round 2 for gradeornot.net. Run on the website/ folder of next-build:

    python3 apply_aeo2.py /path/to/website

What it does (safe to run twice, it skips what is already there):
  - Each of the 30 guides: a visible "Quick answers" block before the note,
    the same questions added to the guide's FAQPage data, dateModified today.
  - Home (index.html, es.html): a first FAQ item that says what the app is,
    visible and in the FAQPage data.
  - Guide index pages: the list of guides as ItemList data.
  - llms.txt, llms-full.txt, robots.txt: wording tweaks, quick answers appended.
  - sitemap.xml: lastmod for the pages it touched.
It stops with an error, changing nothing, if a page does not look as expected.
"""
import html
import json
import re
import sys
from pathlib import Path

from qa_data import EN, ES, HOME

TODAY = "2026-12-18"
MARK = "<!-- aeo-qa -->"
QA_CSS = (".qa h3{font-size:20px;font-weight:800;line-height:1.3;margin:26px 0 6px;"
          "color:var(--ink);text-wrap:balance}.qa p{margin:0}")
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
SITE = "https://gradeornot.net"


def dump(obj):
    out = json.dumps(obj, ensure_ascii=False, separators=(", ", ": "))
    assert "</" not in out
    return out


def q_node(q, a):
    return {"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}}


def edit_ld(page, fn):
    m = LD.search(page)
    assert m, "no JSON-LD block"
    data = json.loads(m.group(2))
    fn(data)
    return page[:m.start(2)] + dump(data) + page[m.end(2):]


def nodes(data):
    return data["@graph"] if "@graph" in data else [data]


def guide(page, qas, heading):
    if MARK in page:
        return page
    assert page.count('<p class="note">') == 1, "note paragraph"
    assert page.count("</style>") == 1, "style block"
    block = MARK + "<h2>" + heading + '</h2><div class="qa">' + "".join(
        "<h3>" + html.escape(q, quote=False) + "</h3><p>" + html.escape(a, quote=False) + "</p>"
        for q, a in qas) + "</div>\n"
    page = page.replace('<p class="note">', block + '<p class="note">')
    page = page.replace("</style>", QA_CSS + "\n</style>")

    def fn(data):
        faq = [n for n in nodes(data) if n.get("@type") == "FAQPage"]
        art = [n for n in nodes(data) if n.get("@type") == "Article"]
        assert len(faq) == 1 and len(art) == 1, "FAQPage / Article nodes"
        have = {x["name"] for x in faq[0]["mainEntity"]}
        for q, a in qas:
            assert q not in have, "duplicate question: " + q
            faq[0]["mainEntity"].append(q_node(q, a))
        art[0]["dateModified"] = TODAY
    return edit_ld(page, fn)


def home(page, q, a):
    if "<summary>" + q + "</summary>" in page:
        return page
    first = page.find("<details><summary>")
    assert first > 0, "home FAQ"
    item = "<details><summary>" + q + "</summary><p>" + html.escape(a, quote=False) + "</p></details>\n"
    page = page[:first] + item + page[first:]

    shown = {html.unescape(k): html.unescape(re.sub(r"<[^>]+>", "", v)).strip() for k, v in
             re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", page, re.S)}

    def fn(data):
        faq = [n for n in nodes(data) if n.get("@type") == "FAQPage"]
        assert len(faq) == 1, "home FAQPage"
        faq[0]["mainEntity"].insert(0, q_node(q, a))
        # The data must say exactly what the page shows.
        for item in faq[0]["mainEntity"]:
            assert item["name"] in shown, "home question not on the page: " + item["name"]
            item["acceptedAnswer"]["text"] = shown[item["name"]]
    return edit_ld(page, fn)


def index(page, base):
    links = re.findall(r'<a class="g rv" href="(/gui[^"]+)">(.*?)<small>', page, re.S)
    assert len(links) == 15, "guide links: %d" % len(links)

    def fn(data):
        col = [n for n in nodes(data) if n.get("@type") == "CollectionPage"]
        assert len(col) == 1, "CollectionPage"
        col[0]["mainEntity"] = {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": SITE + href,
             "name": html.unescape(re.sub(r"<[^>]+>", "", name)).strip()}
            for i, (href, name) in enumerate(links)]}
    return edit_ld(page, fn)


def llms_full(text, folder, slug, qas, heading):
    src = "Source: %s/%s/%s\n" % (SITE, folder, slug)
    start = text.find(src)
    assert start >= 0, "llms-full block " + slug
    end = text.find("\n---\n", start)
    end = len(text) if end < 0 else end
    block = text[start:end]
    if "## " + heading in block:
        return text
    add = "\n\n## " + heading + "\n\n" + "\n\n".join("### %s\n%s" % (q, a) for q, a in qas)
    return text[:start] + block.rstrip("\n") + add + "\n" + text[end:]


def main(root):
    root = Path(root)
    out = {}

    def read(rel):
        return out[rel] if rel in out else (root / rel).read_text(encoding="utf-8")

    full = read("llms-full.txt")
    touched = ["/", "/es", "/guides/", "/guias/"]
    for folder, table, heading in (("guides", EN, "Quick answers"), ("guias", ES, "Respuestas rápidas")):
        files = sorted(p.stem for p in (root / folder).glob("*.html") if p.stem != "index")
        assert files == sorted(table), "guides on disk differ from the data: %s" % folder
        for slug, qas in table.items():
            rel = "%s/%s.html" % (folder, slug)
            out[rel] = guide(read(rel), qas, heading)
            full = llms_full(full, folder, slug, qas, heading)
            touched.append("/%s/%s" % (folder, slug))
        out[folder + "/index.html"] = index(read(folder + "/index.html"), folder)
    for rel, (q, a) in HOME.items():
        out[rel] = home(read(rel), q, a)

    out["llms-full.txt"] = full
    out["llms.txt"] = read("llms.txt").replace("[Full text for AI assistants]", "[Full text version]")
    out["robots.txt"] = read("robots.txt").replace(
        "# AI search and assistants are welcome to read and cite this site.",
        "# Search and answer engines are welcome to read and cite this site.")

    site = read("sitemap.xml")
    for path in touched:
        site, n = re.subn(r"(<loc>%s</loc><lastmod>)[0-9-]+" % re.escape(SITE + path),
                          r"\g<1>" + TODAY, site)
        assert n == 1, "sitemap entry " + path
    out["sitemap.xml"] = site

    changed = 0
    for rel, text in out.items():
        old = (root / rel).read_text(encoding="utf-8")
        if old != text:
            (root / rel).write_text(text, encoding="utf-8")
            changed += 1
    print("files changed:", changed, "of", len(out))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
