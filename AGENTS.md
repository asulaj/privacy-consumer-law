# Working on this repository

For people and agents who change the skill. To **use** the skill, read [README.md](README.md).

| Path | What it is |
|---|---|
| `skills/privacy-consumer-law/SKILL.md` | the method: questions, checks, form of the answer |
| `skills/privacy-consumer-law/references/` | the maps: `eu.md`, `us.md` |
| `skills/privacy-consumer-law/scripts/law.py` | reads one article from the official source |
| `.claude-plugin/` | lets Claude Code install the repository as a plugin |

1. Add or change a law only after reading it at the official source. Write «opened»; otherwise write «not opened» or name the secondary source.
2. Change the date at the top of a map only after rechecking the whole map.
3. A proposal goes in «Moving», never among the duties.
4. Keep it general: no company, product or personal data in the examples.
5. `law.py` uses only the Python standard library and must fail with `NOT READ` or `NOT FOUND`, never with a guess.
6. Keep `SKILL.md` short. Details go in the maps.
7. Raise `version` in `.claude-plugin/plugin.json` at each release.

Before a pull request, run one article for each source you touched, and one that does not exist:

```bash
python3 skills/privacy-consumer-law/scripts/law.py eu 02016R0679-20160504 33
python3 skills/privacy-consumer-law/scripts/law.py eu 02016R0679-20160504 999
claude plugin validate .
```
