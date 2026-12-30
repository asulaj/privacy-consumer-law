#!/usr/bin/env python3
"""Check a document before a lawyer sees it, and again before anybody publishes it.

  python3 check.py --blank IT,DE > facts.json                 the form with the facts: fill it first
  python3 check.py --skeleton terms --language it --facts facts.json   an empty document with every section this product needs
  python3 check.py folder-or-files… --facts facts.json [--scan scan.json] [--out report.md]
  python3 check.py privacy-notice.md --facts facts.json --publish clean.md

It finds what is missing, what nobody can prove, what the law forbids and what a reader cannot understand. It cannot tell
whether the document is right for this company: that is the work of a lawyer, and --publish stops until one has read it.
Exit code 0 when it can go on, 1 when it cannot. Standard library only, Python 3.8+.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

SKILL = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
import rules  # noqa: E402

SPEC = json.loads((SKILL / "documents/documents.json").read_text(encoding="utf-8"))
DOCUMENTS = {one["id"]: one for one in SPEC["documents"]}
OFFICIAL = json.loads((SKILL / "documents/official/words.json").read_text(encoding="utf-8"))["words"]
SPOKEN = {"AT": "de", "BE": "nl fr de", "BG": "bg", "HR": "hr", "CY": "el", "CZ": "cs", "DK": "da", "EE": "et", "FI": "fi sv", "FR": "fr", "DE": "de", "GR": "el", "HU": "hu", "IE": "en ga", "IT": "it", "LV": "lv", "LT": "lt", "LU": "fr de lb", "MT": "mt en",
          "NL": "nl", "PL": "pl", "PT": "pt", "RO": "ro", "SK": "sk", "SI": "sl", "ES": "es", "SE": "sv", "IS": "is", "LI": "de", "NO": "no nb nn"}
NOBODY_KNOWS = re.compile(r"^\W*(?:unknown|not known|nobody knows|n/?a|tbd|to be (?:defined|decided|confirmed)|not (?:decided|declared|confirmed)|\?+)\b", re.I)
TAGS = sorted({one["tag"] for one in rules.CHECKS.values()} - {"always"})
MARK = re.compile(r"<!--\s*(.*?)\s*-->", re.S)
HOLE = re.compile(r"\[\[(.+?)\]\]", re.S)
COMPANY = ("name", "address", "email")
NAMES_VENDORS = {"privacy-notice", "register", "us-privacy-policy"}
NAMES_PURPOSES = {"privacy-notice", "register", "retention-schedule", "us-privacy-policy"}
FOR_CHILDREN = {"children-pack"}
UNITS = {
    "day": r"days?|giorn[oi]|tag(?:e|en)?|jours?|días?|dias?|dage?n?", "week": r"weeks?|settiman[ae]|wochen?|semaines?|semanas?|weken|week", "hour": r"hours?|or[ae]|stunden?|heures?|horas?|uur",
    "month": r"months?|mes[ei]|monat(?:e|en|s)?|mois|mes(?:es)?|m[eê]s(?:es)?|maand(?:en)?", "year": r"years?|ann[oi]|jahr(?:e|en|s)?|ans?|années?|años?|anos?|jaar",
    "money": r"€|\$|£|EUR|USD|euros?", "percent": r"%|per ?cent|per cento|prozent|pour cent|por ciento",
}
WORDS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10", "twelve": "12", "fourteen": "14", "thirty": "30", "sixty": "60", "ninety": "90"}
AMOUNT = re.compile(r"(?P<sign>[€$£])\s?(?P<after>\d+(?:[.,]\d+)*)|(?P<figure>\d+(?:[.,]\d+)*)(?:\s?|[- ](?:calendar |working |business |more |full )?)(?:" + "|".join(f"(?P<{name}>(?:{words})(?!\\w))" for name, words in UNITS.items()) + ")", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
HOST = re.compile(r"https?://([\w.-]+)")


def blank(countries):
    return {
        "about": "Every fact has a source: file and line, a document, or the person who said it. What nobody knows goes in «unknown», never in a document as if it were true.",
        "company": {"name": "", "address": "", "email": "", "register_number": "", "vat": "", "eu_representative": "", "data_protection_officer": "", "from": ""},
        "product": {"what": "", "who_uses_it": "", "ages": "", "sells": "", "from": ""},
        "countries": [one.strip().upper() for one in countries.split(",") if one.strip()],
        "tags": [],
        "tags_you_can_use": TAGS,
        "not_tags": [{"tag": "", "why": "the code scanner says so, and it is wrong because …"}],
        "purposes": [{"id": "account", "for": "", "data": "", "basis": "", "interest": "", "optional": False, "keep": "", "from": ""}],
        "vendors": [{"name": "", "does": "", "country": "", "protection": "", "contract": "", "from": ""}],
        "not_vendors": [{"name": "", "why": ""}],
        "numbers": [{"what": "", "is": "", "from": ""}],
        "documents_not_written": [{"id": "", "why": ""}],
        "unknown": [],
    }


def amounts(text):
    """{(figure, unit): the words}: «30 giorni», «30 days» and «thirty days» are the same amount."""
    plain = re.sub(rf"\b({'|'.join(WORDS)})\b(?=[- ]\w)", lambda match: WORDS[match.group(1).lower()], text, flags=re.I)
    found = {}
    for match in AMOUNT.finditer(plain):
        unit = "money" if match.group("sign") else next(name for name in UNITS if match.group(name))
        figure = re.sub(r"[.,](?=\d{3}(?!\d))", "", match.group("after") or match.group("figure")).replace(",", ".")
        found.setdefault((figure[:-3] if figure.endswith(".00") else figure, unit), match.group(0).strip())
    return found


def texts(value):
    """Every text inside the facts, to see where a number or an address comes from."""
    if isinstance(value, dict):
        return " \n ".join(texts(one) for one in value.values())
    if isinstance(value, list):
        return " \n ".join(texts(one) for one in value)
    return str(value)


def tags_of(facts, scan):
    return {"always", *facts.get("tags", []), *(scan or {}).get("tags", [])} - {one.get("tag") for one in facts.get("not_tags", []) if one.get("why")}


def due(spec, tags):
    """The sections this product needs, and those it can leave out."""
    return [(section, not section.get("if") or section["if"] in tags) for section in spec["sections"]]


def places(facts, region):
    kept = []
    for one in facts.get("countries", []):
        american = one.startswith("US-")
        if american == (region == "us"):
            kept.append(one.lower())
    return kept


def national(spec, facts):
    """The national rules that the writer has to read: {(place, topic): [names]}."""
    found = {}
    for place in places(facts, spec["region"]):
        for file in rules.pages([place]):
            for topic, block in rules.read(file):
                name = re.search(r"`([\w./()#,:;+-]+/[^`]+)`$", block.split("\n")[0])
                if topic in spec["topics"] and name:
                    found.setdefault((place, topic), []).append(name.group(1))
    return found


def skeleton(spec, facts, scan, language="en"):
    today = datetime.date.today().isoformat()
    lines = [f"<!-- document: {spec['id']} -->", f"<!-- countries: {', '.join(facts.get('countries', []))} -->", f"<!-- language: {language} -->", "<!-- version: 1 -->", f"<!-- date: {today} -->", "", f"# {spec['title']}", ""]
    for section, needed in due(spec, tags_of(facts, scan)):
        if not needed:
            lines += [f"<!-- {section['id']}: not needed because [[why: nothing in the product is about {section['if']}]] -->", ""]
            continue
        lines += [f"<!-- {section['id']} -->", f"## {section['title']}", ""]
        if section.get("model"):
            lines += [f"<!-- a start, to rewrite with your facts: {section['model']} -->", ""]
        lines += [f"[[{line}]]" for line in section["say"]] + [""]
        if section.get("official") == "here" and language in OFFICIAL:
            form = (SKILL / f"documents/official/withdrawal-{language}.md").read_text(encoding="utf-8").split("\n---\n")[0]
            lines += ["<!-- the official text: fill in the brackets, change nothing else -->", MARK.sub("", form).strip().replace("## ", "### "), ""]
        elif section.get("official"):
            lines += [f"<!-- the official form is in SKILL/documents/official, languages: {', '.join(OFFICIAL)} -->", ""]
    lines += ["<!-- national rules read"]
    for (place, topic), names in sorted(national(spec, facts).items()):
        lines += [f"  {place} {topic}: [[used in which section, or why it does not apply]] ({', '.join(names[:3])}{', …' if len(names) > 3 else ''})"]
    lines += ["-->", "", "<!-- lawyer -->", "## For the lawyer who reads this", "", "This draft was written by a program from the facts of the company. No lawyer has read it yet. Please check, correct and sign it off.", "",
              "- [[the question that worries you most, with the section]]", "- [[a fact that nobody could confirm]]", "- [[a choice between two readings of the law, with the rule]]", "<!-- /lawyer -->"]
    return "\n".join(lines) + "\n"


class Paper:
    def __init__(self, file):
        self.file = pathlib.Path(file)
        self.text = self.file.read_text(encoding="utf-8")
        self.head, self.marks = {}, []
        self.known = {section["id"] for one in SPEC["documents"] for section in one["sections"]}
        for match in MARK.finditer(self.text):
            key, colon, value = match.group(1).partition(":")
            if colon and key.strip() in ("document", "countries", "language", "version", "date", "reviewed by"):
                self.head[key.strip()] = value.strip()
            self.marks.append((match.group(1), match.start(), match.end()))
        lawyer = re.search(r"<!--\s*lawyer\s*-->(.*?)<!--\s*/lawyer\s*-->", self.text, re.S)
        self.lawyer = lawyer.group(1) if lawyer else ""
        self.public = MARK.sub("", self.text.replace(lawyer.group(0), "") if lawyer else self.text)

    def section(self, name):
        """The text of a section, or the reason why it was left out."""
        for index, (mark, _, end) in enumerate(self.marks):
            key, colon, why = mark.partition(":")
            if key.strip() != name:
                continue
            if colon:
                return None, why.strip()
            starts = [start for other, start, _ in self.marks[index + 1:] if other.partition(":")[0].strip() in self.known or other.startswith(("national rules read", "lawyer"))]
            body = self.text[end:starts[0] if starts else len(self.text)]
            return re.sub(r"^\s*#+ .*$", "", MARK.sub("", body), flags=re.M).strip(), ""
        return None, ""

    def rows(self, kind):
        return {mark[2:].strip() for mark, _, _ in self.marks if mark.startswith(kind + ":")}


def line_of(text, position):
    return text.count("\n", 0, position) + 1


def sentences(text):
    plain = re.sub(r"^\s*(?:[#>|].*|(?:[-*—(]|\d+\.)\s*)", "\n\n", text, flags=re.M)
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", plain)
    return [one for one in (re.sub(r"\s+", " ", part).strip() for part in re.split(r"(?<=[.!?])\s+|\n\s*\n", plain)) if len(one.split()) > 3]


def about_facts(facts, scan):
    """What is wrong with the facts themselves. Without them every document is fiction."""
    out = []
    company = facts.get("company", {})
    for key in COMPANY:
        if not company.get(key):
            out.append(("STOP", f"The facts do not say the {key} of the company."))
    if not facts.get("countries"):
        out.append(("STOP", "The facts do not say in which countries the product is offered: half the law depends on it."))
    unknown_tags = set(facts.get("tags", [])) - set(TAGS)
    if unknown_tags:
        out.append(("STOP", f"These tags do not exist: {', '.join(sorted(unknown_tags))}. Use: {', '.join(TAGS)}."))
    for kind, needed in (("purposes", ("id", "for", "data", "basis", "keep", "from")), ("vendors", ("name", "does", "country", "from"))):
        for number, one in enumerate(facts.get(kind, []), 1):
            missing = [key for key in needed if not one.get(key)]
            if missing:
                out.append(("STOP", f"{kind} {one.get('id') or one.get('name') or number}: missing {', '.join(missing)}."))
    for one in facts.get("purposes", []):
        if re.search(r"legitimate|legittimo|berechtigt|légitime|legítimo", one.get("basis", ""), re.I) and not one.get("interest"):
            out.append(("STOP", f"purposes {one.get('id')}: the basis is a legitimate interest, and the interest is not named."))
    for kind in ("purposes", "vendors", "numbers"):
        for one in facts.get(kind, []):
            holes = [key for key, value in one.items() if isinstance(value, str) and NOBODY_KNOWS.match(value)]
            if holes:
                out.append(("FILL", f"{kind} {one.get('id') or one.get('name') or one.get('what')}: nobody knows {', '.join(holes)}. Ask, or leave a hole [[…]] in every document that needs it."))
    for one in facts.get("not_tags", []):
        if one.get("tag") and one.get("why"):
            out.append(("LAWYER", f"The product is said not to be about «{one['tag']}»: {one['why']}"))
    known = {one.get("name", "").lower() for one in facts.get("vendors", []) + facts.get("not_vendors", [])}
    for name in sorted({one["what"].split(" (")[0] for one in (scan or {}).get("findings", []) if one.get("detector") == "vendor"}):
        if not any(part and (part in name.lower() or name.lower() in part) for part in known):
            out.append(("STOP", f"The code uses {name}, and the facts do not mention it. Put it in vendors, or in not_vendors with the reason."))
    for one in facts.get("unknown", []):
        out.append(("LAWYER", f"Nobody could say: {one}"))
    return out


def about(paper, facts, scan):
    """Everything wrong with one document, as (level, words)."""
    out = []
    spec = DOCUMENTS.get(paper.head.get("document"))
    if not spec:
        return [("STOP", f"The first line must say which document this is: <!-- document: … -->, one of {', '.join(DOCUMENTS)}.")]
    for key in ("countries", "language", "version", "date"):
        if not paper.head.get(key):
            out.append(("STOP", f"The head does not say the {key}: <!-- {key}: … -->."))
    if paper.head.get("date") and not re.fullmatch(r"\d{4}-\d\d-\d\d", paper.head["date"]):
        out.append(("STOP", "The date in the head is not written as 2026-12-31."))
    tags = tags_of(facts, scan)

    for section, needed in due(spec, tags):
        body, why = paper.section(section["id"])
        if body is None and why:
            if needed and section.get("if"):
                out.append(("STOP", f"«{section['title']}» was left out ({why}), but the facts or the code say «{section['if']}». If they are wrong, write why in not_tags."))
            elif len(HOLE.sub("", why)) < 15:
                out.append(("STOP", f"«{section['title']}» was left out without a real reason."))
            else:
                out.append(("LAWYER", f"«{section['title']}» was left out: {why}"))
        elif body is None and needed:
            out.append(("STOP", f"Missing: «{section['title']}» <!-- {section['id']} -->. {' '.join(section['say'])} ({', '.join(section['law'][:3])})"))
        elif body is not None and not HOLE.search(body) and len(re.sub(r"\s+", " ", body)) < 30:
            out.append(("STOP" if needed else "READ", f"«{section['title']}» is empty."))

    for match in HOLE.finditer(MARK.sub(lambda mark: " " * len(mark.group(0)) if "national" not in mark.group(0) else mark.group(0), paper.text)):
        out.append(("FILL", f"line {line_of(paper.text, match.start())}: {match.group(1)[:140]}"))

    language = paper.head.get("language", "")[:2].lower()
    for place in [one for one in facts.get("countries", []) if one in SPOKEN and spec["for_public"]]:
        if language and language not in SPOKEN[place].split():
            out.append(("READ", f"The text is in «{language}», and in {place} people read {' or '.join('«' + one + '»' for one in SPOKEN[place].split())}. Translate it before publishing: `rules.py language --in {place.lower()}` says where the law asks for it."))
    for section in [one for one in spec["sections"] if one.get("official")]:
        body, _ = paper.section(section["id"])
        if body is not None and language in OFFICIAL:
            flat = re.sub(r"\W+", " ", body).lower()
            missing = [line for line in OFFICIAL[language]["form"] if re.sub(r"\W+", " ", re.sub(r"\[.*?\]", "", line)).lower().strip() not in flat]
            if missing:
                out.append(("STOP" if section["official"] == "here" else "READ", f"«{section['title']}»: the official withdrawal form is not here as the law prints it" + ("" if section["official"] == "here" else ", so say where people find it") + f". Copy documents/official/withdrawal-{language}.md. First difference: «{missing[0][:90]}»."))

    american = spec["region"] == "us"  # these phrases are judged by EU law: in a document for the United States some do not count, the others are only a doubt
    for one in SPEC["wording"]:
        if american and one.get("region") == "eu":
            continue
        law = "EU law; check the law of the state" if american else ", ".join(one["law"][:2])
        for words in one["words"]:
            for match in re.finditer(words, paper.public, re.I):
                out.append(("STOP" if one["level"] == "stop" and not american else "READ", f"line {line_of(paper.text, paper.text.find(match.group(0)))}: «{' '.join(match.group(0).split())}». {one['why']} ({law})"))

    known = texts({key: value for key, value in facts.items() if key not in ("about", "tags_you_can_use")}).lower()
    from_law = " ".join(" ".join(section["say"]) + " " + section.get("model", "") + " " + " ".join(rules.by_name(name) for name in section["law"]) for section in spec["sections"])
    from_law += " ".join(rules.by_name(name) for names in national(spec, facts).values() for name in names)
    allowed = {**amounts(known), **amounts(from_law)}
    for key, words in amounts(paper.public).items():
        if key not in allowed:
            out.append(("STOP", f"«{words}» is in the document and not in the facts nor in the rules it cites. Where does it come from?"))
    for pattern, what in ((EMAIL, "address"), (HOST, "site")):
        for value in sorted({match.group(1) if pattern is HOST else match.group(0) for match in pattern.finditer(paper.public)}):
            if value.lower().replace("www.", "") not in known and value.lower().replace("www.", "") not in from_law.lower():
                out.append(("STOP", f"The {what} «{value}» is not in the facts. Open it or ask, then add it with its source."))

    if spec["id"] in NAMES_VENDORS:
        for one in facts.get("vendors", []):
            if one.get("name") and one["name"].lower() not in paper.public.lower():
                level = "STOP" if spec["id"] == "register" else "READ"
                out.append((level, f"{one['name']} ({one.get('does', '')}) receives data and is not named."))
    if spec["id"] in NAMES_PURPOSES:
        wanted, written = {one.get("id") for one in facts.get("purposes", [])}, paper.rows("p")
        for name in sorted(filter(None, wanted - written)):
            out.append(("STOP", f"The purpose «{name}» is in the facts and has no row: end the row with <!-- p:{name} -->."))
        for name in sorted(written - wanted):
            out.append(("STOP", f"The row «{name}» is not one of the purposes in the facts."))
        for one in facts.get("purposes", []):
            figure = re.search(r"\d+", one.get("keep", ""))
            row = next((line for line in paper.text.split("\n") if f"p:{one.get('id')} " in line or f"p:{one.get('id')}-" in line), "")
            if figure and row and not re.search(rf"(?<!\d){figure.group(0)}(?!\d)", MARK.sub("", row)):
                out.append(("STOP", f"«{one['id']}» is kept {one['keep']} in the facts, and its row says something else."))

    notes = " ".join(mark for mark, _, _ in paper.marks if mark.startswith("national rules read"))
    for (place, topic), names in sorted(national(spec, facts).items()):
        line = re.search(rf"^\s*{re.escape(place)} {re.escape(topic)}:\s*(.+)$", notes, re.M)
        if not line:
            out.append(("STOP", f"Nothing says that the national rules on {topic} in {place} were read: `rules.py {topic} --in {place}`, then one line in <!-- national rules read … -->."))

    long = [one for one in sentences(paper.public) if len(one.split()) > (20 if spec["id"] in FOR_CHILDREN else 35)]
    for one in long[:6]:
        out.append(("READ", f"{len(one.split())} words in one sentence: «{one[:110]}…»"))
    for match in re.finditer(r"(?:\b[A-ZÀ-Ý]{3,}\b[\s,]*){12,}", paper.public):
        out.append(("READ", f"A block in capitals: «{match.group(0)[:60]}…». Nobody reads it."))

    if paper.head.get("reviewed by"):
        if not re.search(r"\w{2,}.*\d{4}-\d\d-\d\d", paper.head["reviewed by"]):
            out.append(("STOP", "«reviewed by» needs the name of the lawyer and the date: <!-- reviewed by: name, bar or firm, 2026-12-31 -->."))
        elif paper.head.get("date", "") > re.search(r"\d{4}-\d\d-\d\d", paper.head["reviewed by"]).group(0):
            out.append(("STOP", "The document changed after the lawyer read it. It has to be read again."))
    else:
        questions = [one for one in re.findall(r"^\s*(?:[-*]|\d+\.)\s+(.+)$", paper.lawyer, re.M) if not HOLE.search(one)]
        if len(questions) < 3:
            out.append(("STOP", f"The part for the lawyer (<!-- lawyer --> … <!-- /lawyer -->) has {len(questions)} real questions. Write at least three: what worries you, what nobody confirmed, where the law can be read in two ways."))
        for one in questions:
            out.append(("LAWYER", one.strip()))
    return out


def together(papers, facts):
    """What two documents say differently, and what is missing altogether."""
    out, have = [], {one.head.get("document") for one in papers}
    left = {one.get("id"): one.get("why") for one in facts.get("documents_not_written", []) if one.get("why")}
    out += [("LAWYER", f"Not written, on purpose: `{name}`. {why}") for name, why in left.items()]
    versions = {}
    for one in papers:
        versions.setdefault(one.head.get("countries", "").replace(" ", "").upper(), []).append(one.file.name)
    if len(versions) > 1:
        out.append(("READ", "Not all the documents are for the same countries: " + "; ".join(f"{', '.join(names)} for {countries or 'nobody'}" for countries, names in versions.items()) + "."))
    tags = set(facts.get("tags", []))
    regions = {"us" if one.startswith("US-") else "eu" for one in facts.get("countries", [])}
    wanted = {"privacy-notice": "eu" in regions, "rights-replies": "eu" in regions, "retention-schedule": "eu" in regions, "breach-plan": "eu" in regions, "dpo-decision": "eu" in regions, "register": "eu" in regions, "processor-agreement": "eu" in regions and bool(facts.get("vendors")),
              "us-privacy-policy": "us" in regions, "terms": "eu" in regions and "sells" in tags, "withdrawal-pack": "eu" in regions and "sells" in tags, "cookie-notice": "eu" in regions and bool({"device", "tracking"} & tags),
              "consent-texts": "eu" in regions and bool({"consent", "marketing", "health"} & tags), "impact-assessment": "eu" in regions and bool({"health", "biometrics", "profiling"} & tags), "ai-notice": "eu" in regions and "ai" in tags, "children-pack": "eu" in regions and "minors" in tags,
              "content-rules": "eu" in regions and "hosts-content" in tags, "subscription-messages": "eu" in regions and "subscription" in tags, "us-subscription-terms": "us" in regions and "subscription" in tags, "us-health-policy": "us" in regions and "health" in tags, "business-terms": "eu" in regions and "marketplace" in tags}
    for name, needed in wanted.items():
        if needed and name not in have and name not in left:
            out.append(("READ", f"Not here: {DOCUMENTS[name]['title']} (`{name}`). {DOCUMENTS[name]['when']}"))
    return out


TITLES = {"STOP": "Wrong or missing", "FILL": "Still to fill", "READ": "Read again", "LAWYER": "For the lawyer"}


def report(results):
    lines, stops, holes = [], 0, 0
    for name, found in results:
        lines += [f"## {name}", ""]
        for level, title in TITLES.items():
            items = list(dict.fromkeys(words for one, words in found if one == level))
            if items:
                lines += [f"**{title}: {len(items)}**", ""] + [f"- {one}" for one in items] + [""]
            stops, holes = stops + (len(items) if level == "STOP" else 0), holes + (len(items) if level == "FILL" else 0)
        if not found:
            lines += ["Nothing found.", ""]
    if stops or holes:
        verdict = f"NOT READY. {stops} things are wrong or missing, {holes} are still to fill."
    else:
        verdict = "READY FOR THE LAWYER. This program found nothing more. It does not know the law of your case: a lawyer does."
    return f"# {verdict}\n\n" + "\n".join(lines), not (stops or holes)


def clean(paper):
    lawyer = re.compile(r"<!--\s*lawyer\s*-->.*?<!--\s*/lawyer\s*-->", re.S)
    return re.sub(r"\n{3,}", "\n\n", MARK.sub("", lawyer.sub("", paper.text))).strip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("papers", nargs="*")
    parser.add_argument("--blank", metavar="COUNTRIES")
    parser.add_argument("--skeleton", metavar="DOCUMENT", choices=sorted(DOCUMENTS))
    parser.add_argument("--language", default="en", help="of the skeleton: it, de, fr …")
    parser.add_argument("--facts")
    parser.add_argument("--scan")
    parser.add_argument("--out")
    parser.add_argument("--publish", metavar="FILE")
    options = parser.parse_args()
    if options.blank:
        print(json.dumps(blank(options.blank), ensure_ascii=False, indent=2))
        return
    if not options.facts:
        parser.error("--facts is missing: start with --blank IT,DE > facts.json. A document without facts is fiction.")
    facts = json.loads(pathlib.Path(options.facts).read_text(encoding="utf-8"))
    scan = json.loads(pathlib.Path(options.scan).read_text(encoding="utf-8")) if options.scan else None
    if options.skeleton:
        print(skeleton(DOCUMENTS[options.skeleton], facts, scan, options.language), end="")
        return
    files = [file for one in options.papers for file in (sorted(pathlib.Path(one).glob("*.md")) if pathlib.Path(one).is_dir() else [one])]
    papers = [paper for paper in map(Paper, files) if paper.head.get("document") or len(files) == 1]
    if not papers:
        parser.error("no document to check: each one starts with <!-- document: … -->")
    results = [("The facts", about_facts(facts, scan)), *((paper.file.name, about(paper, facts, scan)) for paper in papers)]
    if len(papers) > 1:
        results.append(("All together", together(papers, facts)))
    text, good = report(results)
    if options.out:
        pathlib.Path(options.out).write_text(text, encoding="utf-8")
        print(text.split("\n", 1)[0].lstrip("# "))
    else:
        print(text)
    if options.publish:
        if len(papers) != 1:
            parser.error("--publish takes one document at a time")
        if not good or not papers[0].head.get("reviewed by"):
            print("NOT PUBLISHED. " + ("Fix what is above first." if not good else "No lawyer has read it: add <!-- reviewed by: name, bar or firm, date --> only when it is true."), file=sys.stderr)
            sys.exit(1)
        pathlib.Path(options.publish).write_text(clean(papers[0]), encoding="utf-8")
        print(f"Clean copy in {options.publish}. Read by {papers[0].head['reviewed by']}, says the person who wrote it here: this program cannot check that.")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
