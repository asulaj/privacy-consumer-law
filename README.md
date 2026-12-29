# privacy-consumer-law

An agent skill that checks privacy and consumer law of the **EU (with Italy)** and the **United States** while you design or build software. It works with
Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and any agent that reads [`SKILL.md`](https://agentskills.io) folders.

**This is not legal advice.** It was not written or reviewed by a lawyer. It helps you find the rule, read the official text and ask better questions.
Have a licensed professional review what you sign, publish or launch.

## What it does

- Asks where the person is, who sells, who controls the data, and which size thresholds apply.
- Turns the law into checks for a screen or a piece of code: consent, minors, health data, checkout, withdrawal, renewals, discounts, marketing, deletion.
- **Reads the article at the official source before citing it**, with a small script. If it cannot open the text, it says so.
- Separates what is in force from what is only proposed.

| Covered | Not covered |
|---|---|
| GDPR, ePrivacy, consumer rights and withdrawal, digital content, unfair practices and clauses, price reductions, parts of the DSA and the AI Act | National law of member states other than Italy |
| FTC Act, ROSCA, COPPA, Health Breach Notification Rule, CAN-SPAM, TCPA, Washington health data, CCPA thresholds, California and New York renewal rules | Most US state laws in detail, UK, Switzerland, tax, employment and company law |

The maps were checked on **29 December 2026**. Entries that could not be read at the source are marked «not opened».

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

For a chat with no access to files, paste `SKILL.md` and the reference for your region. It cannot open the law there, so treat every article as unread.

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
| `eu <CELEX> <article>` (`--lang it` for Italian) | Publications Office of the EU |
| `versions <CELEX>` | consolidated versions, newest first |
| `it "<act>" <article>` | Normattiva |
| `usc <title> <section>` | govinfo.gov |
| `cfr <title> <section>` | eCFR |

It sends only the law you ask for, to those sites. It reads and writes no files.

## Contribute

Corrections are welcome, most of all from lawyers. Rules in [AGENTS.md](AGENTS.md): every change cites the official text and the date it was read.

## License

[MIT](LICENSE). The laws belong to their official sources.
