# Working on this repository

For people and agents who change the skill. To **use** the skill, read [README.md](README.md).

| Path | What it is |
|---|---|
| `data/` | **the source**: one JSON file per act, country and state, with quotes and official links |
| `tools/*.json`, `tools/guides/` | the source of the software duties, documents, DPO questions and guides |
| `tools/check.py` | opens every official page and checks that the quote is there (needs `pip install pypdf cryptography` for PDF laws) |
| `tools/build.py` | writes the pages; stops when a citation points to a rule that does not exist |
| `tools/links.py` | checks the links between our own pages |
| `tools/official.py` | takes the official forms and button words from the directive, in 24 languages |
| `skills/privacy-consumer-law/` | what people install: `SKILL.md`, pages, scripts, DPO, documents |
| `agents/` | the DPO as an agent for Claude Code |
| `tests/` | tests of the DPO, of the document checker and of the rules a company sees for its countries |
| `examples/` | what the skill wrote for an invented shop |

1. Never edit a generated page: change the JSON, then run `tools/build.py`. Written by hand in `references/`: `documents.md` and `dpo.md`.
2. A rule enters only after somebody read it at the official source. It carries a word-for-word quote, the link and the date.
3. Something you could not read or find goes in `not_read` or `none_found`. Never fill a hole from memory.
4. A proposal, or a law blocked by a court, is marked as such. It is never written as a duty.
5. The reading of a lawyer goes in `opinions`, in your own words, with name, link and date.
6. Keep it general: no private company, product or person in the examples.
7. The scripts use only the Python standard library, and fail with `NOT READ` or `NOT FOUND`, never with a guess.
8. Raise `version` in `.claude-plugin/plugin.json` at each release.

Before a pull request:

```bash
python3 tools/check.py data/europe/it.json
python3 tools/build.py
python3 tools/links.py
python3 tests/test_dpo.py
python3 tests/test_documents.py
python3 tests/test_rules.py
claude plugin validate .
```
