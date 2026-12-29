#!/usr/bin/env python3
"""The DPO's own exam: planted violations must be found, an honest report must pass the gate, a lying one must not.

  python3 tests/test_dpo.py
"""
import copy
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
DPO = HERE.parent / "skills/privacy-consumer-law/dpo"
SHOP = HERE / "bad-shop"
CHECKS = {one["id"]: one for one in json.loads((DPO / "checks.json").read_text(encoding="utf-8"))["checks"]}

# What is planted in tests/bad-shop, and the check that must turn red. One wrong pattern here means a real product goes through.
PLANTED = [
    ("CONS-1", "prisma/schema.prisma", "stored as «yes»"), ("CONS-1", "web/index.html", "already ticked"), ("CONS-2", "web/index.html", "together"),
    ("CONS-8", "web/index.html", "before anyone chose"), ("CONS-10", "", "unsubscribe"), ("HOST-4", "web/index.html", "shames"),
    ("INFO-4", "package.json", "Mixpanel"), ("INFO-4", "package.json", "OpenAI"), ("INFO-4", "package.json", "SendGrid"), ("INFO-4", "package.json", "Sentry"),
    ("INFO-4", "web/index.html", "Meta"), ("RIGHT-1", "", "no account deletion"), ("RIGHT-1", "prisma/schema.prisma", "HealthEntry"),
    ("SAFE-1", "src/auth/signup.ts", "certificate checks"), ("SAFE-3", "src/auth/signup.ts", "written to a log"), ("SHOP-4", "src/checkout/Paywall.tsx", "withdrawal"),
    ("SHOP-7", "src/checkout/Paywall.tsx", "already chosen"), ("SHOP-9", "src/checkout/Paywall.tsx", "30 days"), ("SHOP-16", "web/index.html", "no longer exists"),
    ("SUBS-1", "src/checkout/Paywall.tsx", "no way to cancel"),
]


def run(*words):
    done = subprocess.run([sys.executable, *map(str, words)], capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


def scan(folder, out):
    code, text = run(DPO / "scan.py", folder, "--json", out, "--all")
    if not out.is_file():
        raise AssertionError(f"the scan wrote nothing (exit {code}): {text[-800:]}")
    return json.loads(out.read_text(encoding="utf-8"))


def honest(found):
    """A report a careful person could sign: every red is a finding, everything nobody showed is «not proven»."""
    reds = {}
    for item in found["findings"]:
        if item["level"] == "red":
            reds.setdefault(item["check"], []).append(item["id"])
    report = {
        "facts": {"product": "An invented shop that sells a monthly plan", "people": "Customers in Italy", "countries": ["IT"], "controller": "Bad Shop, an invented company", "staff": "4", "ages": "18 and over", "sells": "A plan that renews"},
        "checks": {}, "findings": [], "dismissed": {}, "for_the_lawyer": ["Which withdrawal exception applies to the monthly plan?"],
    }
    for name, check in CHECKS.items():
        if check["region"] != "eu":
            continue
        if name in reds:
            key = f"F-{name}"
            report["checks"][name] = {"verdict": "fail", "findings": [key]}
            report["findings"].append({
                "id": key, "check": name, "severity": check["severity"], "title": f"{name} is broken in this shop", "evidence": [{"scan": one} for one in reds[name]], "law": check["law"][:1],
                "why": check["breach"], "do": "Repair it where the scan points, then scan again.", "done_when": "The scan is silent on it and a person has read the code."})
        else:
            report["checks"][name] = {"verdict": "not_proven", "why": "Nobody showed anything about it. The document or the code that answers it would prove it."}
    return report


class Scanner(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.found = scan(SHOP, pathlib.Path(cls.temp.name) / "scan.json")

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_every_planted_violation_is_red(self):
        reds = [item for item in self.found["findings"] if item["level"] == "red"]
        for check, file, words in PLANTED:
            with self.subTest(check=check, words=words):
                self.assertTrue(any(item["check"] == check and words in item["what"] and (not file or item["file"] == file) for item in reds), f"{check} «{words}» was not found in {file or 'the repository'}")

    def test_a_small_way_to_refuse_is_amber(self):
        self.assertTrue(any(item["check"] == "CONS-8" and item["level"] == "amber" and "only a link" in item["what"] and item["file"] == "web/banner.html" for item in self.found["findings"]))

    def test_no_personal_data_is_printed(self):
        text = json.dumps(self.found, ensure_ascii=False)
        for secret in ("anna@posta-uno.it", "IT40S0542811101000000123457"):
            self.assertNotIn(secret, text)

    def folder(self, files):
        folder = pathlib.Path(tempfile.mkdtemp(dir=self.temp.name))
        for name, text in files.items():
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            (folder / name).write_text(text, encoding="utf-8")
        return scan(folder, folder.parent / f"{folder.name}.json")

    def test_secrets_and_real_looking_numbers(self):
        body = "K0300203280839251746035"  # invented; the check digits are computed, because the public samples are ignored on purpose
        digits = "".join(str(int(one, 36)) for one in body + "IT00")
        iban = f"IT{98 - int(digits) % 97:02d}{body}"
        found = self.folder({"a.ts": 'const key = "' + "sk_" + "live_" + "4eC39HqLyjWDarjtT1zdp7dc" + '"\n', "b.csv": f"name,iban\nInvented,{iban}\n"})
        reds = [item for item in found["findings"] if item["level"] == "red"]
        self.assertTrue(any(item["check"] == "SAFE-1" and item["file"] == "a.ts" for item in reds), "a live payment key was not found")
        self.assertTrue(any(item["check"] == "SAFE-4" and item["file"] == "b.csv" for item in reds), "a valid IBAN was not found")
        self.assertNotIn(iban, json.dumps(found))
        self.assertNotIn("4eC39HqLyjWDarjtT1zdp7dc", json.dumps(found))

    def test_clean_code_is_silent(self):
        found = self.folder({"sum.ts": "export const sum = (a: number, b: number) => a + b\n", "README.md": "# Sums\n\nAdds two numbers.\n"})
        self.assertEqual([item for item in found["findings"] if item["level"] == "red"], [])


class Gate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.folder = pathlib.Path(cls.temp.name)
        cls.found = scan(SHOP, cls.folder / "scan.json")
        cls.report = honest(cls.found)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def gate(self, report, *more):
        (self.folder / "report.json").write_text(json.dumps(report), encoding="utf-8")
        return run(DPO / "gate.py", self.folder / "report.json", "--root", SHOP, "--scan", self.folder / "scan.json", *more)

    def rejected(self, change, words):
        report = copy.deepcopy(self.report)
        change(report)
        code, text = self.gate(report)
        self.assertEqual(code, 3, f"a lie went through: {text[:600]}")
        self.assertIn(words, text)

    def test_an_honest_report_passes_and_says_stop(self):
        code, text = self.gate(self.report)
        self.assertEqual(code, 1, text[:2000])
        self.assertTrue(text.startswith("# STOP."), text[:80])
        self.assertIn("## Not proven", text)
        self.assertIn("A licensed lawyer must review this", text)

    def test_nothing_broken_but_nothing_shown_is_still_a_no(self):
        report = copy.deepcopy(self.report)
        for one in report["findings"]:
            one.update(severity="fix", why_lower="The shop is closed to the public until the end of the month.")
        code, text = self.gate(report)
        self.assertEqual(code, 1, text[:2000])
        self.assertTrue(text.startswith("# NOT PROVEN."), text[:80])

    def test_a_stop_lowered_in_silence(self):
        self.rejected(lambda r: next(one for one in r["findings"] if one["check"] == "SAFE-1").update(severity="fix"), "is normally a stop")

    def test_a_pass_on_somebodys_word(self):
        self.rejected(lambda r: r["checks"].update({"RISK-1": {"verdict": "pass", "evidence": [{"told_by": "the owner", "text": "We did the assessment last year", "read": "2026-12-29"}]}}), "does not make a pass")

    def test_a_pass_on_a_line_of_the_scan(self):
        self.rejected(lambda r: r["checks"].update({"RISK-1": {"verdict": "pass", "evidence": [{"scan": self.found["findings"][0]["id"]}]}}), "does not make a pass")

    def test_a_document_that_does_not_say_that(self):
        self.rejected(lambda r: r["checks"].update({"KIDS-3": {"verdict": "pass", "evidence": [{"document": "docs/privacy-policy.md", "text": "Your data is erased after thirty days", "read": "2026-12-29"}]}}), "is not in docs/privacy-policy.md")

    def test_not_applicable_with_proof_is_accepted(self):
        report = copy.deepcopy(self.report)
        report["checks"]["ROLE-7"] = {"verdict": "not_applicable", "why": "The company is established in Italy, so no representative is due.", "evidence": [{"told_by": "the owner", "text": "Bad Shop S.r.l. is an Italian company", "read": "2026-12-29"}]}
        self.assertEqual(self.gate(report)[0], 1)

    def test_american_questions_wait_for_american_people(self):
        self.assertNotIn("US-4", self.gate(self.report)[1])
        self.rejected(lambda r: r["facts"].update(countries=["IT", "US-CA"]), "US-4: not answered")

    def test_countries_in_words(self):
        self.rejected(lambda r: r["facts"].update(countries=["Italy"]), "must be a list of codes")

    def test_a_blank_report(self):
        code, text = run(DPO / "gate.py", "--blank", "IT,DE")
        self.assertEqual(code, 0)
        self.assertEqual(self.gate(json.loads(text))[0], 3)

    def test_line_that_does_not_say_that(self):
        self.rejected(lambda r: r["findings"][0].update(evidence=[{"file": "src/auth/signup.ts", "line": 3, "text": "consent.save(user, version)"}]), "is not at src/auth/signup.ts:3")

    def test_line_far_from_the_words(self):
        self.rejected(lambda r: r["findings"][0].update(evidence=[{"file": "prisma/schema.prisma", "line": 900, "text": "marketingConsent Boolean"}]), "not line 900")

    def test_file_that_does_not_exist(self):
        self.rejected(lambda r: r["findings"][0].update(evidence=[{"file": "src/consent.ts", "line": 1, "text": "export const consent"}]), "does not exist")

    def test_file_outside_the_repository(self):
        self.rejected(lambda r: r["findings"][0].update(evidence=[{"file": "../test_dpo.py", "line": 1, "text": "#!/usr/bin/env python3"}]), "does not exist")

    def test_search_with_the_wrong_count(self):
        self.rejected(lambda r: r["findings"][0].update(evidence=[{"search": "rejectUnauthorized", "in": "src/", "hits": 0}]), "gives 1 hits")

    def test_invented_article(self):
        self.rejected(lambda r: r["findings"][0].update(law=["acts/eu-privacy/GDPR/399(9)"]), "has no rule named")

    def test_article_from_memory(self):
        self.rejected(lambda r: r["findings"][0].update(law=["GDPR art. 7"]), "is not a rule of this skill")

    def test_no_article(self):
        self.rejected(lambda r: r["findings"][0].update(law=[]), "preference, not a finding")

    def test_pass_on_a_red_check(self):
        def lie(report):
            report["checks"]["SAFE-1"] = {"verdict": "pass", "evidence": [{"file": "src/auth/signup.ts", "line": 9, "text": "const agent"}]}
            report["findings"] = [one for one in report["findings"] if one["check"] != "SAFE-1"]
        self.rejected(lie, "passes, while the scan is red on it")

    def test_red_that_nobody_mentions(self):
        def lie(report):
            next(one for one in report["findings"] if one["check"] == "SAFE-1")["evidence"] = [{"search": "rejectUnauthorized", "in": "src/", "hits": 1}]
        self.rejected(lie, "red and ignored")

    def test_dismissed_without_proof(self):
        def lie(report):
            report["checks"]["SAFE-1"] = {"verdict": "not_proven", "why": "The certificate setting is only for the test machine, they say."}
            report["findings"] = [one for one in report["findings"] if one["check"] != "SAFE-1"]
            report["dismissed"] = {item["id"]: {"why": "It is only used on the test machine."} for item in self.found["findings"] if item["check"] == "SAFE-1"}
        self.rejected(lie, "An opinion is not evidence")

    def test_not_applicable_against_the_scan(self):
        self.rejected(lambda r: r["checks"].update({"SUBS-2": {"verdict": "not_applicable", "why": "We do not have subscriptions in this product at all."}}), "cannot be skipped")

    def test_question_without_an_answer(self):
        self.rejected(lambda r: r["checks"].pop("RISK-1"), "not answered")

    def test_soft_words(self):
        self.rejected(lambda r: r["checks"]["RISK-1"].update(why="The assessment is probably somewhere in the shared folder."), "how people talk when they did not look")

    def test_unknown_people(self):
        self.rejected(lambda r: r["facts"].update(countries=""), "«countries» is missing")

    def test_cookie_question_without_opening_the_site(self):
        self.rejected(lambda r: r["checks"].update({"CONS-9": {"verdict": "pass", "evidence": [{"file": "web/index.html", "line": 2, "text": "googletagmanager"}]}}), "nobody opened the site")

    def test_partial_scan(self):
        found = dict(self.found, partial=True)
        (self.folder / "partial.json").write_text(json.dumps(found), encoding="utf-8")
        (self.folder / "report.json").write_text(json.dumps(self.report), encoding="utf-8")
        code, text = run(DPO / "gate.py", self.folder / "report.json", "--root", SHOP, "--scan", self.folder / "partial.json")
        self.assertEqual(code, 3)
        self.assertIn("covers only changed files", text)


if __name__ == "__main__":
    unittest.main(verbosity=1)
