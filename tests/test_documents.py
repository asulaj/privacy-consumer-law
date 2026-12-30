"""The document checker: one good notice passes, each way of spoiling it is caught. The company is invented."""
import copy
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECK = ROOT / "skills/privacy-consumer-law/documents/check.py"
sys.path.insert(0, str(CHECK.parent))
import check  # noqa: E402

FACTS = {
    "company": {"name": "Bad Shop S.r.l.", "address": "Via Inventata 1, 20100 Milano", "email": "privacy@bad-shop.example", "from": "the owner"},
    "product": {"what": "online fitness programme", "from": "the owner"},
    "countries": ["IT"],
    "tags": ["ai", "health", "sells", "vendors", "consent"],
    "purposes": [
        {"id": "account", "for": "run the account", "data": "name, email", "basis": "contract", "keep": "until the account is closed", "from": "schema.prisma:3"},
        {"id": "orders", "for": "sell and invoice", "data": "orders", "basis": "legal obligation", "keep": "10 years", "from": "the owner"},
        {"id": "coach", "for": "suggest exercises", "data": "injuries", "basis": "explicit consent", "keep": "12 months", "from": "coach.ts:9"},
    ],
    "vendors": [{"name": "Stripe", "does": "payments", "country": "Ireland", "from": "package.json:1"}, {"name": "OpenAI", "does": "the coach", "country": "Ireland", "from": "package.json:1"}],
    "unknown": ["Which certificate the hosting company has."],
}

BODY = {
    "who": "Bad Shop S.r.l. (Via Inventata 1, 20100 Milano, privacy@bad-shop.example) decides why and how your data is used.",
    "what-why": "| Why | What | Because | How long |\n|---|---|---|---|\n| To run your account | Name, email | You signed up for it | Until you close it | <!-- p:account -->\n| To sell and invoice | Orders | The tax law says so | 10 years | <!-- p:orders -->\n| To suggest exercises | Injuries you write | You said yes | 12 months | <!-- p:coach -->",
    "special": "Injuries are health data. We use them only for the coach, and only if you say yes. You can take it back in the profile.",
    "who-receives": "Stripe takes the payments. OpenAI runs the coach. Both work for us, under a contract, and only for this.",
    "abroad": "Your data stays in the European Economic Area. We checked where the support teams of both companies read it from.",
    "how-long": "The table above says how long we keep each thing. After that a job deletes it every night.",
    "rights": "You can see, correct, download and delete your data in the profile, or write to us. We answer within one month, for free.",
    "object": "You can say no to a use of your data. Write to us and tell us which one. For advertising we always stop.",
    "machine": "The coach suggests exercises from what you write. It decides nothing about your price or your contract.",
    "ai": "The coach is a machine, made with a model of OpenAI. It can be wrong. Our trainers do not read what you write to it.",
    "complain": "You can complain to the data protection authority of your country. In Italy it is the Garante per la protezione dei dati personali.",
    "changes": "This is version 1, of 29 December 2026. If something important changes we write to you before.",
}

LAWYER = "\n<!-- lawyer -->\n- Section special: is consent the right basis for injuries?\n- Nobody confirmed the hosting certificate.\n- Section how-long: are 10 years right for orders without an invoice?\n<!-- /lawyer -->\n"


def paper(body=None, head=None, lawyer=LAWYER, national=True, facts=FACTS, kind="privacy-notice"):
    top = {"document": kind, "countries": "IT", "language": "en", "version": "1", "date": "2026-12-29", **(head or {})}
    text = "".join(f"<!-- {key}: {value} -->\n" for key, value in top.items() if value)
    for section in check.DOCUMENTS[kind]["sections"]:
        words = (body if body is not None else BODY).get(section["id"])
        if words is None:
            text += f"\n<!-- {section['id']}: not needed because nothing in the product is about this -->\n"
        elif words:
            text += f"\n<!-- {section['id']} -->\n## {section['title']}\n\n{words}\n"
    if national:
        lines = [f"  {place} {topic}: read, used where it applies" for place, topic in sorted(check.national(check.DOCUMENTS[kind], facts))]
        text += "\n<!-- national rules read\n" + "\n".join(lines) + "\n-->\n"
    return text + lawyer


class Documents(unittest.TestCase):
    def judge(self, text, facts=FACTS, scan=None):
        with tempfile.TemporaryDirectory() as folder:
            file = pathlib.Path(folder) / "notice.md"
            file.write_text(text, encoding="utf-8")
            return check.about(check.Paper(file), facts, scan)

    def stops(self, *args, **kwargs):
        return [words for level, words in self.judge(*args, **kwargs) if level == "STOP"]

    def spoiled(self, section, words):
        return self.stops(paper({**BODY, section: words}))

    def assertSays(self, found, words):
        self.assertTrue(any(words in one for one in found), f"nobody said «{words}»: {found}")

    def test_the_good_one_passes(self):
        self.assertEqual(self.stops(paper()), [])
        self.assertEqual([words for level, words in check.about_facts(FACTS, None) if level == "STOP"], [])

    def test_what_nobody_knows_goes_to_the_lawyer(self):
        self.assertIn(("LAWYER", "Nobody could say: Which certificate the hosting company has."), check.about_facts(FACTS, None))

    def test_a_missing_section(self):
        self.assertSays(self.stops(paper({**BODY, "rights": ""})), "Missing: «")

    def test_an_empty_section(self):
        self.assertSays(self.spoiled("rights", "See above."), "is empty")

    def test_leaving_out_what_the_product_does(self):
        self.assertSays(self.stops(paper({**BODY, "special": None})), "the facts or the code say «health»")

    def test_the_code_decides_too(self):
        self.assertSays(self.stops(paper({**BODY, "children": None}), scan={"tags": ["minors"], "findings": []}), "say «minors»")

    def test_a_hole_is_not_an_error_but_it_is_not_finished(self):
        found = self.judge(paper({**BODY, "abroad": "Your data goes to [[country, ask the vendor]] with the standard clauses of the Commission."}))
        self.assertTrue(any(level == "FILL" and "ask the vendor" in words for level, words in found))

    def test_forbidden_words(self):
        for words, why in (
            ("By continuing to use the site you accept this notice and everything in it.", "is not a consent"),
            ("Continuando la navigazione accetti il trattamento dei tuoi dati personali.", "is not a consent"),
            ("Durch die weitere Nutzung der Seite stimmen Sie der Verarbeitung zu.", "is not a consent"),
            ("We may change this notice at any time, and it is on you to read it again.", "right to change everything"),
            ("Ci riserviamo di modificare le condizioni in qualsiasi momento, senza preavviso.", "right to change everything"),
            ("Wir können diese Bedingungen jederzeit ändern, wenn wir es wollen.", "right to change everything"),
            ("Our service is fully GDPR compliant, and this is all you need to know.", "Nobody can promise this"),
            ("You can use https://ec.europa.eu/consumers/odr to complain about us.", "platform for online disputes is closed"),
            ("All sales are final and the membership is non-refundable in every case.", "hides the withdrawal"),
            ("Per ogni controversia è competente in via esclusiva il tribunale di Milano.", "court of their own country"),
        ):
            with self.subTest(words):
                self.assertSays(self.spoiled("changes", words), why)

    def test_an_invented_number(self):
        self.assertSays(self.spoiled("how-long", "We keep your messages for 7 years after the last one that you write."), "«7 years» is in the document")

    def test_a_number_that_the_law_gives(self):
        self.assertEqual(self.spoiled("rights", "You can see, correct and delete your data. If your request is difficult we may need 2 months more, and we tell you."), [])

    def test_amounts_are_the_same_in_every_language(self):
        self.assertEqual(set(check.amounts("30 giorni, 1.200,50 €, 14 Tage, 2 mois, 4 %, 5 años")), {("30", "day"), ("1200.50", "money"), ("14", "day"), ("2", "month"), ("4", "percent"), ("5", "year")})
        self.assertEqual(set(check.amounts("thirty days, €1,200.50, one month, $20.00")), {("30", "day"), ("1200.50", "money"), ("1", "month"), ("20", "money")})

    def test_an_invented_address(self):
        self.assertSays(self.spoiled("who", "Bad Shop S.r.l. decides why and how your data is used. Write to dpo@bad-shop.example."), "dpo@bad-shop.example")

    def test_a_purpose_without_a_row(self):
        self.assertSays(self.spoiled("what-why", BODY["what-why"].split("| To suggest")[0]), "«coach» is in the facts and has no row")

    def test_a_row_that_nobody_declared(self):
        self.assertSays(self.spoiled("what-why", BODY["what-why"] + "\n| To sell your data | Everything | We like it | Forever | <!-- p:resale -->"), "«resale» is not one of the purposes")

    def test_two_different_periods(self):
        self.assertSays(self.spoiled("what-why", BODY["what-why"].replace("| 12 months |", "| 10 years |")), "its row says something else")

    def test_a_vendor_in_the_code_that_nobody_declared(self):
        scan = {"tags": [], "findings": [{"detector": "vendor", "what": "Mixpanel (analytics) is in the code"}, {"detector": "vendor", "what": "Stripe (payments) is in the code"}]}
        found = [words for level, words in check.about_facts(FACTS, scan) if level == "STOP"]
        self.assertEqual(len(found), 1)
        self.assertIn("Mixpanel", found[0])

    def test_facts_without_a_source_or_an_interest(self):
        facts = copy.deepcopy(FACTS)
        facts["purposes"][0].update(basis="legitimate interest")
        facts["vendors"][0]["from"] = ""
        found = [words for level, words in check.about_facts(facts, None) if level == "STOP"]
        self.assertSays(found, "the interest is not named")
        self.assertSays(found, "vendors Stripe: missing from")

    def test_national_rules_not_read(self):
        self.assertSays(self.stops(paper(national=False)), "national rules on")

    def test_the_scanner_can_be_wrong_with_a_reason(self):
        facts = {**FACTS, "not_tags": [{"tag": "minors", "why": "the word child is about child processes"}]}
        scan = {"tags": ["minors"], "findings": []}
        self.assertEqual(self.stops(paper({**BODY, "children": None}, facts=facts), facts=facts, scan=scan), [])
        self.assertTrue(any(level == "LAWYER" and "child processes" in words for level, words in check.about_facts(facts, scan)))

    def test_unknown_is_not_a_fact(self):
        facts = copy.deepcopy(FACTS)
        facts["vendors"][0]["country"] = "unknown"
        self.assertTrue(any(level == "FILL" and "nobody knows country" in words for level, words in check.about_facts(facts, None)))

    def test_the_wrong_language(self):
        self.assertTrue(any("people read «it»" in words for level, words in self.judge(paper()) if level == "READ"))
        self.assertFalse(any("people read «it»" in words for level, words in self.judge(paper(head={"language": "it"})) if level == "READ"))

    def test_the_official_form_is_not_rewritten(self):
        for language in ("en", "it", "bg"):
            with self.subTest(language):
                text = check.skeleton(check.DOCUMENTS["withdrawal-pack"], FACTS, None, language)
                self.assertFalse([words for words in self.stops(text) if "official" in words])
                last = check.OFFICIAL[language]["form"][4]
                self.assertSays(self.stops(text.replace(last, "Your order number")), "is not here as the law prints it")

    def test_the_official_words_exist_in_every_language(self):
        self.assertEqual(len(check.OFFICIAL), 24)
        for language, words in check.OFFICIAL.items():
            self.assertTrue(all(words[key] for key in ("order", "withdraw", "confirm")) and len(words["form"]) >= 7, language)

    def test_a_document_left_out_on_purpose(self):
        def quiet(facts):
            return [words for level, words in check.together([], facts) if level == "READ" and "breach-plan" in words]
        self.assertTrue(quiet(FACTS))
        self.assertFalse(quiet({**FACTS, "documents_not_written": [{"id": "breach-plan", "why": "the company has one already"}]}))

    def test_no_questions_for_the_lawyer(self):
        self.assertSays(self.stops(paper(lawyer="")), "has 0 real questions")
        self.assertSays(self.stops(paper(lawyer="\n<!-- lawyer -->\n- [[a question]]\n- Is it fine?\n<!-- /lawyer -->\n")), "has 1 real questions")

    def test_changed_after_the_lawyer(self):
        self.assertSays(self.stops(paper(head={"reviewed by": "A. Lawyer, Milan bar, 2026-12-01"})), "changed after the lawyer read it")

    def run_it(self, text, *more):
        with tempfile.TemporaryDirectory() as folder:
            folder = pathlib.Path(folder)
            (folder / "notice.md").write_text(text, encoding="utf-8")
            (folder / "facts.json").write_text(json.dumps(FACTS), encoding="utf-8")
            done = subprocess.run([sys.executable, str(CHECK), str(folder / "notice.md"), "--facts", str(folder / "facts.json"), *more, "--publish", str(folder / "public.md")], capture_output=True, text=True)
            public = folder / "public.md"
            return done, public.read_text(encoding="utf-8") if public.exists() else None

    def test_not_published_without_a_lawyer(self):
        done, public = self.run_it(paper())
        self.assertEqual(done.returncode, 1)
        self.assertIn("No lawyer has read it", done.stderr)
        self.assertIsNone(public)

    def test_published_clean_after_the_lawyer(self):
        done, public = self.run_it(paper(head={"reviewed by": "A. Lawyer, Milan bar, 2026-12-30"}))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertNotIn("<!--", public)
        self.assertNotIn("right basis for injuries", public)
        self.assertIn("Stripe takes the payments", public)

    def test_european_phrases_do_not_block_an_american_document(self):
        words = "The service is provided as is. By continuing to use the site you consent to our emails."
        american = self.judge(paper({"near-button": words}, {"countries": "US-CA"}, facts={**FACTS, "countries": ["US-CA"]}, kind="us-subscription-terms"), {**FACTS, "countries": ["US-CA"]})
        self.assertFalse([said for _, said in american if "as is" in said])
        self.assertEqual([level for level, said in american if "is not a consent" in said], ["READ"])
        european = self.judge(paper({"who": words}))
        self.assertTrue([said for level, said in european if level == "STOP" and "as is" in said])
        self.assertTrue([said for level, said in european if level == "STOP" and "is not a consent" in said])

    def test_every_skeleton_has_every_section_and_is_not_ready(self):
        facts = {**FACTS, "countries": ["IT", "US-CA"]}
        for name, spec in check.DOCUMENTS.items():
            with self.subTest(name):
                text = check.skeleton(spec, facts, None)
                for section in spec["sections"]:
                    self.assertIn(f"<!-- {section['id']}", text)
                found = self.judge(text, facts)
                self.assertTrue(any(level == "FILL" for level, _ in found))
                self.assertFalse([words for level, words in found if level == "STOP" and "real questions" not in words and "has no row" not in words and "is not named" not in words], name)


if __name__ == "__main__":
    unittest.main()
