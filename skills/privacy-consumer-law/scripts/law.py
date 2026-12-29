#!/usr/bin/env python3
"""Print one article of a law from its official source, with the link and the date read.

  law.py eu 02011L0083-20260927 11a          EU act (CELEX number), article
  law.py eu 02011L0083-20260927 11a --lang it          any of the 24 languages of the EU
  law.py eu 02011L0083-20260927 all          the whole act, recitals and annexes included
  law.py versions 32011L0083                 consolidated versions of an EU act, newest first
  law.py it "decreto.legislativo:2005-09-06;206" 54-bis     Italian law, text in force today
  law.py usc 15 8403                         United States Code, title and section
  law.py cfr 16 312.5                        Code of Federal Regulations, title and section

Sources: publications.europa.eu, normattiva.it, govinfo.gov, ecfr.gov. Python 3.8+, no packages.
Exit code 1 and "NOT READ" or "NOT FOUND" mean you do not have the text: say so, never guess it.
"""
import csv
import datetime
import gzip
import io
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

TODAY = datetime.date.today().isoformat()
BLOCKS = {"p", "div", "br", "tr", "li", "h1", "h2", "h3", "h4", "h5", "h6", "table", "section", "article", "head", "fp", "pre"}
LANGS = {
    "bg": ("bul", "Член"), "cs": ("ces", "Článek"), "da": ("dan", "Artikel"), "de": ("deu", "Artikel"), "el": ("ell", "Άρθρο"), "en": ("eng", "Article"), "es": ("spa", "Artículo"), "et": ("est", "Artikkel"),
    "fi": ("fin", "artikla"), "fr": ("fra", "Article"), "ga": ("gle", "Airteagal"), "hr": ("hrv", "Članak"), "hu": ("hun", "cikk"), "it": ("ita", "Articolo"), "lt": ("lit", "straipsnis"), "lv": ("lav", "pants"),
    "mt": ("mlt", "Artikolu"), "nl": ("nld", "Artikel"), "pl": ("pol", "Artykuł"), "pt": ("por", "Artigo"), "ro": ("ron", "Articolul"), "sk": ("slk", "Článok"), "sl": ("slv", "Člen"), "sv": ("swe", "Artikel"),
}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        elif tag in BLOCKS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        elif tag in BLOCKS:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(re.sub(r"\s+", " ", data))


def stop(message):
    print(message, file=sys.stderr)
    sys.exit(1)


def fetch(url, headers=None):
    request = urllib.request.Request(url, headers={"User-Agent": "law.py", "Accept-Encoding": "gzip", **(headers or {})})
    try:
        with urllib.request.urlopen(request, timeout=60) as reply:
            body = reply.read()
            if reply.headers.get("Content-Encoding") == "gzip":
                body = gzip.decompress(body)
            return body.decode(reply.headers.get_content_charset() or "utf-8", "replace")
    except (urllib.error.URLError, OSError) as error:
        stop(f"NOT READ: {error} from {url}")


def lines(markup):
    parser = Text()
    parser.feed(markup)
    return [line.strip() for line in "".join(parser.parts).split("\n") if line.strip()]


def show(url, edition, found, wanted):
    if not found:
        stop(f"NOT FOUND: {wanted} ({url})")
    print(f"SOURCE: {url}\nEDITION: {edition}\nREAD: {TODAY}\n\n" + "\n".join(found))


LETTERS = [{"a", "bis", "α", "а"}, {"b", "ter", "β", "б"}, {"c", "quater", "γ", "в"}, {"d", "quinquies", "δ", "г"}, {"e", "sexies", "ε", "д"}, {"f", "septies", "στ", "е"}]


def same(text):
    return re.sub(r"[\s-]", "", text).lower()


def names(article):
    """«11a» is «11 bis» in Spanish, French, Italian and Dutch, «11α» in Greek, «11а» in Bulgarian."""
    number, letter = re.fullmatch(r"(\d*)(.*)", same(article)).groups()
    return {number + one for group in LETTERS if letter in group for one in group} | {same(article)}


def eu(act, article, lang):
    if lang not in LANGS:
        stop(f"NOT READ: --lang is one of {', '.join(LANGS)}")
    code, word = LANGS[lang]
    title = "(?:Airteagal|Article)" if lang == "ga" else word  # the older acts in Irish keep English parts
    url = f"http://publications.europa.eu/resource/celex/{act}"
    page = lines(fetch(url, {"Accept": "application/xhtml+xml,text/html;q=0.9", "Accept-Language": code}))
    edition = "consolidated " + act.rsplit("-", 1)[1] if act.startswith("0") and "-" in act else "as published, without later changes"
    if article == "all":
        return show(url, edition, page, act)
    number = r"(\d+)\s*(?:\.\s?[oº])?[\s.-]*([a-zα-ωа-я]{0,14})\.?"
    heading = re.compile(rf"^(?:{title}\s+{number}|{number}\s+{title})$", re.I)
    end = re.compile(r"^(CHAPTER|TITLE|SECTION|ANNEX|CAPO|TITOLO|SEZIONE|ALLEGATO)\b")
    found, inside, wanted = [], False, names(article)
    for line in page:
        match = heading.match(line)
        if match:
            inside = same("".join(filter(None, match.groups()))) in wanted
        elif end.match(line):
            inside = False
        if inside:
            found.append(line)
    show(url, edition, found, f"{word} {article} in {act}")


def versions(act):
    query = (
        "PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#> "
        f'SELECT DISTINCT ?c WHERE {{ ?b cdm:resource_legal_id_celex "{act}"^^xsd:string . '
        "?w cdm:act_consolidated_consolidates_resource_legal ?b . ?w cdm:resource_legal_id_celex ?c }"
    )
    url = "https://publications.europa.eu/webapi/rdf/sparql?" + urllib.parse.urlencode({"query": query})
    rows = csv.reader(io.StringIO(fetch(url, {"Accept": "text/csv"})))
    found = sorted((row[0] for row in rows if row and row[0].startswith("0" + act[1:] + "-")), reverse=True)
    if not found:
        stop(f"NOT READ: no consolidated version listed for {act}. Say the version was not checked.")
    print("\n".join(found))


def italy(act, article):
    url = f"https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:{act}~art{same(article)}!vig={TODAY}"
    found, inside = [], False
    for line in lines(fetch(url, {"User-Agent": "Mozilla/5.0 law.py"})):
        if re.match(r"Testo in vigore dal", line):
            inside = True
        elif inside and re.match(r"(articolo precedente|articolo successivo|Con il contributo di)", line):
            break
        if inside:
            found.append(line)
    if not any(re.match(rf"\W*art\.?\s*{re.escape(same(article))}(?![0-9a-z])", re.sub(r"(?<=\d)[\s-]+(?=[a-z])", "", line), re.I) for line in found):
        found = []
    show(url, "in force on " + TODAY, found, f"art. {article} of {act}")


def usc(title, section):
    url = f"https://www.govinfo.gov/link/uscode/{title}/{section}?link-type=html"
    page = lines(fetch(url))
    edition = next((line for line in page if line.startswith("United States Code,")), "not stated")
    show(url, edition, page if any(f"§{section}." in line for line in page) else [], f"{title} USC {section}")


def cfr(title, section):
    if "." not in section:
        stop("NOT READ: give one section, such as 312.5")
    titles = json.loads(fetch("https://www.ecfr.gov/api/versioner/v1/titles.json"))["titles"]
    day = next((item["up_to_date_as_of"] for item in titles if str(item["number"]) == title), None)
    if not day:
        stop(f"NOT FOUND: CFR title {title}")
    part = section.split(".")[0]
    page = lines(fetch(f"https://www.ecfr.gov/api/versioner/v1/full/{day}/title-{title}.xml?part={part}&section={section}"))
    url = f"https://www.ecfr.gov/current/title-{title}/section-{section}"
    show(url, "eCFR as of " + day, page if any(section in line for line in page) else [], f"{title} CFR {section}")


def main():
    args = sys.argv[1:]
    lang = "en"
    if "--lang" in args:
        at = args.index("--lang")
        lang = args[at + 1] if at + 1 < len(args) else ""
        del args[at:at + 2]
    if not args or any(not re.fullmatch(r"[A-Za-z0-9.:; -]+", arg) for arg in args):
        print(__doc__)
        sys.exit(2)
    kind, rest = args[0], args[1:]
    if kind == "eu" and len(rest) == 2:
        eu(*rest, lang)
    elif kind == "versions" and len(rest) == 1:
        versions(*rest)
    elif kind in ("it", "usc", "cfr") and len(rest) == 2:
        {"it": italy, "usc": usc, "cfr": cfr}[kind](*rest)
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.stderr.close()
