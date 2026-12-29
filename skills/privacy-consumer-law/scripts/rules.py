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


def show(file, wanted, short=False):
    shown = [block.split("\n")[0] if short else block for topic, block in read(file) if topic in wanted]
    title = file.read_text(encoding="utf-8").split("\n", 1)[0].lstrip("# ")
    print(f"## {title}: {', '.join(wanted)}\n")
    print("\n".join(shown) if shown else "Nothing on this in our pages. That is not proof that no rule exists.")
    print()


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
            if other:
                print(f"Left out, law of other states: {', '.join(sorted({name.split('/')[1].upper() for name in other}))}\n")
            wanted, kind = check.get("topics", []), "us" if check["region"] == "us" else "europe"
            for file in pages(places) if wanted else []:
                if file.parent.name == kind:
                    show(file, wanted, options.short)
            cases(check.get("cases", []), places, 2)
        elif one.count("/") > 1:
            print(by_name(one) + "\n")
        elif " " in one:
            print("\n".join(by_label(one)) or f"- NO RULE CALLED «{one}» in the acts of the EU and of the United States")
        else:
            topics.append(one)
    if topics:
        if not places:
            parser.error("a topic needs --in, for example --in it,de,us-ca")
        for file in pages(places):
            show(file, topics, options.short)


if __name__ == "__main__":
    main()
