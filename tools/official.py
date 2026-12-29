#!/usr/bin/env python3
"""Write the official texts of directive 2011/83/EU in the 24 languages: withdrawal form, instructions, words on the buttons.

  python3 tools/official.py [--cache DIR]

Everything comes from the consolidated directive in each language, at the Publications Office of the EU. The words of the
buttons are listed below by hand and must be found in article 8(2) or 11a of that language, or the program stops.
"""
import argparse
import concurrent.futures
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/privacy-consumer-law"
sys.path.insert(0, str(SKILL / "scripts"))
import law  # noqa: E402

ACT = "02011L0083-20260927"
URL = f"http://publications.europa.eu/resource/celex/{ACT}"
# language: code of the Publications Office, order button (8(2)), withdrawal function (11a(1)), confirmation function (11a(3))
WORDS = {
    "bg": ("bul", "поръчка със задължение за плащане", "откажете се от договора тук", "потвърждавам отказа"),
    "cs": ("ces", "objednávka zavazující k platbě", "zde odstoupit od smlouvy", "potvrdit odstoupení od smlouvy"),
    "da": ("dan", "ordre med betalingsforpligtelse", "Fortryd aftale", "Bekræft fortrydelse"),
    "de": ("deu", "zahlungspflichtig bestellen", "Vertrag widerrufen", "Widerruf bestätigen"),
    "el": ("ell", "παραγγελία με υποχρέωση πληρωμής", "Πατήστε εδώ για υπαναχώρηση", "επιβεβαίωση υπαναχώρησης"),
    "en": ("eng", "order with obligation to pay", "withdraw from contract here", "confirm withdrawal"),
    "es": ("spa", "pedido con obligación de pago", "desistir del contrato aquí", "confirmar desistimiento"),
    "et": ("est", "tellimus koos maksekohustusega", "Taganen lepingust", "Kinnitan taganemise"),
    "fi": ("fin", "tilaukseen liittyy maksuvelvollisuus", "Peruuta sopimus tästä", "Vahvista peruuttaminen"),
    "fr": ("fra", "commande avec obligation de paiement", "renoncer au contrat ici", "confirmer la rétractation"),
    "ga": ("gle", "order with obligation to pay", "tarraing siar ón gconradh anseo", "dearbhaigh an tarraingt siar"),
    "hr": ("hrv", "narudžba s obvezom plaćanja", "odustati od ugovora", "potvrditi odustajanje"),
    "hu": ("hun", "fizetési kötelezettséggel járó megrendelés", "elállás a szerződéstől", "elállás megerősítése"),
    "it": ("ita", "ordine con obbligo di pagare", "recedere dal contratto qui", "conferma recesso"),
    "lt": ("lit", "užsakymas su mokėjimo pareiga", "atsisakyti sutarties čia", "patvirtinti sutarties atsisakymą"),
    "lv": ("lav", "pasūtījums ar pienākumu maksāt", "Atteikties no līguma", "Apstiprināt atteikumu"),
    "mt": ("mlt", "ordni b'obbligu ta’ pagament", "irtira mill-kuntratt hawnhekk", "ikkonferma r-reċess"),
    "nl": ("nld", "bestelling met betalingsverplichting", "hier de overeenkomst herroepen", "herroeping bevestigen"),
    "pl": ("pol", "zamówienie z obowiązkiem zapłaty", "odstąp od umowy tutaj", "potwierdź odstąpienie od umowy"),
    "pt": ("por", "encomenda com obrigação de pagar", "retrate-se do contrato aqui", "confirmar retratação"),
    "ro": ("ron", "comandă ce implică o obligație de plată", "retrageți-vă din contract aici", "confirmați retragerea"),
    "sk": ("slk", "objednávka s povinnosťou platby", "odstúpiť od zmluvy tu", "potvrdiť odstúpenie od zmluvy"),
    "sl": ("slv", "naročilo z obveznostjo plačila", "kliknite tukaj za odstop od pogodbe", "potrdi odstop od pogodbe"),
    "sv": ("swe", "beställning förenad med betalningsskyldighet", "ångra avtalet här", "bekräfta frånträde"),
}


def read(language, cache):
    file = cache / f"{language}.txt"
    if not file.exists():
        page = law.fetch(URL, {"Accept": "application/xhtml+xml, text/html", "Accept-Language": WORDS[language][0]})
        file.write_text("\n".join(law.lines(page)), encoding="utf-8")
    return file.read_text(encoding="utf-8").split("\n")


def tidy(lines):
    """Out go the marks of the consolidated edition; a number, a letter or a dash goes back in front of its own line."""
    out, waiting = [], ""
    for line in lines:
        line = re.sub(r"\s+([,;:.])", r"\1", re.sub(r"\s*[►▼◄](?:[A-Z]\d+)?\s*", " ", line)).strip()
        line = re.sub(r"\(\s*\*1\s*\)", "(*)", line)
        if not line:
            continue
        if re.fullmatch(r"—|\d+\.?|\(?\w{1,2}\)", line):
            waiting += line + " "
            continue
        out.append(waiting + line)
        waiting = ""
    return out


def annex(lines):
    form = max(number for number, line in enumerate(lines) if re.match(r"[BБВ]\.\s", line))
    start = max(number for number in range(form) if re.match(r"[AА]\.\s|Α\.\s", lines[number]))
    end = next(number for number in range(form, len(lines)) if re.search(r"^II\b|\bII\W*$", lines[number]) and len(lines[number]) < 25)
    note = next(line for line in reversed(lines) if re.match(r"\(\s*\*1\s*\)", line))
    return tidy(lines[start:form]), tidy(lines[form:end]) + [re.sub(r"\(\s*\*1\s*\)", "(*)", note)]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cache", default=str(ROOT / ".cache/official"))
    cache = pathlib.Path(parser.parse_args().cache)
    cache.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        texts = dict(zip(WORDS, pool.map(lambda language: read(language, cache), WORDS)))
    today, folder, words, lost = datetime.date.today().isoformat(), SKILL / "documents/official", {}, []
    folder.mkdir(parents=True, exist_ok=True)
    source = f"Source: directive 2011/83/EU, consolidated text of 27 September 2026, <{URL}>, read {today}. © European Union, reuse allowed with the source (decision 2011/833/EU)."
    for language, (_, order, withdraw, confirm) in WORDS.items():
        whole = "\n".join(texts[language])
        lost += [f"{language}: «{one}» is not in the directive" for one in (order, withdraw, confirm) if one not in whole]
        instructions, form = annex(texts[language])
        words[language] = {"order": order, "withdraw": withdraw, "confirm": confirm, "form": [re.sub(r"^— |\s*\(\*\)", "", one) for one in form[2:-1]]}
        (folder / f"withdrawal-{language}.md").write_text("\n\n".join([f"<!-- {source} Use it whole and unchanged: only the brackets are yours. -->", f"## {form[0]}", *form[1:], "---", f"## {instructions[0]}", *instructions[1:]]) + "\n", encoding="utf-8")
    if lost:
        sys.exit("\n".join(lost))
    (folder / "words.json").write_text(json.dumps({"source": source, "words": words}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rows = [f"| {language} | {order} | {withdraw} | {confirm} | [text](withdrawal-{language}.md) |" for language, (_, order, withdraw, confirm) in WORDS.items()]
    (folder / "buttons.md").write_text("\n".join([
        "# The official words, in 24 languages", "", "What the directive itself writes on the buttons, article 8(2) and article 11a. Clear words with the same meaning are allowed. **National law decides**: a country can have its own words, so read `precontract` and `withdrawal` in the country page before you use these. "
        "In the Irish text the order button is written in English.", "",
        "| Language | Order that costs money | Withdraw, first step | Withdraw, confirmation | Form and instructions |", "|---|---|---|---|---|", *rows, "", source, "", "Generated by tools/official.py: do not edit.", ""]), encoding="utf-8")
    print(f"{len(words)} languages")


if __name__ == "__main__":
    main()
