# Example: the papers of Bad Shop

Bad Shop is **invented**, and bad on purpose: an online fitness membership with an AI coach, sold in Italy and Germany. Its code is in [tests/bad-shop](../../tests/bad-shop). An agent with this skill received the code and one page of [facts from the owner](company.txt), and wrote what you see here.

| File | What it is |
|---|---|
| [facts.json](facts.json) | what is known, where each fact comes from, and what nobody could say |
| [privacy-notice.md](privacy-notice.md) | privacy notice |
| [terms.md](terms.md) | terms and conditions, with the differences between Italy and Germany |
| [ai-notice.md](ai-notice.md) | how the shop uses artificial intelligence |
| [consent-texts.md](consent-texts.md) | the words of every yes, one by one |
| [software.md](software.md) | what the software must change before these papers become true |
| [check.md](check.md) | what the document checker says of them |

**Nobody can publish these papers, and that is the point.** Each `[[…]]` is something the owner never decided or did not know: the agent leaves a hole, it does not invent. The checker counts the holes and refuses to publish while one is open. At the end of each paper there are the questions for the lawyer.

**No lawyer has read them.** Do not copy them for your company: they answer the facts of a shop that does not exist.

The drafts are in English to be read here. A real shop needs them in Italian and in German.

To run the check again:

```bash
python3 skills/privacy-consumer-law/dpo/scan.py tests/bad-shop --json scan.json --all
python3 skills/privacy-consumer-law/documents/check.py examples/bad-shop/privacy-notice.md examples/bad-shop/terms.md examples/bad-shop/ai-notice.md examples/bad-shop/consent-texts.md --facts examples/bad-shop/facts.json --scan scan.json
```
