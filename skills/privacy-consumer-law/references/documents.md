# How to write a legal document with this skill

You write the draft, a lawyer decides. Your draft saves the lawyer hours: the facts are collected, the law is cited, the doubts are on the table. It never replaces the lawyer, and you say so every time you hand a document over.

Two mistakes ruin these documents. The first is copying a text from the internet: it describes somebody else's product. The second is writing what sounds right instead of what is true: the document then becomes the proof against the company that signed it.

`SKILL` below is the folder of this skill.

## 1. Decide which documents

Open [the list](documents-list.md). Every document says when it is needed. A company that sells online in the EU and has accounts needs at least: privacy notice, terms, withdrawal pack, cookie notice if there is anything not strictly necessary on the device, record of processing, retention schedule, a contract
with each processor, breach plan, replies to people's requests, the written decision on the data protection officer. Tell the person which ones you will write and which ones you will not, and why.

Not here: contracts of employment, company agreements, tax papers, loan and insurance contracts, medical consent to treatment, and anything for a court. Say it and stop.

## 2. Collect the facts

```bash
python3 SKILL/documents/check.py --blank IT,DE > facts.json
python3 SKILL/dpo/scan.py <repository> --json scan.json
```

Fill `facts.json`. Look for each fact first in the project: schema, code, configuration, store pages, old documents, prices. Then ask the person for the rest, once, in one list. Every fact has `from`: a file and a line, a document, or who said it.

- **Never invent.** No company number, address, price, period, vendor or officer from your head. What nobody knows goes in `unknown`, and becomes a question for the lawyer or a hole `[[…]]` in the text. Never write «unknown» as if it were a value.
- **The code wins over the story.** «We delete after a year» and no job that deletes: the fact is that nothing is deleted. Tell the person before you write.
- **Purposes** are the heart. One row for each reason why data is used, with its own basis and its own period. If the basis is a legitimate interest, name the interest.
- **Vendors.** The checker compares your list with what the scanner saw in the code.

## 3. Read the law of these countries

The page of each document lists the EU or federal rules for every section, and the national topics to read.

```bash
python3 SKILL/scripts/rules.py cancellation renewal guarantee --in it,de --short     # one line each, to choose
python3 SKILL/scripts/rules.py cancellation --in it                                   # with quote and link
python3 SKILL/scripts/rules.py "acts/eu-consumer/CRD/8(2)"
```

Read the quote, not only our sentence. National law changes the age of consent, the words on the button, how one leaves a contract, the guarantee, the language, the dispute body. When a topic says «nothing found» or «not read», it is a question for the lawyer, not a green light. When lawyers disagree, the
page says so: write the careful version and put the doubt in the part for the lawyer.

## 4. Write

```bash
python3 SKILL/documents/check.py --skeleton privacy-notice --facts facts.json --scan scan.json > privacy-notice.md
```

The skeleton has every section that this product needs, in order. Keep the comments `<!-- … -->`: the checker reads them, and the clean copy takes them out.

- **In the language of the reader**, and of the country where the law asks for it. Set `language` in the head.
- **Like a person talking to a person.** «We», «you», short sentences, one idea each. «We keep your invoices for ten years, because the tax law says so.» No «hereinafter», no «including but not limited to», no capitals.
- **Concrete.** Which data, why, who receives it, until when, where the button is. If a sentence would be true for any company, take it out.
- **Tables** for purposes, vendors and periods. End each row about a purpose with `<!-- p:its-id -->`: this is how the checker knows that nothing was forgotten.
- **The first screen says what matters most**, the rest comes below. In a product, say the thing at the moment it happens too.
- **A document is not a consent.** Nobody «accepts» a privacy notice. A consent is asked apart, where it is needed: see [consent texts](documents/consent-texts.md).
- **The models** in the pages are a start, written by us. They are not official texts. Where an official one exists use it, whole and unchanged: the withdrawal form and the words of the buttons are in
  [official](../documents/official/buttons.md) in 24 languages, the standard clauses for processors and for transfers are on the site of the Commission.
- **Leave a section out** only with a reason: `<!-- children: not needed because … -->`. If the scanner saw something that is not there, write why in `not_tags`. A document you decide not to write goes in `documents_not_written`.
- **National rules**: one line for each country and topic in `<!-- national rules read … -->`, with where you used it or why it does not apply.
- Minors read it? Write a version for them too: twenty words a sentence at most, real examples, no fear.

## 5. Make it true in the software

Each document page links the parts of [what the software must do](software.md). Go through them with the code open, and give the person a list in this form:

| The document says | The software today | What to do |
|---|---|---|
| You can delete your account in the profile | The button only hides it (`erase.ts:40`) | Delete the rows and tell the vendors, before publishing |

A sentence that the software does not keep is not published. Either the software changes, or the sentence does.

## 6. Check

```bash
python3 SKILL/documents/check.py legal/ --facts facts.json --scan scan.json --out check.md
```

- **Wrong or missing**: fix it. Never fill a hole with a guess to make the message go away, never write «not needed» to silence it.
- **Still to fill**: ask the person.
- **Read again**: a word that is often a problem. Keep it if it is right, and say why.
- **For the lawyer**: carry it over.

Then read the document once as three people: a customer in a hurry, a customer who is angry, an officer of the authority. For the last one use [the DPO](dpo.md), in a fresh session or agent: you do not judge your own text. If you cannot start one, say plainly that nobody else has read it.

## 7. Hand it to a lawyer

Always. Also when the check is clean, when the company is small, when the person says that there is no need. Say it in these words or simpler: **«This is a draft. Have a lawyer of [country] read it before you publish it: I can be wrong, and the law is applied to your case by a person who answers for it.»**

Give the lawyer a parcel that makes the work short:

1. the documents, with the part `<!-- lawyer -->` filled: at least three real questions, the ones that worry you most first;
2. `facts.json`, so that they see where each fact comes from;
3. `check.md`;
4. the table of section 5.

Good questions name the section, the rule and the two answers. «Is the renewal clause fine?» is not one. «Section *Length and renewal*: the contract renews for a year with notice of 30 days. Article 1341 of the Italian civil code asks for a second signature on tacit renewal: is a separate tick with a code by SMS enough here?» is one.

How to find one: the bar of the country has a public list, and many have a section for data protection. The company's own lawyer is fine if they do this work: ask. Several countries offer free help to small companies, through chambers of commerce or the authority itself.

## 8. Publish

When the lawyer has read it and the corrections are in, write who and when: `<!-- reviewed by: name, firm or bar, 2026-12-31 -->`. Only if it is true.

```bash
python3 SKILL/documents/check.py privacy-notice.md --facts facts.json --publish privacy-notice.public.md
```

Keep every version with its dates: you will have to show which text a person saw on a given day. Changing the document after the review means a new review. Look at it again when a purpose, a vendor, a price or a country changes, and once a year.
