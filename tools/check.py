#!/usr/bin/env python3
"""Check the data files: complete, well formed, and every quote really on the page it cites.

  python3 tools/check.py data/europe/it.json [more files]     check and refetch pages
  python3 tools/check.py --offline data/europe/*.json         structure only

A quote passes only if its words, in order, are in the text of the cited page. Needs curl; for PDF sources also pypdf, and cryptography
when the PDF is protected (pip install pypdf cryptography).
"""
import concurrent.futures
import datetime
import hashlib
import html
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.parse

HERE = pathlib.Path(__file__).parent
TOPICS = json.loads((HERE / "topics.json").read_text())
# One page at a time from each site: they are public offices, not a load test.
ONE_BY_ONE = threading.Lock()
TURNS = {}
CACHE = pathlib.Path(os.environ.get("LAW_CACHE", HERE / ".cache"))
SOURCES = {"official", "official-translation", "regulator", "court", "private-consolidated", "secondary"}
STATUS = re.compile(r"^(in force|in force, changes \d{4}-\d{2}-\d{2}|adopted, applies \d{4}-\d{2}-\d{2}|adopted, start date not set|proposal|blocked by court|no longer in force)$")
ENTRY = ["topic", "rule", "applies_to", "law", "article", "status", "source", "url", "quote", "read"]
CASE = ["kind", "topic", "place", "who", "sector", "authority", "date", "what", "why", "lesson", "law", "status", "url", "quote", "read"]
CASE_TOPICS = set("consent cookies marketing notice special-data minors staff biometrics access deletion retention security breach vendors transfers dpo dpia decisions ai minimisation order precontract withdrawal renewal cancellation "
                  "refund price unfair-terms unfair-practices reviews dark-patterns marketplace moderation accessibility tracking sale-of-data memberships".split())
CASE_STATUS = {"final", "appeal pending", "confirmed on appeal", "reduced on appeal", "annulled", "settled", "unknown"}
OPINION = ["topic", "question", "view", "author", "firm", "title", "url", "date", "read"]


def words(text):
    text = unicodedata.normalize("NFKC", html.unescape(html.unescape(text))).replace("\u00ad", "")
    return "".join(re.findall(r"[^\W_]", text.lower()))


def page(url):
    CACHE.mkdir(parents=True, exist_ok=True)
    stored = CACHE / hashlib.sha256(url.encode()).hexdigest()
    host = urllib.parse.urlsplit(url).netloc
    with ONE_BY_ONE:
        turn = TURNS.setdefault(host, threading.Lock())
    with turn:
        for wait in (0, 15, 45):
            if stored.exists():
                break
            time.sleep(wait)
            temporary = stored.with_suffix("." + str(os.getpid()))
            got = subprocess.run(
                ["curl", "-sL", "--compressed", "--max-time", "90", "-A", "privacy-consumer-law-check/1.0", "-H", "Accept-Language: en;q=0.5",
                 "-o", str(temporary), "-w", "%{http_code}", url.split("#")[0]], capture_output=True, text=True)
            if got.returncode == 0 and got.stdout == "200" and temporary.exists():
                temporary.replace(stored)
                break
            temporary.unlink(missing_ok=True)
            if got.returncode == 0 and got.stdout not in ("429", "502", "503", "504", "522"):
                break
    if not stored.exists():
        return None, "HTTP " + (got.stdout or "000")
    body = stored.read_bytes()
    if body[:5] == b"%PDF-":
        import pypdf
        try:
            return words("\n".join(sheet.extract_text() or "" for sheet in pypdf.PdfReader(io.BytesIO(body)).pages)), None
        except pypdf.errors.DependencyError:
            return None, "protected PDF, run: pip install cryptography"
    declared = re.search(rb"charset=[\"']?([\w-]+)", body[:3000])
    text = None
    for charset in ([declared.group(1).decode()] if declared else []) + ["utf-8", "cp1252"]:
        try:
            text = body.decode(charset)
            break
        except (UnicodeDecodeError, LookupError):
            continue
    if text is None:
        text = body.decode("latin-1")
    if text.lstrip()[:1] in "{[":
        try:
            found = []

            def walk(node):
                if isinstance(node, str):
                    found.append(node)
                elif isinstance(node, (list, dict)):
                    for child in node.values() if isinstance(node, dict) else node:
                        walk(child)
            walk(json.loads(text))
            text = " ".join(found)
        except ValueError:
            pass
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", text)
    return words(re.sub(r"(?s)<[^>]+>", " ", text)), None


def on_page(quote, text):
    at = 0
    for piece in re.split(r"\s*(?:\[?…\]?|\[?\.\.\.\]?)\s*", quote):
        piece = words(piece)
        if not piece:
            continue
        at = text.find(piece, at)
        if at < 0:
            return False
        at += len(piece)
    return True


def cases(data):
    """Real cases: who, how much and why must be complete, and the figure must be on the page too (see figure_on_page)."""
    problems = [f"missing key: {key}" for key in ("id", "name", "checked", "cases", "not_read") if key not in data]
    for number, item in enumerate(data.get("cases", [])):
        where = f"cases[{number}] {item.get('who')}"
        problems += [f"{where}: missing {key}" for key in CASE if not str(item.get(key, "")).strip()]
        problems += [f"{where}: bad {key} «{item.get(key)}»" for key, allowed in (("kind", {"answer", "fine", "good"}), ("topic", CASE_TOPICS), ("status", CASE_STATUS)) if item.get(key) not in allowed]
        if item.get("kind") == "answer" and not item.get("question"):
            problems.append(f"{where}: an answer needs its question")
        if item.get("kind") == "fine" and not re.match(r"none$|(?:[A-Z]{3}) [\d ]+(?:\.\d\d)?$", str(item.get("amount", ""))):
            problems.append(f"{where}: amount must be «EUR 1 200 000» or «none», not «{item.get('amount')}»")
        if not re.match(r"\d{4}(-\d\d){0,2}$", str(item.get("date", ""))):
            problems.append(f"{where}: bad date «{item.get('date')}»")
        if not 25 <= len(words(item.get("quote", ""))) or len(item.get("quote", "")) > 500:
            problems.append(f"{where}: quote too short or too long")
    return problems


def figure_on_page(amount, text):
    """«EUR 1 200 000» may stand on the page as 1.200.000, 1,200,000, 1.2 million or 1200000."""
    digits = re.sub(r"\D", "", str(amount).split(".")[0])
    if not digits or digits in text:
        return True
    value = int(digits)
    for size in (10 ** 9, 10 ** 6, 10 ** 3):
        if value >= size:
            short = f"{value / size:.3f}".rstrip("0").rstrip(".").replace(".", "")
            if re.search(short + r"0?0?(?:m|b|k|tys|tis|tsd|duizend|tuhat|tusen|thousand|ezer|χιλ|хил|mio|mln|mld)", text):
                return True
    return False


def structure(data, group):
    if group == "cases":
        return cases(data)
    problems, seen = [], set()
    today = datetime.date.today().isoformat()
    for key in ("id", "name", "checked", "entries", "opinions", "none_found", "not_read"):
        if key not in data:
            problems.append(f"missing key: {key}")
    for number, item in enumerate(data.get("entries", [])):
        where = f"entries[{number}] {item.get('topic')}"
        problems += [f"{where}: missing {key}" for key in ENTRY if not str(item.get(key, "")).strip()]
        if not STATUS.match(item.get("status", "")):
            problems.append(f"{where}: bad status «{item.get('status')}»")
        if item.get("source") not in SOURCES:
            problems.append(f"{where}: bad source «{item.get('source')}»")
        if len(words(item.get("quote", ""))) < 25:
            problems.append(f"{where}: quote too short to prove anything")
        if "web.archive.org" in item.get("url", "") and item.get("source") == "official":
            problems.append(f"{where}: an archived copy is not the official page, use private-consolidated")
        if len(item.get("quote", "")) > 500:
            problems.append(f"{where}: quote longer than 500 characters")
        if item.get("read", "") > today:
            problems.append(f"{where}: read date in the future")
        seen.add(item.get("topic"))
    for number, item in enumerate(data.get("opinions", [])):
        problems += [f"opinions[{number}]: missing {key}" for key in OPINION if not str(item.get(key, "")).strip()]
    for key, fields in (("none_found", ("topic", "looked_in", "note")), ("not_read", ("topic", "tried", "why"))):
        for number, item in enumerate(data.get(key, [])):
            problems += [f"{key}[{number}]: missing {field}" for field in fields if not item.get(field)]
            if not isinstance(item.get(fields[1]), list):
                problems.append(f"{key}[{number}]: {fields[1]} must be a list, one place each")
            seen.add(item.get("topic"))
    if group in TOPICS:
        problems += [f"topic not covered: {topic}" for topic in TOPICS[group] if topic not in seen]
        problems += [f"unknown topic: {topic}" for topic in seen if topic not in TOPICS[group]]
    return problems


def main():
    args = sys.argv[1:]
    offline = "--offline" in args
    files = [pathlib.Path(arg) for arg in args if arg != "--offline"]
    if not files:
        sys.exit(__doc__)
    failed = False
    for file in files:
        try:
            data = json.loads(file.read_text())
        except ValueError as error:
            print(f"{file}: not JSON: {error}")
            failed = True
            continue
        problems = structure(data, file.resolve().parent.name)
        proved = unreachable = 0
        if not offline:
            items = [("case", item) for item in data.get("cases", [])] + [("entry", item) for item in data.get("entries", [])] + [("opinion", item) for item in data.get("opinions", [])]
            urls = {item["url"] for _, item in items if item.get("url")}
            with concurrent.futures.ThreadPoolExecutor(6) as pool:
                pages = dict(zip(urls, pool.map(page, urls)))
            for kind, item in items:
                text, error = pages.get(item.get("url"), (None, "no url"))
                label = f"{item.get('topic')} · {item.get('url')}"
                if text is None:
                    unreachable += 1
                    if not item.get("manual_read"):
                        problems.append(f"page not opened ({error}): {label}")
                elif kind in ("entry", "case") and not on_page(item.get("quote", ""), text):
                    problems.append(f"QUOTE NOT ON PAGE: {label} «{item.get('quote', '')[:90]}»")
                elif kind == "case" and item.get("kind") == "fine" and not figure_on_page(item.get("amount", ""), text):
                    problems.append(f"AMOUNT NOT ON PAGE: {label} «{item.get('amount')}»")
                elif kind == "case" and not re.search("not named|sole trader|doctor|unnamed", str(item.get("who"))) and words(re.split(r",| and |\(", str(item.get("who")))[0]) not in text:
                    problems.append(f"NAME NOT ON PAGE: {label} «{item.get('who')}»")
                elif kind == "opinion" and words(item.get("author", "?")) not in text:
                    problems.append(f"AUTHOR NOT ON PAGE: {label} «{item.get('author')}»")
                else:
                    proved += 1
        print(f"{file}: " + (f"{len(data['cases'])} cases, " if "cases" in data else f"{len(data.get('entries', []))} rules, {len(data.get('opinions', []))} opinions, ")
              + f"{proved} proved on page, {unreachable} not reachable, {len(problems)} problems")
        for problem in problems:
            print("  - " + problem)
        failed = failed or bool(problems)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
