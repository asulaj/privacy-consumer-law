#!/usr/bin/env python3
"""The one the DPO agent is afraid of: reads its report and throws it out if one line is not proven.

  python3 gate.py report.json --root . --scan scan.json [--site site.json] [--out report.md]
  python3 gate.py --blank IT,DE,US-CA > report.json    an empty report with every question for those countries

Exit codes: 0 nothing open · 1 open points · 2 cannot run · 3 the report itself is rejected.
The verdict is computed here, never written by the agent. The report format is in references/dpo.md. Standard library only, Python 3.8+.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
RULES = HERE.parent / "references"
SOURCE = json.loads((HERE / "checks.json").read_text(encoding="utf-8"))
CHECKS = {one["id"]: one for one in SOURCE["checks"]}
VERDICTS = {"pass", "fail", "not_proven", "not_applicable"}
SEVERITY = {"stop": "STOP: must not go live", "fix": "FIX: with a date and a name", "ask": "ASK a lawyer"}
SOFT = re.compile(r"looks? (?:good|fine|ok)|seems? (?:fine|ok|compliant|good)|should be (?:fine|ok|enough)|probably|presumably|most likely|fully compliant|(?:gdpr|ccpa|privacy)[ -]compliant|is compliant|"
                  r"no (?:major|big|real) (?:issues?|problems?)|minor issue|nice work|good job|well done|overall,? (?:good|solid)|as far as i (?:know|can tell)|i (?:assume|believe|think)|to be safe", re.I)
WEB = re.compile(r"^https?://", re.I)
EUROPE = set("AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK IS LI NO".split())
PLACE = re.compile(r"^(?:[A-Z]{2}|US-[A-Z]{2})$")


def plain(text):
    return "".join(re.findall(r"[^\W_]", str(text).lower()))


class Judge:
    def __init__(self, report, root, scan, site):
        self.report, self.root, self.scan, self.site = report, root, scan, site
        self.wrong, self.pages, self.files, self.unread = [], {}, {}, set()
        places = (report.get("facts") or {}).get("countries") if isinstance(report.get("facts"), dict) else None
        self.places = [str(one).upper() for one in places] if isinstance(places, list) else []
        self.regions = ({"eu"} if EUROPE & set(self.places) else set()) | ({"us"} if any(one.startswith("US") for one in self.places) else set())
        self.checks = {name: one for name, one in CHECKS.items() if one.get("region", "eu") in self.regions}

    def no(self, where, what):
        self.wrong.append(f"{where}: {what}")

    def text_of(self, name):
        if name not in self.files:
            path = (self.root / name).resolve()
            inside = path == self.root or self.root in path.parents
            self.files[name] = path.read_text(encoding="utf-8", errors="replace").split("\n") if inside and path.is_file() else None
        return self.files[name]

    def outside(self, spot, one):
        """A web page or a document: read again here when it can be, otherwise written down as read only by the agent."""
        place, words = str(one.get("page") or one.get("document")), str(one.get("text", "")).strip()
        if len(words) < 12 or not one.get("read"):
            return self.no(spot, f"{place}: quote the words and say on which date you read them")
        found = None
        if "page" in one:
            if not WEB.match(place):
                return self.no(spot, f"{place} is not a web address")
            try:
                asked = urllib.request.Request(place, headers={"User-Agent": "privacy-consumer-law-gate/1.0"})
                with urllib.request.urlopen(asked, timeout=15) as answer:
                    found = re.sub(r"(?is)<(script|style)\b.*?</\1>|<[^>]+>", " ", answer.read(3_000_000).decode(answer.headers.get_content_charset() or "utf-8", "replace"))
            except (OSError, ValueError, LookupError):
                pass
        else:
            path = pathlib.Path(place).expanduser() if place.startswith(("/", "~")) else self.root / place
            if path.is_file() and path.suffix.lower() in (".md", ".txt", ".html", ".csv", ".json"):
                found = path.read_text(encoding="utf-8", errors="replace")
        if found is None or ("page" in one and len(plain(found)) < 200):
            self.unread.add(place)
        elif plain(words) not in plain(found):
            return self.no(spot, f"«{words[:60]}» is not in {place}")
        return True

    def evidence(self, where, items, passing=False):
        """Check every piece. For a «pass», what the scan shouted or what somebody said is not enough."""
        if not isinstance(items, list) or not items:
            self.no(where, "no evidence. An opinion is not evidence")
            return False
        proven = 0
        for number, one in enumerate(items, 1):
            spot = f"{where}, evidence {number}"
            if not isinstance(one, dict):
                self.no(spot, "must be an object with file, search, scan, page or document")
            elif "file" in one:
                lines = self.text_of(str(one["file"]))
                words = re.sub(r"\s+", " ", str(one.get("text", ""))).strip()
                line = one.get("line")
                if lines is None:
                    self.no(spot, f"{one['file']} does not exist in this folder")
                elif not isinstance(line, int) or not 1 <= line <= len(lines):
                    self.no(spot, f"{one['file']} has {len(lines)} lines, not line {line}")
                elif len(words) < 6:
                    self.no(spot, "copy at least 6 characters of the line in «text»")
                elif words not in re.sub(r"\s+", " ", " ".join(lines[max(0, line - 3):line + 8])):
                    self.no(spot, f"«{words[:60]}» is not at {one['file']}:{line}")
                else:
                    proven += 1
            elif "search" in one:
                found = self.search(spot, one)
                if found is not None:
                    if found != one.get("hits"):
                        self.no(spot, f"the search «{one['search']}» gives {found} hits, the report says {one.get('hits')}")
                    else:
                        proven += 1
            elif "scan" in one:
                known = {item["id"] for source in (self.scan, self.site) if source for item in source["findings"]}
                if one["scan"] not in known:
                    self.no(spot, f"the scans have no {one['scan']}")
                elif not passing:
                    proven += 1
            elif "page" in one or "document" in one:
                proven += bool(self.outside(spot, one))
            elif "told_by" in one:
                if len(str(one.get("text", "")).strip()) < 10 or not one.get("read"):
                    self.no(spot, "write what the person said, and on which date")
                elif not passing:
                    proven += 1
            else:
                self.no(spot, "needs file, search, scan, page, document or told_by")
        if not proven and passing:
            self.no(where, "nothing here can be looked at again. What somebody says, or a line of the scan, does not make a pass")
        return proven > 0

    def search(self, spot, one):
        try:
            pattern = re.compile(str(one["search"]), re.I)
        except re.error as error:
            self.no(spot, f"not a valid pattern: {error}")
            return None
        if len(str(one["search"])) < 4:
            self.no(spot, "a search this short proves nothing")
            return None
        if not hasattr(self, "names"):
            done = subprocess.run(["git", "-C", str(self.root), "ls-files", "--cached", "--others", "--exclude-standard"], capture_output=True, text=True)
            self.names = done.stdout.splitlines() if done.returncode == 0 else [str(path.relative_to(self.root)) for path in self.root.rglob("*") if path.is_file() and "node_modules" not in path.parts]
        inside = str(one.get("in", ""))
        hits = looked = 0
        for name in self.names:
            if inside and not name.startswith(inside):
                continue
            path = self.root / name
            try:
                if path.is_symlink() or path.stat().st_size > 1_500_000:
                    continue
                looked += 1
                hits += len(pattern.findall(path.read_text(encoding="utf-8", errors="ignore")))
            except OSError:
                continue
        if not looked:
            self.no(spot, f"nothing to search in «{inside}»")
            return None
        return hits

    def law(self, where, names, severity):
        if not isinstance(names, list) or not names:
            return self.no(where, "no law. Without an article it is a preference, not a finding")
        solid = False
        for name in names:
            parts = str(name).split("/", 2)
            page = RULES / parts[0] / f"{parts[1]}.md" if len(parts) == 3 and re.fullmatch(r"acts|europe|us", parts[0]) and re.fullmatch(r"[a-z0-9-]+", parts[1]) else None
            if page is None or not page.is_file():
                self.no(where, f"«{name}» is not a rule of this skill. Copy the name exactly as it stands in references/")
                continue
            if page not in self.pages:
                self.pages[page] = page.read_text(encoding="utf-8")
            line = next((one for one in self.pages[page].split("\n") if one.endswith(f"`{name}`")), None)
            if line is None:
                self.no(where, f"{page.name} has no rule named {name}")
                continue
            state = re.search(r"\*\*\[([^\]]+)\]\*\*", line)
            if not state or state.group(1).startswith("in force"):
                solid = True
        if severity == "stop" and not solid:
            self.no(where, "a stop needs a rule in force: these are proposals, future, blocked or unknown rules")
        return None

    def words(self, where, text):
        hit = SOFT.search(str(text))
        if hit:
            self.no(where, f"«{hit.group(0)}» is how people talk when they did not look. Prove it, or write not_proven")

    def judge(self):
        report = self.report
        facts = report.get("facts") if isinstance(report.get("facts"), dict) else {}
        if not self.regions or any(not PLACE.match(one) for one in self.places):
            self.no("facts", "«countries» must be a list of codes such as [\"IT\", \"DE\", \"US-CA\"], with at least one that this skill covers: EU, Iceland, Liechtenstein, Norway, United States")
        for key in ("product", "people", "countries", "controller", "staff", "ages"):
            if not facts.get(key) or re.search(r"unknown|tbd|\?", str(facts[key]), re.I) and key in ("people", "countries", "controller"):
                self.no("facts", f"«{key}» is missing: the law changes with it. Ask the person, do not guess")
        if self.scan.get("partial"):
            self.no("scan", "it covers only changed files. A full report needs a full scan")
        if not self.scan.get("files_read"):
            self.no("scan", "it read nothing")
        newer = [name for name in {item["file"] for item in self.scan["findings"]} if (self.root / name).is_file() and (self.root / name).stat().st_mtime > self.scan.get("made", 0) + 1]
        if newer:
            self.no("scan", f"the code changed after it ({', '.join(sorted(newer)[:4])}): scan again")

        findings = {}
        for one in report.get("findings") or []:
            name = str(one.get("id"))
            if name in findings:
                self.no(name, "the same id twice")
            findings[name] = one
            where = f"finding {name}"
            if one.get("severity") not in SEVERITY:
                self.no(where, "severity must be stop, fix or ask")
            if one.get("check") not in self.checks:
                self.no(where, f"«{one.get('check')}» is not one of the questions for {', '.join(self.places) or 'these countries'}")
            for key, least in (("title", 10), ("why", 20), ("do", 15), ("done_when", 10)):
                if len(str(one.get(key, "")).strip()) < least:
                    self.no(where, f"«{key}» is missing or says nothing")
                self.words(f"{where}, {key}", one.get(key, ""))
            self.evidence(where, one.get("evidence"))
            self.law(where, one.get("law"), one.get("severity"))
            usual = CHECKS.get(one.get("check"), {}).get("severity")
            if usual == "stop" and one.get("severity") in ("fix", "ask") and len(str(one.get("why_lower", "")).strip()) < 25:
                self.no(where, f"{one['check']} is normally a stop. To lower it say why in «why_lower»")
            self.words(f"{where}, why_lower", one.get("why_lower", ""))

        answers = report.get("checks") if isinstance(report.get("checks"), dict) else {}
        for name in answers:
            if name not in CHECKS:
                self.no(name, "is not one of the checks")
        answers = {name: one for name, one in answers.items() if name in self.checks}
        for name, check in self.checks.items():
            one = answers.get(name)
            if not isinstance(one, dict) or one.get("verdict") not in VERDICTS:
                self.no(name, f"not answered: «{check['ask']}»")
                continue
            verdict, why = one["verdict"], str(one.get("why", "")).strip()
            self.words(name, why)
            if verdict == "pass":
                self.evidence(name, one.get("evidence"), passing=True)
                if name in ("CONS-8", "CONS-9") and not self.site and "tracking" in self.scan["tags"]:
                    self.no(name, "nobody opened the site in a clean browser (site.mjs). Then the answer is not_proven")
                loud = [item["id"] for source in (self.scan, self.site) if source for item in source["findings"] if item["level"] == "red" and item["check"] == name and str(item["id"]) not in (report.get("dismissed") or {})]
                if loud:
                    self.no(name, f"passes, while the scan is red on it: {', '.join(loud[:8])}")
            elif verdict == "fail":
                if not any(findings.get(str(ref), {}).get("check") == name for ref in one.get("findings") or []):
                    self.no(name, "fails without a finding of its own")
            elif len(why) < 25:
                self.no(name, f"{verdict} needs its reason in «why»" + (" and what would prove it" if verdict == "not_proven" else ""))
            if verdict == "not_applicable" and check["tag"] in self.scan["tags"] and not one.get("evidence"):
                self.no(name, f"cannot be skipped on your word: the scan says that {SOURCE['tags'][check['tag']]}. Give evidence that this question is about something else")
            elif verdict == "not_applicable" and one.get("evidence"):
                self.evidence(name, one["evidence"])
        for name, one in findings.items():
            if one.get("check") in self.checks and (answers.get(one["check"]) or {}).get("verdict") != "fail":
                self.no(f"finding {name}", f"{one['check']} is not marked as failed")

        used = {str(piece["scan"]) for one in findings.values() for piece in one.get("evidence") or [] if isinstance(piece, dict) and "scan" in piece}
        used |= {str(ref) for one in findings.values() for ref in one.get("scan") or []}
        dismissed = report.get("dismissed") if isinstance(report.get("dismissed"), dict) else {}
        for name, one in dismissed.items():
            if not isinstance(one, dict) or len(str(one.get("why", "")).strip()) < 20:
                self.no(f"dismissed {name}", "say why it is a false alarm")
                continue
            self.words(f"dismissed {name}", one["why"])
            self.evidence(f"dismissed {name}", one.get("evidence"))
        for source, label in ((self.scan, "scan"), (self.site, "site")):
            for item in source["findings"] if source else []:
                kind = f"{label}:{item['check']}:{item.get('detector', '')}"
                if item["level"] == "red" and item["id"] not in used and item["id"] not in dismissed:
                    self.no(item["id"], f"red and ignored: {item['what']} ({item.get('file') or item.get('where')})")
                elif item["level"] == "amber" and not {item["id"], kind} & (used | set(dismissed)):
                    verdict = (answers.get(item["check"]) or {}).get("verdict")
                    if verdict in (None, "pass", "not_applicable"):
                        self.no(item["id"], f"amber, unexplained, on a check that {'passes' if verdict == 'pass' else 'was skipped'}: {item['what']}. Explain it, or dismiss the whole kind as «{kind}»")
        return findings, answers


def blank(places):
    regions = ({"eu"} if EUROPE & set(places) else set()) | ({"us"} if any(one.startswith("US") for one in places) else set())
    return {
        "facts": {"product": "", "people": "", "countries": places, "controller": "", "staff": "", "ages": "", "sells": ""},
        "checks": {name: {"verdict": "", "why": "", "evidence": []} for name, one in CHECKS.items() if one.get("region", "eu") in regions},
        "findings": [{"id": "F1", "check": "", "severity": "stop | fix | ask", "title": "", "evidence": [{"file": "", "line": 0, "text": ""}], "scan": [], "law": [], "why": "", "do": "", "done_when": ""}],
        "dismissed": {}, "for_the_lawyer": [],
    }


def write(judge, findings, answers, verdict):
    count = {name: sum(one.get("verdict") == name for one in answers.values()) for name in ("pass", "fail", "not_proven", "not_applicable")}
    facts = judge.report["facts"]
    lines = [f"# {verdict}", "", f"{facts['product']}. {count['fail']} failed, {count['not_proven']} not proven, {count['pass']} passed, {count['not_applicable']} do not apply, out of {len(judge.checks)} questions, for {', '.join(judge.places)}. "
             f"{judge.scan['files_read']} files read{', site opened in a clean browser' if judge.site else ', **site not opened**'}.", ""]
    for severity, title in SEVERITY.items():
        group = [one for one in findings.values() if one["severity"] == severity]
        if group:
            lines += [f"## {title}", ""]
        for one in group:
            lines += [f"### {one['id']}. {one['title']}", "", one["why"], ""]
            for piece in one["evidence"]:
                if "file" in piece:
                    lines.append(f"- `{piece['file']}:{piece['line']}`: `{str(piece['text'])[:160]}`")
                elif "search" in piece:
                    lines.append(f"- Searched `{piece['search']}` in {piece.get('in') or 'the whole repository'}: {piece['hits']} hits")
                elif "scan" in piece:
                    item = next(one for source in (judge.scan, judge.site) if source for one in source["findings"] if one["id"] == piece["scan"])
                    lines.append(f"- {piece['scan']}: {item['what']}, `{item.get('file') or item.get('where')}{':' + str(item['line']) if item.get('line') else ''}`")
                elif "told_by" in piece:
                    lines.append(f"- {piece['told_by']} said on {piece['read']}: «{str(piece['text'])[:200]}»")
                else:
                    lines.append(f"- {piece.get('page') or piece.get('document')}, read {piece['read']}: «{str(piece['text'])[:200]}»")
            lines += [f"- **Law:** {', '.join(f'`{name}`' for name in one['law'])}", f"- **Do:** {one['do']}", f"- **Closed when:** {one['done_when']}", ""]
    missing = [(name, one) for name, one in answers.items() if one.get("verdict") == "not_proven"]
    if missing:
        lines += ["## Not proven", "", "Nobody showed it. For me that is a no.", ""] + [f"- **{name}** {CHECKS[name]['ask']} {one['why']}" for name, one in missing] + [""]
    skipped = [(name, one) for name, one in answers.items() if one.get("verdict") == "not_applicable"]
    if skipped:
        lines += ["## Does not apply, and why", ""] + [f"- **{name}** {one['why']}" for name, one in skipped] + [""]
    if judge.report.get("dismissed"):
        lines += ["## Alarms I dismissed", ""] + [f"- **{name}** {one['why']}" for name, one in judge.report["dismissed"].items()] + [""]
    if judge.unread:
        lines += ["## Read only by the agent", "", "The gate could not open these again. Check them yourself.", ""] + [f"- {place}" for place in sorted(judge.unread)] + [""]
    lines += ["## For the lawyer", "", "A licensed lawyer must review this before anyone relies on it. It gives them the facts, the articles and the open questions in order; it does not replace them, and it is not the data protection officer that article 37 GDPR asks for.", ""]
    lines += [f"- {question}" for question in judge.report.get("for_the_lawyer") or []]
    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("report", nargs="?")
    parser.add_argument("--root", default=".")
    parser.add_argument("--scan")
    parser.add_argument("--site")
    parser.add_argument("--out")
    parser.add_argument("--blank", metavar="COUNTRIES")
    options = parser.parse_args()

    def load(path, what):
        try:
            return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            print(f"Cannot read the {what}: {error}", file=sys.stderr)
            sys.exit(2)

    if options.blank:
        print(json.dumps(blank([one.strip().upper() for one in options.blank.split(",") if one.strip()]), ensure_ascii=False, indent=1))
        return
    if not options.report or not options.scan:
        parser.error("needs the report and --scan")
    judge = Judge(load(options.report, "report"), pathlib.Path(options.root).resolve(), load(options.scan, "scan"), load(options.site, "site scan") if options.site else None)
    findings, answers = judge.judge()
    if judge.wrong:
        print(f"REPORT REJECTED: {len(judge.wrong)} things are not proven or not answered.\n")
        print("\n".join(f"- {line}" for line in judge.wrong[:80]) + (f"\n… and {len(judge.wrong) - 80} more" if len(judge.wrong) > 80 else ""))
        sys.exit(3)
    stops = [one for one in findings.values() if one["severity"] == "stop"]
    unproven = [name for name, one in answers.items() if one["verdict"] == "not_proven"]
    if stops:
        verdict = f"STOP. {len(stops)} reason{'s' if len(stops) > 1 else ''} not to go live"
    elif unproven:
        verdict = f"NOT PROVEN. {len(unproven)} question{'s' if len(unproven) > 1 else ''} without an answer"
    elif findings:
        verdict = f"FIX. {len(findings)} open point{'s' if len(findings) > 1 else ''}"
    else:
        verdict = "NO BREACH FOUND in what was read. This is not a certificate"
    text = write(judge, findings, answers, verdict)
    if options.out:
        pathlib.Path(options.out).write_text(text, encoding="utf-8")
    print(text if not options.out else f"{verdict}\nWritten to {options.out}")
    sys.exit(1 if findings or unproven else 0)


if __name__ == "__main__":
    main()
