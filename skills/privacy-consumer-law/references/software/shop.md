# Selling and subscriptions: what the software must do

Generated from tools/software.json: do not edit.

## The screen before the payment

`order`

**Must**

- Right before the button: what it is, the total price, how long the contract lasts, how to end it. [CRD 8(2)](../acts/eu-consumer.md#crd-8-2), [CRD 6(1)(e)](../acts/eu-consumer.md#crd-6-1-e), [CRD 6(1)(o)](../acts/eu-consumer.md#crd-6-1-o)
- The button says that it costs money. Only its own words count. [CRD 8(2)](../acts/forms-signatures.md#crd-8-2), [C-249-21 Operative part](../acts/eu-consumer.md#c-249-21-operative-part)
- Every extra needs its own yes. Nothing is chosen for the buyer. [CRD 22](../acts/eu-consumer.md#crd-22)
- Say it when the price was adapted to the person by software. [CRD 6(1)(ea)](../acts/eu-consumer.md#crd-6-1-ea)
- Show the steps of the order and let people correct mistakes before sending. [ECD 10(1)](../acts/eu-consumer.md#ecd-10-1), [ECD 11(1)-(2)](../acts/eu-consumer.md#ecd-11-1-2)

**How we would build it**

- The server computes total, period and renewal, and the screen shows that answer. Never two calculations.
- «Buy now», «Pay now», «Order and pay». Store the wording used for each order.
- The same summary on every road: site, app, link in a chat, desk.

**Done when**

- Hide everything except the button: is it clear that it costs money?
- Compare the first price seen with the amount charged, for every plan and country.

**Seen too often**

- «Continue», «Confirm», «Sign up», «Start your journey». The buyer is not bound.

The DPO asks: SHOP-1, SHOP-2, SHOP-7, SHOP-14, SHOP-17. National law: precontract, language.

## Something the buyer can keep

`receipt`

**Must**

- Confirm the contract on something that lasts and cannot be changed by you, before the service starts: an email, a PDF. A link is not enough. [CRD 8(7)](../acts/eu-consumer.md#crd-8-7), [C-49-11 Operative part](../acts/eu-consumer.md#c-49-11-operative-part)
- Include what was accepted about starting at once and losing the withdrawal. [CRD 8(7)(b)](../acts/eu-consumer.md#crd-8-7-b)
- People can store and print the terms. [ECD 10(3)](../acts/eu-consumer.md#ecd-10-3)

**How we would build it**

- Freeze at the moment of the order: the terms with their version, the summary, the price, the language, the wording of the button. Send them and keep them.
- Terms in versions, never edited, each with the day it starts.

**Done when**

- Ask for the contract of an order of last year: the exact text comes out, not today's.

**Seen too often**

- «You can find the terms on our site».

The DPO asks: SHOP-6, SHOP-12. National law: unfair-terms.

## Change one's mind in 14 days

`withdrawal`

**Must**

- 14 days without giving a reason, for contracts made online, by phone or away from the shop. [CRD 9(1)](../acts/eu-consumer.md#crd-9-1)
- If you do not say so, the period grows by twelve months. [CRD 10(1)](../acts/eu-consumer.md#crd-10-1)
- Contracts made on a screen need a withdrawal function on the screen: visible for the whole period, a first step, a second step that only confirms, a receipt with date and time. [CRD 11a(1)](../acts/eu-consumer.md#crd-11a-1), [CRD 11a(2)](../acts/eu-consumer.md#crd-11a-2), [CRD 11a(3)](../acts/eu-consumer.md#crd-11a-3), [CRD 11a(4)](../acts/eu-consumer.md#crd-11a-4)
- To start a service inside the 14 days, the buyer asks for it expressly and acknowledges what is lost when it is completed. Without that they pay nothing for what they used. [CRD 8(8)](../acts/eu-consumer.md#crd-8-8), [CRD 14(4)(a)](../acts/eu-consumer.md#crd-14-4-a), [CRD 16(a)](../acts/eu-consumer.md#crd-16-a)
- An app or streaming subscription with content that changes or adapts is a service, not a download: «start now» does not take the right away, it only lets you charge the days used. [C-234-25 operative part](../acts/forms-signatures.md#c-234-25-operative-part)
- If they asked for it and withdraw halfway, they pay the part already used, by time. [CRD 14(3)](../acts/eu-consumer.md#crd-14-3), [C-641-19 Operative part 1](../acts/eu-consumer.md#c-641-19-operative-part-1)

**How we would build it**

- Order state «withdrawn», different from «cancelled»: it has its own refund, its own receipt and its own end date.
- Compute on the server for each order: whether the right exists, which exception applies, the last day. Show the button from that answer.
- One box, not ticked, with one sentence for «start now» and what it costs. Store text and time.
- Ask only name, order and where to send the receipt. The reason is optional, and after.

**Done when**

- Withdraw on day 14 at 23:59, in the buyer's time zone.
- Withdraw with a class already used, with an instalment paid, with a discount.
- The email arrives with date, time and what was withdrawn.

**Seen too often**

- «No refunds» in the terms.
- «I start now and lose my right to withdraw» in front of an app subscription.
- Calling a flexible monthly plan «leisure service on a specific date» to skip the right. Ask a lawyer first.

The DPO asks: SHOP-3, SHOP-4, SHOP-5. National law: withdrawal.

## Give the money back

`refund`

**Must**

- All payments, standard delivery included, without delay and at the latest 14 days after the withdrawal. [CRD 13(1)](../acts/eu-consumer.md#crd-13-1)
- The same means of payment, unless the buyer expressly agrees to another, and with no fee. [CRD 13(1)](../acts/eu-consumer.md#crd-13-1)

**How we would build it**

- The refund starts from the withdrawal, not from a ticket. An alarm rings on day 10.
- Partial refunds show the calculation: days, price, amount.
- Credit is an offer the person can refuse, never the default.

**Done when**

- A card that no longer exists: who notices, and what happens?

**Seen too often**

- Refunding less the «administration cost».

The DPO asks: SHOP-8. National law: withdrawal.

## Trials, renewals and new prices

`renewal`

**Must**

- Say before the order that it renews, for how long, and how to stop it. [CRD 6(1)(o)](../acts/eu-consumer.md#crd-6-1-o)
- A free trial that becomes paid says so clearly at the start, with the price. Otherwise there is a new right to withdraw when it converts. [C-565-22 Operative part](../acts/eu-consumer.md#c-565-22-operative-part)
- A deadline to cancel the renewal that is unreasonably early is unfair. [UTD Annex point 1(h)](../acts/eu-consumer.md#utd-annex-point-1-h)
- Change price or service only for a valid reason written in the contract, with notice and a free way out. [UTD Annex point 1(j)](../acts/eu-consumer.md#utd-annex-point-1-j), [UTD Annex point 1(l)](../acts/eu-consumer.md#utd-annex-point-1-l), [DCD 19(1)](../acts/eu-consumer.md#dcd-19-1), [DCD 19(2)](../acts/eu-consumer.md#dcd-19-2)
- The first of a series of card payments is authenticated by the bank. [PSD2 97(1)](../acts/eu-platforms-ai-health.md#psd2-97-1), [Commission-2018-389 14(2)](../acts/eu-platforms-ai-health.md#commission-2018-389-14-2)

**How we would build it**

- Rules by country as data: must a notice be sent, how many days before, what it says, what happens without it. One value for all countries is wrong somewhere.
- Tie each charge to the contract version, the consent and the notice that allow it. No tie, no charge.
- Price changes are a campaign with a date: who is told, when, what they can do, what happens to those who say nothing.

**Done when**

- Move the clock to the end of the trial, to the notice and to the renewal, for each country.
- Raise a price: whoever has not been told is charged the old one.

**Seen too often**

- One reminder for all countries, or none because «it is in the terms».

The DPO asks: SUBS-2, SUBS-3, SUBS-4, SUBS-5. National law: renewal, price-change.

## Leave

`cancel`

**Must**

- No obstacles out of proportion to leave or to change provider. [UCPD 9(d)](../acts/eu-consumer.md#ucpd-9-d)
- The Commission's reading: leaving is as easy as joining, with the same means. [Commission-2005-29 Section 4.2.7](../acts/eu-consumer.md#commission-2005-29-section-4-2-7)
- Several countries want a cancellation button, with their own words. Read the national page. [UCPD 9(d)](../acts/eu-consumer.md#ucpd-9-d)

**How we would build it**

- Cancel from the same place as the purchase, in two steps: what ends and when, then confirm. Offers to stay, if any, after, once, with a «no» as large as the «yes».
- A receipt with the date received and the last day. Access until that day.
- Cancelling works for people who cannot sign in any more.

**Done when**

- Count screens and taps to join and to leave.
- Leave from the phone, with a payment overdue, without the password.

**Seen too often**

- «Call us from Monday to Friday».
- «Are you sure? You will lose your progress», with the sad face.

The DPO asks: SUBS-1, HOST-4. National law: cancellation, memberships.

## Discounts, urgency and reviews

`discounts`

**Must**

- For goods, a reduction shows the lowest price of at least the last 30 days, and the percentage is computed on it. [PID 6a(1)](../acts/eu-consumer.md#pid-6a-1), [PID 6a(2)](../acts/eu-consumer.md#pid-6a-2), [C-330-23 Operative part](../acts/eu-consumer.md#c-330-23-operative-part)
- «Only today» and «last places» are true or they are forbidden. [UCPD Annex I point 7](../acts/eu-consumer.md#ucpd-annex-i-point-7)
- Say whether and how you check that reviews come from customers. Never invent, buy or bend them. [UCPD 7(6)](../acts/eu-consumer.md#ucpd-7-6), [UCPD Annex I point 23b](../acts/eu-consumer.md#ucpd-annex-i-point-23b), [UCPD Annex I point 23c](../acts/eu-consumer.md#ucpd-annex-i-point-23c)
- «Free» means free. [UCPD Annex I point 20](../acts/eu-consumer.md#ucpd-annex-i-point-20)

**How we would build it**

- A price history that is only added to. The crossed-out price is a query, never a field somebody types.
- Counters read the real stock, and disappear when the reading fails.
- A review is tied to an order. What is hidden has a reason and a name.

**Done when**

- Raise the price for a week and discount it: the old price shown is the lowest, not the raised one.

**Seen too often**

- A countdown that starts again at every visit.

The DPO asks: SHOP-9, SHOP-10, SHOP-11. National law: price-reduction, unfair-practices.

## Who you are, and everyone can use it

`who-we-are`

**Must**

- Name, address, email, register and VAT number always easy to find. [ECD 5(1)(a)-(c)](../acts/eu-consumer.md#ecd-5-1-a-c), [ECD 5(1)(d)-(g)](../acts/eu-consumer.md#ecd-5-1-d-g)
- Shops, banking, tickets, e-books and others are accessible since 28 June 2025. Very small service companies are exempt. [EAA 2(2)](../acts/eu-consumer.md#eaa-2-2), [EAA 4(5)](../acts/eu-consumer.md#eaa-4-5), [EAA Annex I section III(c)](../acts/eu-consumer.md#eaa-annex-i-section-iii-c)
- Publish how the service meets the accessibility rules. [EAA 13(2)](../acts/eu-consumer.md#eaa-13-2)
- The EU platform for online disputes is closed. Remove the link, and name the dispute body when one is due. [regulation-eu-2024-3228 1](../acts/eu-consumer.md#regulation-eu-2024-3228-1), [ADR 13(1)-(2)](../acts/eu-consumer.md#adr-13-1-2)

**How we would build it**

- Company data in one place, used by the site, the apps, emails and invoices.
- Accessibility tests in the pipeline, and one person who buys and leaves with a screen reader before each large release.

**Done when**

- Buy and cancel with the keyboard only, then with VoiceOver or TalkBack, with text at 200 %.

**Seen too often**

- An overlay widget instead of an accessible page.

The DPO asks: SHOP-13, SHOP-15, SHOP-16. National law: imprint, accessibility, complaints.
