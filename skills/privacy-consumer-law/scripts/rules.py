#!/usr/bin/env python3
"""Print only the rules you need, with their quote and link, instead of opening whole pages.

  python3 rules.py CONS-7 --in it,de                 a question of the DPO: what it asks, the articles, the national rules
  python3 rules.py "acts/eu-privacy/GDPR/7(2)"       one rule by name
  python3 rules.py "GDPR 7(2)"                       the same, as the guides write it
  python3 rules.py cancellation renewal --in fr,us-ca   topics, for some places
  python3 rules.py --find "pre-ticked" --in acts,it  words, in the rules of some places
  python3 rules.py cancellation --in it,de --short   one line for each rule, without quotes: to choose which ones to read whole
  python3 rules.py --cases cookies --in it,fr        real cases: who asked, who was punished, who did it right
  python3 rules.py --topics                          the list of topics

Places: it, de, fr … for Europe; us-ca, us-ny … for the states; acts for EU acts and US federal law. Name only the places where the company
operates: the rest is left out, European law included when every place is in the United States. Standard library only, Python 3.8+.
"""
import argparse
import functools
import json
import pathlib
import re
import sys

SKILL = pathlib.Path(__file__).resolve().parent.parent
PAGES = SKILL / "references"
EEA = {"is": "Iceland", "li": "Liechtenstein", "no": "Norway"}
# Acts that reached the EEA Agreement late, or not yet: the pages of the three countries say how each one stands, by its CELEX number.
LATE_ACTS = {
    "AIAct": "32024R1689", "AIAct-recitals": "32024R1689", "DSA": "32022R2065", "DMA": "32022R1925", "DataAct": "32023R2854", "EAA": "32019L0882", "NIS2": "32022L2555",
    "GPSR": "32023R0988", "EHDS": "32025R0327", "RAD": "32020L1828", "Repair": "32024L1799", "CRA": "32024R2847", "PLD": "32024L2853", "CCD2": "32023L2225", "P2B": "32019R1150", "Pay-transparency": "32023L0970", "GDPR-2026-2835": "32026R2835", "GDPR-procedure": "32025R2518",
}
# Articles that a later directive added to an act that already applies there, as the consolidated texts mark them.
LATE_ARTICLES = (
    (re.compile(r"/CRD/(3\(1b\)|6\(1\)\(h\)|11a|16[a-e]\()"), "32023L2673"),
    (re.compile(r"/CRD/(5\(1\)\(e\)-\(ed\)|6\(1\)\((l|la|lb|lc|u)\))"), "32024L0825"),
    (re.compile(r"/UCPD/(2\(o\)|6\(2\)\([de]\)|7\(7\)|Annex-I-point-(2a|4[abc]|10a|23[d-j])$)"), "32024L0825"),
)
# The pages of the countries and those of the states name some subjects differently.
IN_THE_STATES = {
    "renewal": ("auto-renewal",), "cancellation": ("auto-renewal",), "price-change": ("auto-renewal",), "withdrawal": ("cooling-off",), "special-data": ("sensitive-data", "biometrics"),
    "consent-age": ("minors-privacy",), "authorities": ("enforcer",), "privacy-sanctions": ("enforcer",), "unfair-practices": ("consumer-act",), "consumer-sanctions": ("consumer-act",),
    "cookies": ("tracking-notice", "opt-out-signals"), "dpo": ("assessments-officer",), "dpia-list": ("assessments-officer",), "price-reduction": ("pricing",),
}
IN_EUROPE = {there: tuple(one for one, others in IN_THE_STATES.items() if there in others) for others in IN_THE_STATES.values() for there in others}
CHECKS = {one["id"]: one for one in json.loads((SKILL / "dpo/checks.json").read_text(encoding="utf-8"))["checks"]}


def pages(places):
    found = []
    for place in places:
        if place == "acts":
            found += sorted((PAGES / "acts").glob("*.md"))
            continue
        folder, name = ("us", place[3:]) if place.startswith("us-") else ("europe", place)
        file = PAGES / folder / f"{name}.md"
        if not file.is_file():
            sys.exit(f"No page for «{place}». Europe: {', '.join(one.stem for one in sorted((PAGES / 'europe').glob('*.md')))}. States: {', '.join('us-' + one.stem for one in sorted((PAGES / 'us').glob('*.md')))}")
        found.append(file)
    return found


@functools.lru_cache(maxsize=None)
def read(file):
    """The page as (topic, block) pairs: a block is a rule with its indented lines."""
    topic, block, blocks = "", [], []
    for line in re.sub(r'<a id="[^"]*"></a>', "", file.read_text(encoding="utf-8")).split("\n"):
        if line.startswith("## "):
            topic = line[3:].strip()
        elif line.startswith("- "):
            block = [line]
            blocks.append((topic, block))
        elif line.startswith("  ") and block:
            block.append(line)
        else:
            block = []
    return [(topic, "\n".join(block)) for topic, block in blocks]


@functools.lru_cache(maxsize=None)
def by_name(name):
    parts = name.split("/", 2)
    file = PAGES / parts[0] / f"{parts[1]}.md" if len(parts) == 3 else None
    for _, block in read(file) if file and file.is_file() else []:
        if block.split("\n")[0].endswith(f"`{name}`"):
            return block
    return f"- NO RULE NAMED `{name}`"


def by_label(text):
    """«GDPR 7(2)» as the guides write it: every rule of the acts whose name ends like that."""
    act, _, article = text.partition(" ")
    ending = re.compile(rf"`acts/[a-z-]+/{re.escape(act)}/(?:.*[^0-9A-Za-z])?{re.escape(re.sub(r' +', '-', article.strip().replace(',', '')))}(?:-read-with[^`]*)?`$", re.I)
    return [block for file in sorted((PAGES / "acts").glob("*.md")) for _, block in read(file) if ending.search(block.split("\n")[0])]


@functools.lru_cache(maxsize=None)
def subjects(folder):
    """The subjects of the EU acts, of the countries or of the states."""
    if folder == "acts":
        return sorted({topic for file in (PAGES / folder).glob("*.md") for topic, _ in read(file) if topic})
    return sorted(file.stem for file in (PAGES / f"compare-{folder}").glob("*.md"))


def unknown(words, places):
    """Stop at a word that is no subject anywhere: «nothing on this» would sound like «no such law»."""
    everywhere = [one for folder in ("europe", "us", "acts") for one in subjects(folder)]
    wrong = [word for word in words if word not in everywhere]
    if not wrong:
        return
    lines = [f"Not a subject of our pages: {', '.join(wrong)}. This says nothing about the law."]
    for word in wrong:
        near = sorted({one for one in everywhere if word.lower().rstrip("s") in [part.rstrip("s") for part in one.split("-")]})
        lines.append(f"- {word}: " + (f"perhaps {', '.join(near)}; " if near else "") + f"or look for the word: rules.py --find \"{word}\" --in {','.join(places)}")
    lines += [f"Subjects, {title}: {', '.join(subjects(folder))}" for side, folder, title in (("eu", "europe", "Europe"), ("us", "us", "United States")) if side in sides(places)]
    sys.exit("\n".join(lines))


def show(file, wanted, short=False):
    folder = file.parent.name
    names = {one: (one,) if one in subjects(folder) else {"us": IN_THE_STATES, "europe": IN_EUROPE}.get(folder, {}).get(one, ()) for one in wanted}
    here = {name for found in names.values() for name in found}
    shown = [block.split("\n")[0] if short else block for topic, block in read(file) if topic in here]
    title = file.read_text(encoding="utf-8").split("\n", 1)[0].lstrip("# ")
    print(f"## {title}: {', '.join(one if found in ((one,), ()) else f'{one} (here: {chr(44).join(found)})' for one, found in names.items())}\n")
    missing = [one for one, found in names.items() if not found]
    if missing:
        print(f"These pages have no subject called {', '.join(missing)}: look for the words with --find. That is not proof that no rule exists.\n")
    if shown or here:
        print("\n".join(shown) if shown else "Nothing on this in our pages. That is not proof that no rule exists.")
    print()


@functools.lru_cache(maxsize=None)
def not_in_the_eea(place):
    """What the page of Iceland, Liechtenstein or Norway says of the EU acts that do not bind there yet, by CELEX number."""
    found = {}
    for _, block in read(PAGES / "europe" / f"{place}.md"):
        celex = re.search(r"efta\.int/eea-lex/(3\d{4}[A-Z]\d{4})", block)
        if celex and " not " in block.split("\n")[0]:
            found[celex.group(1)] = block.split("\n")[0]
    return found


def eea(names, places):
    """For Iceland, Liechtenstein and Norway: which of these EU rules are not law there yet."""
    lines = []
    for place in [one for one in places if one in EEA]:
        waiting = {}
        for name in names:
            celex = LATE_ACTS.get(name.split("/")[2]) or next((number for pattern, number in LATE_ARTICLES if pattern.search(name)), "") if name.startswith("acts/") else ""
            if celex in not_in_the_eea(place):
                waiting.setdefault(celex, []).append(f"`{name}`")
        lines += [f"- **Not law in {EEA[place]} yet, or only in the older version**: {', '.join(found)}. {not_in_the_eea(place)[celex][2:]}" for celex, found in waiting.items()]
    if lines or any(name.startswith("acts/eu-") for name in names) and set(places) & set(EEA):
        lines.append("- Iceland, Liechtenstein and Norway are in the EEA, not in the EU: an EU act binds there only once it is in the EEA Agreement. Not sure? https://www.efta.int/eea-lex")
    return "\n".join(lines)


def sides(places):
    """Which of the two bodies of law the places need. No place named: both."""
    return {"us" if place.startswith("us-") else "eu" for place in places if place != "acts"} or {"eu", "us"}


def cases(topics, places, most=None):
    """Real cases on some topics: from the places asked for and from the level above them, never from the other countries."""
    wanted = {place.upper() for place in places} | {side.upper() for side in sides(places)}
    for topic in topics:
        file = PAGES / "cases" / f"{topic}.md"
        blocks = read(file) if file.is_file() else []
        near = [one for one in blocks if not places or any(f", {place}, " in one[1].split("\n")[0] for place in wanted)]
        near.sort(key=lambda one: not any(f", {place.upper()}, " in one[1].split("\n")[0] for place in places))
        for kind in dict.fromkeys(kind for kind, _ in near):
            found = [block for title, block in near if title == kind]
            print(f"### {topic}. {kind}\n")
            print("\n".join(found[:most]) + (f"\n\n{len(found) - most} more: rules.py --cases {topic}{' --in ' + ','.join(places) if places else ''}" if most and len(found) > most else "") + "\n")
        if len(near) < len(blocks):
            print(f"{len(blocks) - len(near)} more on {topic} from other places: rules.py --cases {topic}\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", nargs="*")
    parser.add_argument("--in", dest="places", default="")
    parser.add_argument("--find")
    parser.add_argument("--topics", action="store_true")
    parser.add_argument("--short", action="store_true")
    parser.add_argument("--cases", action="store_true")
    options = parser.parse_args()
    places = [one.strip().lower() for one in options.places.split(",") if one.strip()]
    if options.topics:
        for folder in ("europe", "us"):
            print(f"{folder}: " + ", ".join(sorted(one.stem for one in (PAGES / f"compare-{folder}").glob("*.md"))))
        return
    if options.find:
        words, count = options.find.lower(), 0
        for file in pages(places or ["acts"]):
            for topic, block in read(file):
                if words in block.lower():
                    count += 1
                    print(block)
        print(f"\n{count} rules with «{options.find}»")
        return
    if not options.what:
        parser.error("say what: a question, the name of a rule, or a topic")
    if options.cases:
        known = sorted(file.stem for file in (PAGES / "cases").glob("*.md"))
        missing = [one for one in options.what if one not in known]
        if missing:
            sys.exit(f"No cases on {', '.join(missing)}. Topics: {', '.join(known)}")
        cases(options.what, places)
        return
    topics = []
    for one in options.what:
        if one in CHECKS:
            check = CHECKS[one]
            if check.get("region", "eu") not in sides(places):
                print(f"# {one} is a question about {'the United States' if check['region'] == 'us' else 'Europe'}: it does not concern {', '.join(places)}\n")
                continue
            print(f"# {one}. {check['ask']}\n\n- Normally: {check['severity']}\n- Proof: {check['proof']}\n- Broken when: {check['breach']}\n")
            other = [name for name in check["law"] if places and re.match(r"us/", name) and "us-" + name.split("/")[1] not in places]
            print("\n".join(by_name(name) for name in check["law"] if name not in other) + "\n")
            if eea(check["law"], places):
                print("### In the EEA but not in the EU\n\n" + eea(check["law"], places) + "\n")
            if other:
                print(f"Left out, law of other states: {', '.join(sorted({name.split('/')[1].upper() for name in other}))}\n")
            wanted, kind = check.get("topics", []), "us" if check["region"] == "us" else "europe"
            for file in pages(places) if wanted else []:
                if file.parent.name == kind:
                    show(file, wanted, options.short)
            cases(check.get("cases", []), places, 2)
        elif one.count("/") > 1:
            print("\n".join(filter(None, (by_name(one), eea([one], places)))) + "\n")
        elif " " in one:
            print("\n".join(by_label(one)) or f"- NO RULE CALLED «{one}» in the acts of the EU and of the United States")
        else:
            topics.append(one)
    if topics:
        if not places:
            parser.error("a topic needs --in, for example --in it,de,us-ca")
        unknown(topics, places)
        for file in pages(places):
            show(file, topics, options.short)


if __name__ == "__main__":
    main()
