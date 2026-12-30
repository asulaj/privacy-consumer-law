"""What scripts/rules.py prints for the countries a company picks. Run: python3 -m unittest tests.test_rules"""
import json
import pathlib
import re
import shlex
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULES = ROOT / "skills/privacy-consumer-law/scripts/rules.py"
CHECKS = json.loads((ROOT / "skills/privacy-consumer-law/dpo/checks.json").read_text(encoding="utf-8"))["checks"]


def rules(*words):
    done = subprocess.run([sys.executable, str(RULES), *words], capture_output=True, text=True)
    return done.stdout + done.stderr


def case_places(text):
    return set(re.findall(r"^- .*?\([^()]*, ([A-Z]{2}(?:-[A-Z]{2})?), \d{4}", text, re.M))


class OnlyTheCountriesPicked(unittest.TestCase):
    def test_a_company_in_texas_gets_no_european_law(self):
        text = rules("SUBS-1", "--in", "us-tx")
        self.assertIn("a question about Europe", text)
        self.assertNotIn("eu-consumer", text)
        self.assertNotIn("europe/", text)

    def test_a_company_in_italy_gets_no_american_law(self):
        self.assertIn("a question about the United States", rules("US-5", "--in", "it"))

    def test_a_question_leaves_out_the_other_states(self):
        one, state = next((one["id"], name.split("/")[1]) for one in CHECKS if one["region"] == "us" for name in one["law"] if name.startswith("us/"))
        other = "wy" if state != "wy" else "id"
        text = rules(one, "--in", f"us-{other}")
        self.assertNotIn(f"`us/{state}/", text)
        self.assertIn("Left out, law of other states", text)
        self.assertIn(f"`us/{state}/", rules(one, "--in", f"us-{state}"))

    def test_cases_come_from_the_places_picked_and_the_level_above(self):
        self.assertEqual(case_places(rules("--cases", "cookies", "--in", "fr")), {"FR", "EU"})
        self.assertLessEqual(case_places(rules("--cases", "cancellation", "--in", "us-ca")), {"US-CA", "US"})
        self.assertGreater(len(case_places(rules("--cases", "cookies"))), 3)

    def test_europe_and_the_united_states_together(self):
        for one in ("SUBS-1", "US-5"):
            self.assertNotIn("does not concern", rules(one, "--in", "it,us-ca"))

    def test_a_company_in_norway_is_told_which_eu_law_does_not_bind_there(self):
        """The Digital Services Act, the AI Act and the withdrawal button are law in the EU, not yet in the EEA."""
        for place, country in (("no", "Norway"), ("is", "Iceland"), ("li", "Liechtenstein")):
            for rule in ("acts/eu-ai-act/AIAct/4", "acts/eu-consumer/CRD/11a(1)", "acts/eu-consumer/UCPD/Annex-I-point-4a"):
                self.assertIn(f"Not law in {country} yet", rules(rule, "--in", place), rule)
            for rule in ("acts/eu-privacy/GDPR/7(2)", "acts/eu-consumer/CRD/10(1)", "acts/eu-consumer/UCPD/Annex-I-point-4"):
                self.assertNotIn("Not law in", rules(rule, "--in", place), rule)
        self.assertNotIn("EEA Agreement", rules("acts/eu-ai-act/AIAct/4", "--in", "it"))

    def test_every_late_act_has_its_entry_in_the_three_countries(self):
        """An act listed in rules.py without an entry would lose its warning in silence."""
        source = RULES.read_text(encoding="utf-8")
        numbers = set(re.findall(r'"(3\d{4}[A-Z]\d{4})"', source))
        self.assertGreater(len(numbers), 10)
        for place in ("no", "is", "li"):
            page = (ROOT / f"skills/privacy-consumer-law/references/europe/{place}.md").read_text(encoding="utf-8")
            already = {"32022L2555"} if place == "li" else set()  # NIS2 is national law in Liechtenstein, ahead of the EEA
            self.assertEqual({one for one in numbers if f"eea-lex/{one}" not in page}, already, place)


class AWordThatIsNoSubject(unittest.TestCase):
    def test_it_is_refused_and_never_answered_with_nothing(self):
        text = rules("age", "--in", "us-ks,it")
        self.assertIn("Not a subject of our pages: age", text)
        self.assertIn("consent-age", text)
        self.assertIn('--find "age"', text)
        self.assertNotIn("Nothing on this", text)

    def test_the_states_and_the_countries_understand_each_other(self):
        self.assertRegex(rules("renewal", "--in", "us-ca"), r"renewal \(here: auto-renewal\)\n\n- ")
        self.assertRegex(rules("auto-renewal", "--in", "de"), r"auto-renewal \(here: renewal,cancellation,price-change\)\n\n- ")

    def test_a_subject_missing_on_one_side_is_said(self):
        self.assertIn("These pages have no subject called gift-cards", rules("gift-cards", "--in", "it"))

    def test_both_names_of_a_subject_exist(self):
        source = RULES.read_text(encoding="utf-8")
        table = eval(source[source.index("IN_THE_STATES = ") + 16:source.index("IN_EUROPE = ")])
        subjects = json.loads((ROOT / "tools/topics.json").read_text(encoding="utf-8"))
        self.assertLessEqual(set(table), set(subjects["europe"]))
        self.assertLessEqual({one for found in table.values() for one in found}, set(subjects["us"]))

    def test_the_commands_we_print_find_something(self):
        for file in ("README.md", "skills/privacy-consumer-law/SKILL.md", "skills/privacy-consumer-law/references/documents.md", "skills/privacy-consumer-law/references/dpo.md"):
            for command in re.findall(r"rules\.py ([^`#\n|]+)", (ROOT / file).read_text(encoding="utf-8")):
                if re.search(r"[…<>]", command):
                    continue
                text = rules(*shlex.split(command))
                self.assertNotRegex(text, r"Not a subject|NO RULE|No page|No cases|usage:|\n0 rules", f"{file}: {command}")


if __name__ == "__main__":
    unittest.main()
