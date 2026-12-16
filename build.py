#!/usr/bin/env python3
"""Erzeugt die Rechtstext-Seiten der Website aus den Markdown-Dateien in texte/.

Aufruf (im Ordner website/):  python3 build.py

Die Texte in texte/*.md sind die veröffentlichten Fassungen. Wer einen Text ändert,
ändert die .md-Datei und lässt danach dieses Skript laufen. Es braucht nur Python 3,
keine Zusatzpakete. Es entfernt Entwurfs-Hinweise, setzt das Stand-Datum ein und
bricht ab, wenn noch ein Platzhalter in [eckigen Klammern] übrig ist.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STAND = "Dezember 2026"

PAGES = [
    # (Quelle, Ordner = Adresse auf der Website, Seitentitel)
    ("impressum.md", "impressum", "Impressum"),
    ("datenschutz.md", "datenschutz", "Datenschutzerklärung"),
    ("nutzungsbedingungen.md", "nutzungsbedingungen", "Nutzungsbedingungen"),
    ("avv.md", "avv", "Vertrag zur Auftragsverarbeitung"),
    ("konto-loeschen.md", "konto-loeschen", "Konto löschen"),
    ("widerruf.md", "widerruf", "Widerrufsbelehrung"),
]


def inline(text: str) -> str:
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"(?<![\"'>/])\b(https://[^\s<)]+[^\s<).,;])", r'<a href="\1">\1</a>', t)
    t = re.sub(r"(?<![\w.>/])(www\.[a-z0-9.-]+\.[a-z]{2,})", r'<a href="https://\1">\1</a>', t)
    t = re.sub(r"\b([\w.+-]+@[\w-]+\.[\w.]+\w)", r'<a href="mailto:\1">\1</a>', t)
    t = t.replace("zaehlfix.de/avv", '<a href="/avv/">zaehlfix.de/avv</a>')
    t = t.replace("zaehlfix.de/widerruf", '<a href="/widerruf/">zaehlfix.de/widerruf</a>')
    t = t.replace("reportaproblem.apple.com", '<a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>')
    return t


def clean(md: str) -> str:
    md = md.replace("[Datum der Veröffentlichung]", STAND)
    out = []
    for block in re.split(r"\n\s*\n", md):
        b = block.strip()
        if b.startswith("**ENTWURF") or b.startswith("Hinweis für Cetin"):
            continue
        out.append(block)
    md = "\n\n".join(out)
    left = re.findall(r"(?<!\])\[[^\]]+\](?!\()", md)
    if left:
        sys.exit(f"Platzhalter übrig: {left}")
    return md


def to_html(md: str) -> tuple[str, str]:
    lines = md.strip().splitlines()
    title = ""
    parts, para, lst, table = [], [], None, []

    def flush_para():
        if para:
            parts.append("<p>" + "<br>\n".join(inline(x) for x in para) + "</p>")
            para.clear()

    def flush_list():
        nonlocal lst
        if lst:
            tag, items = lst
            parts.append(f"<{tag}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{tag}>")
            lst = None

    def flush_table():
        if table:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in table]
            head, body = rows[0], [r for r in rows[1:] if not set("".join(r)) <= set("-: ")]
            h = "".join(f"<th>{inline(c)}</th>" for c in head)
            b = "".join("<tr>" + "".join(f'<td data-label="{html.escape(head[i])}">{inline(c)}</td>' for i, c in enumerate(r)) + "</tr>" for r in body)
            parts.append(f'<div class="tbl"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
            table.clear()

    def flush_all():
        flush_para(); flush_list(); flush_table()

    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            flush_all(); continue
        if line.startswith("|"):
            flush_para(); flush_list(); table.append(line); continue
        flush_table()
        m = re.match(r"^(#{1,3}) (.*)", line)
        if m:
            flush_all()
            lvl = len(m.group(1))
            if lvl == 1 and not title:
                title = m.group(2)
                parts.append(f"<h1>{inline(title)}</h1>")
            else:
                parts.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            continue
        if line.strip() == "---":
            flush_all(); parts.append("<hr>"); continue
        m = re.match(r"^\s*(?:- |(\d+)\. )(.*)", line)
        if m:
            flush_para()
            tag = "ol" if m.group(1) else "ul"
            if lst and lst[0] != tag:
                flush_list()
            if not lst:
                lst = (tag, [])
            lst[1].append(m.group(2)); continue
        if lst and raw.startswith("  "):
            lst[1][-1] += " " + line.strip(); continue
        flush_list()
        para.append(line.strip())
    flush_all()
    return title, "\n".join(parts)


def page(title: str, body: str, path: str) -> str:
    tpl = (ROOT / "assets" / "seite.html").read_text(encoding="utf-8")
    return (tpl.replace("{{TITEL}}", html.escape(title))
               .replace("{{PFAD}}", path)
               .replace("{{INHALT}}", body))


def main():
    for src, folder, title in PAGES:
        md = clean((ROOT / "texte" / src).read_text(encoding="utf-8"))
        _, body = to_html(md)
        out = ROOT / folder / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(title, body, folder), encoding="utf-8")
        print("geschrieben:", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
