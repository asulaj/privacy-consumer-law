# privacy-consumer-law

> **Work in progress, 29 December 2026.** Do not rely on it yet. What is done and what is missing is in [Where we are](#where-we-are).

An agent skill about privacy, consumer and AI law in the **27 EU countries, Iceland, Liechtenstein, Norway** and the **United States** (federal law, 50 states, DC).
It finds the rules that apply, says what the software must do, writes the documents and checks the result strictly. It works with
Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and any agent that reads [`SKILL.md`](https://agentskills.io) folders.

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
| [The DPO](skills/privacy-consumer-law/references/dpo.md) | a strict auditor: scans the code and the site, asks 94 questions, blocks what is wrong |
| [Real cases](skills/privacy-consumer-law/references/cases.md) | who asked the authority first, who was fined and why, who did it right |
| [What is coming](skills/privacy-consumer-law/references/coming.md) | what changes, by date |

## Where we are

Every rule carries its article, a word-for-word quote, the official link and the day it was read. A script opens the link and checks that the words are there.
A second reader then plays the opposing lawyer and tries to prove the rule wrong. Both readers are AI agents, not lawyers.

| Part | Written | Second reading |
|---|---|---|
| EU privacy acts | yes | done |
| AI Act | yes | done; the start date of a few articles is unclear, and the page says so |
| EU consumer acts | yes | in progress |
| Platforms, health, other EU acts | yes | in progress |
| US federal law | yes | in progress |
| Consent forms, codes and signatures | yes | in progress |
| 30 European countries | yes | Austria, Ireland, Netherlands done; Italy, Germany, France, Belgium, Luxembourg, Spain, Portugal in progress; others not started |
| 50 US states and DC | 45 of 51; missing Arkansas, Hawaii, Massachusetts, Mississippi, Nebraska, Wisconsin | California, Washington, Colorado in progress; others not started |
| Software duties, documents, guides | yes | not started |
| DPO, document checker | yes, with tests | |
| Real cases: answers of authorities, fines, good examples | France, Belgium, Netherlands, Luxembourg done; others in progress | not started |

Not covered: the United Kingdom, Switzerland, the rest of the world, tax, employment and company law.

## Install

Needs Python 3.8+ to read the law (no packages) and internet access.

### Any agent, one command

The [`skills`](https://github.com/vercel-labs/skills) installer needs Node.js. It detects your agents and asks where to install:

```bash
npx skills add asulaj/privacy-consumer-law
```

Add `-g` to install for every project, and `-a` to choose the agent:

```bash
npx skills add asulaj/privacy-consumer-law -g -a claude-code
```

```bash
npx skills add asulaj/privacy-consumer-law -g -a codex
```

Other names: `cursor`, `gemini-cli`, `github-copilot`, `opencode`. Update with `npx skills update`.

### Claude Code, as a plugin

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

Clone the repository and copy the folder `skills/privacy-consumer-law` to where your agent looks:

```bash
git clone https://github.com/asulaj/privacy-consumer-law.git
```

| Agent | For one project | For every project |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Gemini CLI | `.agents/skills/` or `.gemini/skills/` | `~/.agents/skills/` or `~/.gemini/skills/` |
| Cursor, GitHub Copilot, OpenCode, Windsurf, Cline, Zed and [others](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | `.agents/skills/` | `~/.agents/skills/` |

For example, for every agent above except Claude Code, in every project:

```bash
mkdir -p ~/.agents/skills && cp -R privacy-consumer-law/skills/privacy-consumer-law ~/.agents/skills/
```

For Claude Code:

```bash
mkdir -p ~/.claude/skills && cp -R privacy-consumer-law/skills/privacy-consumer-law ~/.claude/skills/
```

Start a new session afterwards.

### An agent without skills

Keep the folder in your project and add this to the file the agent always reads (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or its rules file):

```markdown
Before changing anything about personal data, consent, minors, marketing, checkout, prices, renewals, cancellation or refunds,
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

- «Check our checkout for EU consumers.»
- «We want to add a free trial that becomes a yearly plan, in Italy and California. What must the screens do?»
- «Review this pull request: it stores sleep and heart rate.»
- «Can children use this feature in the US?»

It answers with a verdict, then each finding with the article, a short quote, the official link, where the problem is, and what it did not check.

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

## Contribute

Corrections are welcome, most of all from lawyers. Rules in [AGENTS.md](AGENTS.md): every change cites the official text and the date it was read.

## License

[MIT](LICENSE). The laws belong to their official sources.
