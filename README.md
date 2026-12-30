# privacy-consumer-law

> **Work in progress, 30 December 2026.** Do not rely on it yet. What is done and what is missing is in [Where we are](#where-we-are).

An agent skill about privacy, consumer and AI law in the **27 EU countries, Iceland, Liechtenstein, Norway** and the **United States** (federal law, 50 states, DC).
It finds the rules that apply, says what the software must do, writes the documents and checks the result strictly. It works with
Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and any agent that reads [`SKILL.md`](https://agentskills.io) folders.

**You pick the countries you operate in.** The agent asks for them first and reads only those, with the EU acts for Europe and the federal law for the United States. A gym with members in Italy and Spain never opens the other 79 pages.

**This is not legal advice.** No lawyer wrote it or reviewed it. It prepares the work of a lawyer, and always tells you to ask one.

## What to look at

| Page | What it is |
|---|---|
| [SKILL.md](skills/privacy-consumer-law/SKILL.md) | what the agent reads first |
| [Index](skills/privacy-consumer-law/references/index.md) | every act, country and state |
| [Germany](skills/privacy-consumer-law/references/europe/de.md), [Italy](skills/privacy-consumer-law/references/europe/it.md), [California](skills/privacy-consumer-law/references/us/ca.md) | three examples of a country or state page |
| [What do I need?](skills/privacy-consumer-law/references/guides/what-do-i-need.md) | does the law apply, do you need a DPO, by type of business |
| [One box or many?](skills/privacy-consumer-law/references/guides/consents.md) | what can share a checkbox, what cannot, when a code or a signature is needed |
| [Each thing, one by one](skills/privacy-consumer-law/references/guides/each-thing.md) | 47 things an app collects: box, button, code or signature, what to keep as proof |
| [Young people](skills/privacy-consumer-law/references/guides/ages.md) | which age counts for what |
| [Artificial intelligence](skills/privacy-consumer-law/references/guides/ai.md) | what the AI Act asks of an ordinary company, today and later |
| [Software](skills/privacy-consumer-law/references/software.md) | what the software must do, how to build it, when it is done |
| [Documents](skills/privacy-consumer-law/references/documents.md) | how it writes a notice, terms or an AI policy, and the checker that reads them |
| [An example](examples/bad-shop/README.md) | the papers it wrote for an invented shop, with the holes nobody could fill and the questions for the lawyer |
| [The DPO](skills/privacy-consumer-law/references/dpo.md) | a strict auditor: scans the code and the site, asks up to 100 questions, blocks what is wrong |
| [Real cases](skills/privacy-consumer-law/references/cases.md) | who asked the authority first, who was fined and why, who did it right |
| [What is coming](skills/privacy-consumer-law/references/coming.md) | what changes, by date |

## Where we are

Every rule carries its article, a word-for-word quote, the official link and the day it was read. A script opens the link and checks that the words are there. Some official sites refuse scripts: there the rule says so, and you should open the link and compare the words. For about 570 rules, in Alabama, Illinois, Indiana, Kentucky, Massachusetts, Michigan, Nebraska, Nevada, New Jersey, North Carolina, Ohio, Oregon and Wisconsin, the official site did not answer us or refused: the link goes to the Internet Archive's copy of the official page, and the rule says so.
A second reader then plays the opposing lawyer and tries to prove the rule wrong. Both readers are AI agents, not lawyers.

| Part | Written | Second reading |
|---|---|---|
| EU privacy acts | yes | done |
| AI Act | yes | done; the start date of a few articles is unclear, and the page says so |
| EU consumer acts | yes | done |
| Platforms, health, other EU acts | yes | done |
| US federal law | yes | done |
| Consent forms, codes and signatures | yes | done |
| 30 European countries | yes | done |
| 50 US states and DC | yes | 48 done: Alabama, Alaska, Arizona, Arkansas, California, Colorado, Connecticut, Delaware, District of Columbia, Florida, Georgia, Hawaii, Idaho, Illinois, Indiana, Iowa, Kentucky, Louisiana, Maine, Maryland, Massachusetts, Michigan, Minnesota, Mississippi, Montana, Nevada, New Hampshire, New Jersey, New Mexico, New York, North Carolina, North Dakota, Ohio, Oklahoma, Oregon, Pennsylvania, Rhode Island, South Carolina, South Dakota, Tennessee, Texas, Utah, Vermont, Virginia, Washington, West Virginia, Wisconsin, Wyoming; Kansas, Missouri, Nebraska in progress |
| Software duties, documents, guides | yes | done |
| DPO, document checker | yes, with tests | |
| Real cases: answers of authorities, fines, good examples | 479 cases | done |

Not covered: the United Kingdom, Switzerland, the rest of the world, tax, employment and company law.

## Install

Needs Python 3.8 or newer. No packages. Reading the law live needs internet; checking a live site needs Node 22 and Chrome.

### Any agent, one command

The [`skills`](https://github.com/vercel-labs/skills) installer finds your agents and asks where to install:

```bash
npx skills add asulaj/privacy-consumer-law
```

For every project, for one agent:

```bash
npx skills add asulaj/privacy-consumer-law -g -a claude-code
```

Other names: `codex`, `cursor`, `gemini-cli`, `github-copilot`, `opencode`. Update with `npx skills update`.

### Claude Code, as a plugin

It brings the DPO too.

```bash
claude plugin marketplace add asulaj/privacy-consumer-law
```

```bash
claude plugin install privacy-consumer-law@asulaj-privacy-consumer-law
```

Use this **or** the installer above, not both, or the skill loads twice.

### Gemini CLI

```bash
gemini skills install https://github.com/asulaj/privacy-consumer-law.git --path skills/privacy-consumer-law
```

### By hand

```bash
git clone https://github.com/asulaj/privacy-consumer-law.git
```

Copy `skills/privacy-consumer-law` to where your agent looks, then start a new session:

| Agent | For one project | For every project |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Gemini CLI | `.agents/skills/` or `.gemini/skills/` | `~/.agents/skills/` or `~/.gemini/skills/` |
| Cursor, GitHub Copilot, OpenCode, Windsurf, Cline, Zed and [others](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | `.agents/skills/` | `~/.agents/skills/` |

### The DPO as a separate agent

The DPO works best in its own agent: whoever wrote the code does not judge it. The Claude Code plugin has it already. Elsewhere copy one file from
[`skills/privacy-consumer-law/dpo/agents`](skills/privacy-consumer-law/dpo/agents) (the skill must be installed too):

| Agent | File | Copy to (project, or everywhere) | Call it |
|---|---|---|---|
| Claude Code, without the plugin | `claude.md` | `.claude/agents/dpo.md`, `~/.claude/agents/dpo.md` | `@agent-dpo check this repository` |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents.md) | `codex.toml` | `.codex/agents/dpo.toml`, `~/.codex/agents/dpo.toml` | «Have dpo check this repository» |
| [Gemini CLI](https://geminicli.com/docs/core/subagents/) | `gemini.md` | `.gemini/agents/dpo.md`, `~/.gemini/agents/dpo.md` | `@dpo check this repository` |
| [Cursor](https://cursor.com/docs/subagents) | `cursor.md` | `.cursor/agents/dpo.md`, `~/.cursor/agents/dpo.md` | `/dpo check this repository` |
| [OpenCode](https://opencode.ai/docs/agents/) | `opencode.md` | `.opencode/agents/dpo.md`, `~/.config/opencode/agents/dpo.md` | «Use the dpo subagent to check this repository» |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents) | `copilot.agent.md` | `.github/agents/dpo.agent.md` | choose `dpo` in the list of agents, or `/agent` in the CLI |

The formats come from the documentation of each agent, read on 29 December 2026. Only the Claude Code one was run. Tell us if another does not load.

### An agent without skills

Keep the folder in your project and add this to the file the agent always reads (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or its rules file):

```markdown
Before changing anything about personal data, consent, minors, marketing, AI, checkout, prices, renewals, cancellation or refunds,
read `<path>/privacy-consumer-law/SKILL.md` and follow it.
```

For a chat with no access to files, paste `SKILL.md` and the page of your country or state. It cannot open the law there, so check the articles yourself.

## Use

The skill loads by itself when a task touches these subjects. To call it by name:

| Agent | How |
|---|---|
| Claude Code, installed as a skill | `/privacy-consumer-law` |
| Claude Code, installed as a plugin | `/privacy-consumer-law:privacy-consumer-law` |
| Codex | `$privacy-consumer-law` |
| Gemini CLI and others | «Use the privacy-consumer-law skill to …» |

Things to ask:

- «We are a gym in Austria with an app. What do we need? A DPO?»
- «Can the terms, the newsletter and the health questionnaire share one checkbox?»
- «We want a free trial that becomes a yearly plan, in Italy and California. What must the screens do?»
- «Write our privacy notice from this repository.»
- «Which companies were fined for their cookie banner, and why?»
- «DPO: check everything before the launch.»

It answers with a verdict, then each finding with the rule, a short quote, the official link, where the problem is, and what it did not check.

## The scripts, without an agent

```bash
cd skills/privacy-consumer-law
```

| To | Command |
|---|---|
| read the rules on a subject | `python3 scripts/rules.py cancellation renewal --in it,de,us-ca` |
| read one rule | `python3 scripts/rules.py "GDPR 7(2)"` |
| find words | `python3 scripts/rules.py --find "pre-ticked" --in acts,it` |
| see real cases | `python3 scripts/rules.py --cases cookies --in fr` |
| look for problems in a repository | `python3 dpo/scan.py /path/to/project` |
| look for problems in a live site | `node dpo/site.mjs https://example.com` |
| check documents before a lawyer reads them | `python3 documents/check.py privacy-notice.md --facts facts.json` |

They run on your computer and send your code and documents nowhere. `site.mjs` opens the site you name. A clean result is not a certificate: it means that these checks found nothing.

## Read the law yourself

The script also works alone:

```bash
python3 skills/privacy-consumer-law/scripts/law.py eu 02016R0679-20160504 33
```

```bash
python3 skills/privacy-consumer-law/scripts/law.py cfr 16 318.2
```

| Command | Source |
|---|---|
| `eu <CELEX> <article>` (`--lang de`, in any of the 24 official languages) | Publications Office of the EU |
| `versions <CELEX>` | consolidated versions, newest first |
| `it "<act>" <article>` | Normattiva |
| `usc <title> <section>` | govinfo.gov |
| `cfr <title> <section>` | eCFR |

It sends only the law you ask for, to those sites. It reads and writes no files.

## How far to trust it

- Each quote was found, word for word, on the page it links to. The sentence above the quote is our summary: it can be wrong. Open the link.
- Laws change. Every page has the day it was checked; [What is coming](skills/privacy-consumer-law/references/coming.md) has the dates we know of.
- `Not read` and `none found` mean that we do not know.
- Some texts come from private copies, because the official site refused or has no consolidated version. The rule says so.
- Opinions of lawyers are summaries of what they published. They did not take part in this project and do not endorse it.
- Cases name companies as the authority published them. The state of the appeal is written when we found it.

## Contribute

Corrections are welcome, most of all from lawyers: [open an issue](https://github.com/asulaj/privacy-consumer-law/issues/new/choose) with the rule, the article and the link. How to change files: [CONTRIBUTING.md](CONTRIBUTING.md). Only the owner merges into `main`.

## Sponsors

- [Yeki](https://getyeki.com)

Want to sponsor this work too? [Write in Discussions](https://github.com/asulaj/privacy-consumer-law/discussions).

## License

[MIT](LICENSE). The laws belong to their official sources.
