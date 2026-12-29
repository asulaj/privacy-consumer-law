# Content, ranking and marketplaces: what the software must do

Generated from tools/software.json: do not edit.

## What users publish

`moderation`

**Must**

- Anyone can report illegal content electronically, also without an account. [DSA 16(1)](../acts/eu-platforms-ai-health.md#dsa-16-1), [DSA 16(2)](../acts/eu-platforms-ai-health.md#dsa-16-2)
- Confirm the report, decide with care, say the outcome. [DSA 16(4)-(5)](../acts/eu-platforms-ai-health.md#dsa-16-4-5), [DSA 16(6)](../acts/eu-platforms-ai-health.md#dsa-16-6)
- Whoever is blocked, hidden or closed is told what, why, for how long, under which rule and how to object. [DSA 17(1)](../acts/eu-platforms-ai-health.md#dsa-17-1), [DSA 17(3)](../acts/eu-platforms-ai-health.md#dsa-17-3)
- Rules on moderation in the terms, in words a minor understands if minors use it. [DSA 14(1)](../acts/eu-platforms-ai-health.md#dsa-14-1), [DSA 14(3)](../acts/eu-platforms-ai-health.md#dsa-14-3)
- A contact point for authorities and one for users. [DSA 11(1)-(3)](../acts/eu-platforms-ai-health.md#dsa-11-1-3), [DSA 12(1)](../acts/eu-platforms-ai-health.md#dsa-12-1)
- Small platforms are exempt from the chapter on platforms, not from these duties. [DSA 19(1)](../acts/eu-platforms-ai-health.md#dsa-19-1)

**How we would build it**

- A report is a row: content, reason, who, when, decision, who decided, message sent. A queue with a clock.
- The reasons of a decision come from a list tied to the terms, plus the facts of the case.
- What was removed is kept apart for the objection, then deleted.

**Done when**

- Report something from a private window: the receipt arrives.
- Hide a post: the author receives the reason and can object.

**Seen too often**

- The account just stops working.

The DPO asks: HOST-1, HOST-2, HOST-3. National law: sector-duties.

## Feeds, rankings and adverts

`ranking`

**Must**

- Platforms that are not micro or small explain in the terms the main reasons why something comes first, and how to change them. [DSA 27(1)-(2)](../acts/eu-platforms-ai-health.md#dsa-27-1-2), [DSA 27(3)](../acts/eu-platforms-ai-health.md#dsa-27-3), [DSA 19(1)](../acts/eu-platforms-ai-health.md#dsa-19-1)
- Show paid places as paid. [UCPD Annex I point 11a](../acts/eu-consumer.md#ucpd-annex-i-point-11a), [UCPD 7(4a)](../acts/eu-consumer.md#ucpd-7-4a)
- On those same platforms each advert says that it is one, for whom, and why the person sees it. [DSA 26(1)](../acts/eu-platforms-ai-health.md#dsa-26-1)
- And adverts are never targeted with special data. [DSA 26(3)](../acts/eu-platforms-ai-health.md#dsa-26-3)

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
- Businesses on the platform have clear terms, notice of changes and reasons for a suspension. [P2B 3(1)](../acts/eu-platforms-ai-health.md#p2b-3-1), [P2B 3(2)](../acts/eu-platforms-ai-health.md#p2b-3-2), [P2B 4(1)](../acts/eu-platforms-ai-health.md#p2b-4-1)

**How we would build it**

- A seller has a state: collected, checked, expired. Sales open only on «checked».
- The name of the seller is on the product, the order, the receipt and the refund.

**Done when**

- Buy from a private person: the page says that consumer rights do not apply.

**Seen too often**

- The platform's logo everywhere, the seller's only on the invoice.

The DPO asks: MARK-1, MARK-3. National law: sector-duties.
