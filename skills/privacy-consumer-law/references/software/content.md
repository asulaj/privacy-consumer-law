# Content, ranking and marketplaces: what the software must do

Generated from tools/software.json: do not edit.

## What users publish

`moderation`

**Must**

- Anyone can report illegal content electronically, also without an account. [DSA 16(1)](../acts/eu-platforms-ai-health.md#dsa-16-1), [DSA 16(2)](../acts/eu-platforms-ai-health.md#dsa-16-2)
- Confirm the report, decide with care, say the outcome. [DSA 16(4)-(5)](../acts/eu-platforms-ai-health.md#dsa-16-4-5), [DSA 16(6)](../acts/eu-platforms-ai-health.md#dsa-16-6)
- Whoever is blocked, hidden or closed is told what, why, for how long, under which rule and how to object. [DSA 17(1)](../acts/eu-platforms-ai-health.md#dsa-17-1), [DSA 17(3)](../acts/eu-platforms-ai-health.md#dsa-17-3)
- Rules on moderation in the terms, in words a minor understands if the service is made mainly for minors or used mostly by them. [DSA 14(1)](../acts/eu-platforms-ai-health.md#dsa-14-1), [DSA 14(3)](../acts/eu-platforms-ai-health.md#dsa-14-3)
- A contact point for authorities and one for users. [DSA 11(1)-(3)](../acts/eu-platforms-ai-health.md#dsa-11-1-3), [DSA 12(1)](../acts/eu-platforms-ai-health.md#dsa-12-1)
- If you learn of a possible crime against somebody's life or safety, tell the police or a judge at once. [DSA 18(1)](../acts/eu-platforms-ai-health.md#dsa-18-1)
- Micro and small platforms stop here. The others also take complaints for six months, free and with a person who decides, name the outside bodies that can settle a dispute, suspend after a warning who often posts plainly illegal content, and publish their monthly users. [DSA 19(1)](../acts/eu-platforms-ai-health.md#dsa-19-1), [DSA 20(1)-(2)](../acts/eu-platforms-ai-health.md#dsa-20-1-2), [DSA 20(6)](../acts/eu-platforms-ai-health.md#dsa-20-6), [DSA 21(1)](../acts/eu-platforms-ai-health.md#dsa-21-1), [DSA 23(1)-(2)](../acts/eu-platforms-ai-health.md#dsa-23-1-2), [DSA 24(2)](../acts/eu-platforms-ai-health.md#dsa-24-2)

**How we would build it**

- A report is a row: content, reason, who, when, decision, who decided, message sent. A queue with a clock.
- The reasons of a decision come from a list tied to the terms, plus the facts of the case.
- What was removed is kept apart for the objection, then deleted.

**Done when**

- Report something from a private window: the receipt arrives.
- Hide a post: the author receives the reason and can object.

**Seen too often**

- The account just stops working.

The DPO asks: HOST-1, HOST-2, HOST-3, HOST-5. National law: sector-duties.

## Feeds, rankings and adverts

`ranking`

**Must**

- Platforms that are not micro or small explain in the terms the main reasons why something comes first, and how to change them. [DSA 27(1)-(2)](../acts/eu-platforms-ai-health.md#dsa-27-1-2), [DSA 27(3)](../acts/eu-platforms-ai-health.md#dsa-27-3), [DSA 19(1)](../acts/eu-platforms-ai-health.md#dsa-19-1)
- On those same platforms each advert says that it is one, for whom, who paid, and why the person sees it. Special data never decides who sees it. [DSA 26(1)](../acts/eu-platforms-ai-health.md#dsa-26-1), [DSA 26(3)](../acts/eu-platforms-ai-health.md#dsa-26-3)
- And the interface does not trick people or push them. [DSA 25(1)](../acts/eu-platforms-ai-health.md#dsa-25-1)
- Every company, also a small one: an advert can be recognised as an advert, and a paid place as paid. [ECD 6(a)-(b)](../acts/eu-consumer.md#ecd-6-a-b), [UCPD Annex I point 11a](../acts/eu-consumer.md#ucpd-annex-i-point-11a)
- Every company that lets people search offers of different sellers: say near the results what decides the order. Tell the sellers too, in their terms. [UCPD 7(4a)](../acts/eu-consumer.md#ucpd-7-4a), [CRD 6a(1)(a)](../acts/eu-consumer.md#crd-6a-1-a), [P2B 5(1)-(3)](../acts/eu-platforms-ai-health.md#p2b-5-1-3)

**How we would build it**

- Write the ranking down as a list of signals with their weight, and generate the public text from it.
- Payment is a visible field of the result, not a hidden point.

**Done when**

- Ask support why this one is first. The answer matches the code.

**Seen too often**

- «Recommended for you», when it means «pays more».

The DPO asks: MARK-2, KIDS-1.

## Other people sell through you

`sellers`

**Must**

- Before the purchase: who sells, whether it is a business, and what changes if it is not. [CRD 6a(1)(b),(d)](../acts/eu-consumer.md#crd-6a-1-b-d), [CRD 6a(1)(c)](../acts/eu-consumer.md#crd-6a-1-c)
- A marketplace that is not micro or small collects and checks the seller's identity before they sell to consumers in the EU. [DSA 29(1)](../acts/eu-platforms-ai-health.md#dsa-29-1), [DSA 30(1)](../acts/eu-platforms-ai-health.md#dsa-30-1), [DSA 30(2)](../acts/eu-platforms-ai-health.md#dsa-30-2), [DSA 30(7)](../acts/eu-platforms-ai-health.md#dsa-30-7)
- Businesses on the platform have clear terms, at least 15 days' notice of changes, reasons for a suspension, and reasons 30 days before the account is closed for good. [P2B 3(1)](../acts/eu-platforms-ai-health.md#p2b-3-1), [P2B 3(2)](../acts/eu-platforms-ai-health.md#p2b-3-2), [P2B 4(1)](../acts/eu-platforms-ai-health.md#p2b-4-1), [P2B 4(2)](../acts/eu-platforms-ai-health.md#p2b-4-2)

**How we would build it**

- A seller has a state: collected, checked, expired. Sales open only on «checked».
- The name of the seller is on the product, the order, the receipt and the refund.

**Done when**

- Buy from a private person: the page says that consumer rights do not apply.

**Seen too often**

- The platform's logo everywhere, the seller's only on the invoice.

The DPO asks: MARK-1, MARK-3. National law: sector-duties.
