"""What scripts/rules.py prints for the countries a company picks. Run: python3 -m unittest tests.test_rules"""
import json
import pathlib
import re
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


if __name__ == "__main__":
    unittest.main()
