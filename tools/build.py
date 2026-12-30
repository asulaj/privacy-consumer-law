#!/usr/bin/env python3
"""Write the skill's reference pages from the data files. The pages are never edited by hand.

  python3 tools/build.py            write skills/privacy-consumer-law/references/
  python3 tools/build.py --check    fail if the pages do not match the data
"""
import json
import pathlib
import re
import sys
import unicodedata

from check import CASE_TOPICS

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/privacy-consumer-law"
OUT = SKILL / "references"
TOPICS = json.loads((ROOT / "tools/topics.json").read_text())
FOLDERS = {"acts": "EU acts and US federal law", "europe": "EU and EEA countries", "us": "US states"}
TRUST = {
    "official": "official text", "official-translation": "official translation", "court": "court", "regulator": "authority",
    "private-consolidated": "private copy of the text", "secondary": "**secondary source, law not read**",
}


def cell(text):
    return re.sub(r"\s+", " ", str(text)).replace("|", "\\|").replace("](", "]\\(").strip()


def state(item):
    status = item["status"]
    return "" if status == "in force" else f" **[{status}]**"


NICKNAMES = {"2016/679": "GDPR", "2002/58": "ePrivacy", "2011/83": "CRD", "2005/29": "UCPD", "93/13": "UTD", "2019/770": "DCD", "2019/771": "SGD", "98/6": "PID", "2000/31": "ECD", "2022/2065": "DSA", "2019/1150": "P2B", "2023/2854": "DataAct",
             "2024/1689": "AIAct", "2017/745": "MDR", "2024/2847": "CRA", "2025/327": "EHDS", "2019/882": "EAA", "910/2014": "eIDAS", "2015/2366": "PSD2", "2022/2555": "NIS2", "2006/123": "Services", "593/2008": "RomeI", "1215/2012": "BrusselsI"}

# Words of the law's name -> its short name, for acts whose number says nothing to a reader. The first that matches wins.
SPOKEN = [
    ("transparency obligations of Article 50", "Guidelines-Art50"), ("Guidelines on prohibited AI", "Guidelines-bans"), ("definition of an AI system", "Guidelines-definition"),
    ("providers of general-purpose AI models", "Guidelines-models"), ("DRAFT guidelines on high-risk", "DRAFT-high-risk"), ("DRAFT addendum", "DRAFT-images"),
    ("answers on AI literacy", "FAQ-literacy"), ("Code of Practice on transparency", "Code-AI-content"), ("AI Act Service Desk", "AI-Service-Desk"),
    ("market surveillance authorities under the AI", "AI-authorities"), ("2026/1744", "AI-Omnibus"), ("Payment Services Regulation", "PSR"), ("Digital Markets Act", "DMA"),
    ("Digital Fairness Act", "DFA-proposal"), ("EU KIDS Act", "EU-KIDS-proposal"), ("Council mandate 14756/26", "Omnibus-Council"), ("Digital Omnibus", "Omnibus-proposal"),
    ("on repair of goods", "Repair"), ("repair of goods", "Repair"), ("geo-blocking", "Geoblocking"), ("general product safety", "GPSR"), ("Product Liability", "PLD"), ("Audiovisual Media", "AVMSD"),
    ("representative actions", "RAD"), ("2025/2647", "ADR-2025"), ("alternative dispute resolution", "ADR"), ("2023/2225", "CCD2"), ("2019/1152", "Working-conditions"), ("2023/970", "Pay-transparency"),
    ("260/2012", "SEPA"), ("SEPA Direct Debit Core", "SDD-Core"), ("EPC Clarification Paper", "EPC132-17"), ("EBA Q&A", None),
    ("Berman v.", "Berman"), ("Chabolla v.", "Chabolla"), ("Oberstein v.", "Oberstein"), ("Meyer v. Uber", "Meyer"), ("Godun v.", "Godun"), ("Bradford v.", "Bradford"),
    ("Guidelines on Art. 28(4) DSA", "Guidelines-DSA28"), ("2026/2835", "GDPR-2026-2835"), ("2025/2518", "GDPR-procedure"),
    ("Codice civile", "codice-civile"), ("Corte di Cassazione", "Cassazione-20945-2026"), ("DPCM 22 February 2013", "DPCM-2013"), ("Codice del consumo", "codice-del-consumo"),
    ("amministrazione digitale", "CAD"), ("Testo unico bancario", "TUB"), ("Bürgerliches Gesetzbuch", "BGB"), ("Hessian data protection", "Hessen"), ("CNIL, Recommendation on mobile", "CNIL-apps"),
    ("Garante per la protezione dei dati personali, decision no. 127", "Garante-127-2012"), ("Statuto dei lavoratori", "Statuto-lavoratori"), ("633/1941", "L633-1941"),
    ("15 U.S.C. 700", None), ("My Health My Data", "MHMDA"), ("Biometric Information Privacy", "BIPA"), ("Regulation E", "RegE"), ("FCC rules on the Telephone", "TCPA-rules"),
    ("Telephone Consumer Protection", "TCPA"), ("COPPA 2.0", "COPPA2-bill"), ("Children's Online Privacy Protection Act", "COPPA"), ("COPPA Rule", "COPPA-rule"),
    ("Restore Online Shoppers", "ROSCA"), ("Telemarketing Sales Rule", "TSR"), ("Health Breach Notification Rule", "HBNR"), ("Video Privacy Protection", "VPPA"), ("Federal Wiretap", "ECPA"),
    ("Family Educational Rights", "FERPA"), ("GLBA Safeguards", "GLBA"), ("Fair Credit Reporting", "FCRA"), ("Americans with Disabilities", "ADA"), ("Foreign Adversaries Act", "PADFA"),
    ("DOJ rule on access", "DOJ-bulk-data"), ("INFORM Consumers", "INFORM"), ("TAKE IT DOWN", "TAKE-IT-DOWN"), ("Gift card rules", "gift-cards"), ("Mail, Internet, or Telephone", "mail-order"),
    ("Endorsement Guides", "Endorsement-Guides"), ("Unfair or Deceptive Fees", "Fees-rule"), ("Deceptive Pricing", "Pricing-guides"), ("Consumer Review Fairness", "CRFA"), ("Consumer Reviews and", "Reviews-rule"),
]


def nickname(law):
    """A short stable name for the act: GDPR, C-673-17, EDPB-05-2020, codice-civile."""
    for words, short in SPOKEN:
        if words in law.replace("’", "'"):
            if short:
                return short
            break
    case = re.search(r"\b([CTF])[-‑](\d+)/(\d\d)\b", law)
    if case:
        return "-".join(case.groups())
    guidance = re.search(r"(EDPB|EDPS|WP29|MDCG|Commission).{0,60}?\b(\d+[/-]\d{4}|WP\d+|\d{4}[/-]\d+)", law)
    if guidance and not re.search(r"^(?:GDPR|Reg|Dir|AI Act)", law):
        return f"{guidance.group(1)}-{guidance.group(2)}".replace("/", "-").replace("WP29-WP", "WP")
    for number, short in NICKNAMES.items():
        if re.search(rf"(?<!\d){number}(?!\d)", law) and not re.search(r"amending|repealing|[Gg]uid", law):
            return short + ("-recitals" if "recital" in law.lower() else "")
    slug = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", law).encode("ascii", "ignore").decode().lower()).strip("-")
    return (slug[:33].rsplit("-", 1)[0] if len(slug) > 33 else slug) or "law"


def name_entries(data, where):
    """Give every rule a short name that a report can cite and a program can look up, such as acts/eu-privacy/GDPR/7(2)."""
    used = {}
    for item in data["entries"]:
        name = f"{nickname(item['law'])}/" + re.sub(r"\s+", "-", re.sub(r"^art\.? ", "", item["article"].strip(), flags=re.I).replace(",", ""))
        used[name] = used.get(name, 0) + 1
        again = f"#{used[name]}" if used[name] > 1 else ""
        item["id"] = f"{where}/{name}{again}"
        ARTICLES[item["id"]] = re.sub(r"^art\.? ", "", item["article"].strip(), flags=re.I) + again


def bare(article):
    """Two ways of writing the same article compare equal: «art. 16(1), 16(2)» and «16(1)-16(2)»."""
    return re.sub(r"[\s,;–-]+", "", re.sub(r"^art\.? ", "", article.strip(), flags=re.I)).lower().strip()


def names(references, source, every, where, lost):
    """«P|GDPR|7(2)» or «P|7(2)» becomes the name of a rule that was really read. What is not in the data stops the build."""
    found = []
    for reference in references:
        file, *middle, article = reference.split("|")
        law = middle[0] if middle else source.get("defaults", {}).get(file, "")
        article, _, which = article.partition("#")
        hits = [item["id"] for item in every.get(source["files"][file], []) if law in item["law"] and bare(item["article"]) == bare(article)][int(which or 1) - 1:]
        found += hits[:1]
        if not hits:
            lost.append(f"{where}: {reference}")
    return found


def checks(every, lost):
    """The mandatory questions of the DPO."""
    source = json.loads((ROOT / "tools/dpo-checks.json").read_text())
    for check in source["checks"]:
        check["law"] = names(check["law"], source, every, check["id"], lost)
        lost += [f"{check['id']}: no such topic of cases «{one}»" for one in check.get("cases", []) if one not in CASE_TOPICS]
    del source["files"]
    return json.dumps(source, ensure_ascii=False, indent=1) + "\n"


CITED, ARTICLES = set(), {}


def anchor(name):
    return re.sub(r"[^a-z0-9]+", "-", name.split("/", 2)[2].lower()).strip("-")


def label(name):
    """What a reader sees: «GDPR 7(2)», «Guidelines-Art50 paragraph 38». scripts/rules.py understands it."""
    act = name.split("/", 3)[2]
    article = re.sub(r"^section on article \S+ (?=para)", "", re.sub(r",? read with.*$", "", ARTICLES[name]))
    if len(article) > 45:
        article = re.sub(r"^.*[;,] (?=(?:para|section|recital)[^;]*$)", "", article)
    return f"{act} {article}"


def cite(found):
    """Links that a person can follow from a page one folder down."""
    CITED.update(found)
    return ", ".join(f"[{label(name)}](../{'/'.join(name.split('/')[:2])}.md#{anchor(name)})" for name in found)


def software(every, lost):
    """What the product must do, one page per chapter."""
    source = json.loads((ROOT / "tools/software.json").read_text())
    known = {check["id"] for check in json.loads((ROOT / "tools/dpo-checks.json").read_text())["checks"]}
    pages, first = {}, ["# What the software must do", "", "**Must** is the law, with the name of the rule: open it with `scripts/rules.py`. **How we would build it** is engineering, not law. National law can add to it: the topics to read are at the end of each part.",
                        "", "Generated from tools/software.json: do not edit.", ""]
    for chapter, title in source["chapters"].items():
        lines = [f"# {title}: what the software must do", "", "Generated from tools/software.json: do not edit.", ""]
        first += [f"## [{title}](software/{chapter}.md)", ""]
        for part in [one for one in source["parts"] if one["chapter"] == chapter]:
            missing = [one for one in part["checks"] if one not in known]
            if missing:
                lost.append(f"software {part['id']}: no such question {missing}")
            first.append(f"- `{part['id']}` {part['title']}")
            lines += [f"## {part['title']}", "", f"`{part['id']}`", "", "**Must**", ""]
            lines += [f"- {one['do']} {cite(names(one['law'], source, every, 'software ' + part['id'], lost))}" for one in part["must"]]
            for key, name in (("build", "How we would build it"), ("test", "Done when"), ("mistakes", "Seen too often")):
                lines += ["", f"**{name}**", ""] + [f"- {one}" for one in part[key]]
            topics = f" National law: {', '.join(part['topics'])}." if part["topics"] else ""
            lines += ["", f"The DPO asks: {', '.join(part['checks'])}.{topics}", ""]
        pages[f"software/{chapter}.md"] = "\n".join(lines).rstrip() + "\n"
        first.append("")
    pages["software.md"] = "\n".join(first).rstrip() + "\n"
    return pages, {part["id"]: (part["chapter"], part["title"]) for part in source["parts"]}


def documents(every, parts, lost):
    """The specification of each document, for the writer (pages) and for the checker (json)."""
    source = json.loads((ROOT / "tools/documents.json").read_text())
    pages, first = {}, ["# Documents this skill can write", "", "How to write them: [documents.md](documents.md). Generated from tools/documents.json: do not edit.", ""]
    for region, title in (("eu", "Europe"), ("us", "United States")):
        first += [f"## {title}", ""]
        for one in [item for item in source["documents"] if item["region"] == region]:
            first.append(f"- [{one['title']}](documents/{one['id']}.md) `{one['id']}`: {one['when']}")
            lines = [f"# {one['title']}", "", f"**For:** {one['for']}", "", f"**When:** {one['when']}", ""]
            if one["topics"]:
                lines += [f"**Read the national rules on:** {', '.join(one['topics'])}. `python3 SKILL/scripts/rules.py {' '.join(one['topics'][:3])} --in it,de`", ""]
            if one["software"]:
                lost += [f"document {one['id']}: no software part {name}" for name in one["software"] if name not in parts]
                lines += ["**What the software must do so that this page is true:** " + ", ".join(f"[{parts[name][1]}](../software/{parts[name][0]}.md)" for name in one["software"] if name in parts), ""]
            for section in one["sections"]:
                section["law"] = names(section["law"], source, every, f"document {one['id']}/{section['id']}", lost)
                only = f" (only with: {section['if']})" if section.get("if") else ""
                lines += [f"## {section['title']}{only}", "", f"`<!-- {section['id']} -->`", ""] + [f"- {line}" for line in section["say"]]
                if section.get("model"):
                    lines += ["", f"> {section['model']}"]
                if section.get("official"):
                    lines += ["", "The official form, in 24 languages: [official texts](../../documents/official/buttons.md). Whole and unchanged."]
                lines += ["", f"Law: {cite(section['law'])}", ""]
            pages[f"documents/{one['id']}.md"] = "\n".join(lines).rstrip() + "\n"
        first.append("")
    pages["documents-list.md"] = "\n".join(first).rstrip() + "\n"
    for one in source["wording"]:
        one["law"] = names(one["law"], source, every, f"wording {one['id']}", lost)
    pages["../documents/documents.json"] = json.dumps({"documents": source["documents"], "wording": source["wording"]}, ensure_ascii=False, indent=1) + "\n"
    return pages


def guides(every, lost):
    """The practical guides: written by hand, with every {{citation}} resolved to a rule that was really read."""
    source, pages = json.loads((ROOT / "tools/documents.json").read_text()), {}
    for file in sorted((ROOT / "tools/guides").glob("*.md")):
        def resolve(match):
            found = names([match.group(1)], source, every, f"guide {file.stem}", lost)
            return cite(found)
        pages[f"guides/{file.name}"] = re.sub(r"\{\{(.+?)\}\}", resolve, file.read_text())
    return pages


def coming(every):
    """What is about to change, by date: written from the state of each rule."""
    dated, others = {}, {"adopted, start date not set": [], "proposal": [], "blocked by court": []}
    for where, items in every.items():
        folder, stem = where.split("/")
        place_name = {"us": "US-", "europe": "", "acts": "acts "}[folder] + (stem if folder == "acts" else stem.upper())
        for item in items:
            date = re.search(r"(?:applies|changes) (\d{4}-\d\d-\d\d)$", item["status"])
            line = f"- {place_name} · {cell(item['rule'])} `{item['id']}`"
            if date:
                dated.setdefault(date.group(1), []).append(line + (" (a rule in force that changes)" if "changes" in item["status"] else ""))
            elif item["status"] in others:
                others[item["status"]].append(line)
    lines = ["# What is coming", "", "Rules already adopted that start later, proposals and laws stopped by a court, as they were on the day each page was checked. Before you build on one, look at its source again. Generated from the data files: do not edit.", ""]
    for date, items in sorted(dated.items()):
        lines += [f"## {date}", ""] + sorted(items) + [""]
    for state, title in (("adopted, start date not set", "Adopted, no date yet"), ("blocked by court", "Stopped by a court"), ("proposal", "Proposals: not law")):
        lines += [f"## {title}", ""] + sorted(others[state]) + [""]
    return "\n".join(lines).rstrip() + "\n"


KINDS = {"answer": "Companies asked first: what the authority answered", "good": "Done right", "fine": "Punished"}


def cases():
    """Real cases, one page per topic."""
    every = []
    for file in sorted((ROOT / "data/cases").glob("*.json")):
        data = json.loads(file.read_text())
        for number, item in enumerate(data["cases"], 1):
            every.append({**item, "id": f"cases/{data['id']}/{number}"})
    pages, first = {}, ["# Real cases by topic", "", "Each case links to the page of the authority or court. A fine can still be under appeal: the state is written. Generated from the data files: do not edit.", ""]
    for topic in sorted({item["topic"] for item in every}):
        lines = [f"# {topic}: real cases", "", "Generated from the data files: do not edit.", ""]
        count = []
        for kind, title in KINDS.items():
            items = sorted((item for item in every if item["topic"] == topic and item["kind"] == kind), key=lambda item: item["date"], reverse=True)
            if not items:
                continue
            count.append(f"{len(items)} {kind}")
            lines += [f"## {title}", ""]
            for item in items:
                money = f", **{item['amount']}**" if item.get("amount") and item["amount"] != "none" else ""
                state = "" if item["status"] == "final" else f" [{item['status']}]"
                lines += [f"- {cell(item['who'])} ({cell(item['sector'])}, {item['place']}, {item['date']}){money}{state} `{item['id']}`"]
                if item.get("question"):
                    lines.append(f"  - Asked: {cell(item['question'])}")
                lines += [f"  - What: {cell(item['what'])}", f"  - Why: {cell(item['why'])}", f"  - Do: {cell(item['lesson'])}",
                          f"  - {cell(item['authority'])}{', ' + cell(item['ref']) if item.get('ref') else ''} · {cell(item['law'])} · [source]({item['url']}), read {item['read']}", f"  - «{cell(item['quote'])}»"]
            lines.append("")
        pages[f"cases/{topic}.md"] = "\n".join(lines).rstrip() + "\n"
        first.append(f"- [{topic}](cases/{topic}.md): {', '.join(count)}")
    if every:
        pages["cases.md"] = "\n".join(first).rstrip() + "\n"
    return pages


def agent_files():
    """The DPO as a sub-agent of the other coding agents: the same text as agents/dpo.md, in the format each of them reads."""
    _, head, body = (ROOT / "agents/dpo.md").read_text().split("---\n", 2)
    about = re.search(r'^description: "(.*)"$', head, re.M).group(1)
    where = ("Find the folder of the skill: `privacy-consumer-law` inside `.agents/skills`, `.claude/skills` or your own skills folder, first in the project, then in the home of the user. In what follows it is `SKILL`.\n\n"
             "Read `SKILL/references/dpo.md` now and follow it to the letter: your character, the eight steps, the report, the gate.\n")
    body, count = re.subn(r"Read `\$\{CLAUDE_PLUGIN_ROOT\}.*?`\.agents/skills`\.\n", lambda _: where, body.strip() + "\n", flags=re.S)
    if count != 1 or "CLAUDE_PLUGIN" in body or '"""' in body or "\\" in body:
        sys.exit("agents/dpo.md changed shape: agent_files() in tools/build.py does not know how to translate it")
    heads = {"claude.md": f'name: dpo\ndescription: "{about}"\ntools: Read, Grep, Glob, Bash, WebFetch, WebSearch', "gemini.md": f'name: dpo\ndescription: "{about}"\nmax_turns: 200\ntimeout_mins: 60', "cursor.md": f'name: dpo\ndescription: "{about}"',
             "opencode.md": f'description: "{about}"\nmode: subagent', "copilot.agent.md": f'name: dpo\ndescription: "{about}"\ntools: ["read", "search", "execute", "web"]'}
    pages = {f"../dpo/agents/{name}": f"---\n{lines}\n---\n\n{body}" for name, lines in heads.items()}
    pages["../dpo/agents/codex.toml"] = f'name = "dpo"\ndescription = "{about}"\ndeveloper_instructions = """\n{body}"""\n'
    return pages


def trust(item):
    if "web.archive.org" in item["url"] and item["source"] == "private-consolidated":
        return "archived copy of the official page"
    return TRUST[item["source"]]


def entry(item):
    mark = f'<a id="{anchor(item["id"])}"></a>' if item["id"] in CITED else ""
    lines = [f"- {mark}{cell(item['rule'])}{state(item)} `{item['id']}`", f"  - Who: {cell(item['applies_to'])}",
             f"  - Law: {cell(item['law'])}, {cell(item['article'])} · [{trust(item)}]({item['url']}), read {item['read']}",
             f"  - «{cell(item['quote'])}»"]
    if item.get("manual_read"):
        lines.append("  - The script cannot check this page: the site refuses it. Open the link and compare the words")
    if item.get("note"):
        lines.append(f"  - Note: {cell(item['note'])}")
    return lines


def place(data, group):
    lines = [f"# {data['name']}", "", f"Checked on {data['checked']}. Generated from the data files: do not edit.", ""]
    if data.get("authorities"):
        lines += ["Authorities: " + " · ".join(f"[{cell(one['name'])}]({one['url']}) ({cell(one['role'])})" for one in data["authorities"]), ""]
    if data.get("summary"):
        lines += ["**What surprises here**", ""] + [f"- {cell(line)}" for line in data["summary"]] + [""]
    order = list(TOPICS.get(group, {}))
    order += [topic for topic in dict.fromkeys(item["topic"] for item in data["entries"]) if topic not in order]
    absent = {item["topic"]: item for item in data["none_found"]}
    unread = {}
    for item in data["not_read"]:
        unread.setdefault(item["topic"], []).append(item)
    for topic in order:
        items = [item for item in data["entries"] if item["topic"] == topic]
        views = [item for item in data["opinions"] if item["topic"] == topic]
        if not (items or views or topic in absent or topic in unread):
            continue
        lines += [f"## {topic}", ""]
        for item in items:
            lines += entry(item)
        if topic in absent:
            lines.append(f"- No national rule found. {cell(absent[topic]['note'])} Looked in: " + searched(absent[topic]["looked_in"]))
        for item in unread.get(topic, []):
            lines.append(f"- **Not read.** {cell(item['why'])} Tried: " + searched(item["tried"]))
        for item in views:
            against = f" Against: {cell(item['disagrees_with'])}." if item.get("disagrees_with") else ""
            lines.append(f"- *Opinion, not law.* {cell(item['question'])} {cell(item['author'])} ({cell(item['firm'])}, {item['date']}): "
                         f"{cell(item['view'])}{against} [{cell(item['title'])}]({item['url']})")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def searched(places):
    return "; ".join(f"[{number}]({place})" if re.fullmatch(r"https?://\S+", place) else cell(place) for number, place in enumerate(places, 1)) + "."


def comparison(topic, question, places):
    lines = [f"# {topic}", "", question + ".", "", "Generated from the data files: do not edit. Open the place's own page for the quote and the link.", "",
             "| Place | Rule | Who | Article |", "|---|---|---|---|"]
    for name, link, data in places:
        rows = [item for item in data["entries"] if item["topic"] == topic]
        for item in rows:
            lines.append(f"| [{name}]({link}) | {cell(item['rule'])}{state(item)} | {cell(item['applies_to'])} | {cell(item['article'])} |")
        if not rows:
            missing = any(item["topic"] == topic for item in data["not_read"])
            lines.append(f"| [{name}]({link}) | {'**not read**' if missing else 'no national rule found'} | | |")
    return "\n".join(lines) + "\n"


def build():
    pages, every, sources, lost, index = {}, {}, {}, [], ["# Index", "", "Generated from the data files: do not edit.", ""]
    for group in FOLDERS:
        for file in sorted((ROOT / "data" / group).glob("*.json")):
            data = json.loads(file.read_text())
            name_entries(data, f"{group}/{file.stem}")
            every[f"{group}/{file.stem}"] = data["entries"]
            sources.setdefault(group, []).append((file.stem, data))
    pages["../dpo/checks.json"] = checks(every, lost)
    written, parts = software(every, lost)
    pages.update(written)
    pages.update(documents(every, parts, lost))
    pages.update(guides(every, lost))
    for group, title in FOLDERS.items():
        places = []
        for stem, data in sources.get(group, []):
            pages[f"{group}/{stem}.md"] = place(data, group)
            places.append((data["name"], stem, data))
        places.sort(key=lambda one: one[0])
        index += [f"## {title}", ""]
        for name, stem, data in places:
            index.append(f"- [{name}]({group}/{stem}.md): {len(data['entries'])} rules, {len(data['opinions'])} opinions, "
                         f"{len(data['not_read'])} not read. Checked {data['checked']}")
        if group in TOPICS and places:
            index += ["", f"Compare all by question ({title}):", ""]
            for topic, question in TOPICS[group].items():
                pages[f"compare-{group}/{topic}.md"] = comparison(topic, question, [(name, f"../{group}/{stem}.md", data) for name, stem, data in places])
                index.append(f"- [{topic}](compare-{group}/{topic}.md): {question}")
        index.append("")
    pages["index.md"] = "\n".join(index).rstrip() + "\n"
    pages["coming.md"] = coming(every)
    pages.update(cases())
    pages.update(agent_files())
    if lost:
        sys.exit("These cite rules that are not in the data:\n  " + "\n  ".join(lost))
    return pages


def main():
    pages = build()
    folders = [*FOLDERS, *(f"compare-{group}" for group in TOPICS), "software", "documents", "guides", "cases"]
    present = {str(file.relative_to(OUT)) for folder in folders for file in (OUT / folder).glob("*.md")}
    if "--check" in sys.argv:
        wrong = sorted(name for name, text in pages.items() if not (OUT / name).exists() or (OUT / name).read_text() != text)
        wrong += sorted(present - set(pages))
        sys.exit("Pages out of date, run tools/build.py: " + ", ".join(wrong) if wrong else 0)
    for name, text in pages.items():
        (OUT / name).parent.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(text)
    for name in present - set(pages):
        (OUT / name).unlink()
    print(f"{len(pages)} pages")


if __name__ == "__main__":
    main()
