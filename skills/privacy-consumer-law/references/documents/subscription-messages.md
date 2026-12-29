# Messages of a subscription

**For:** Subscribers.

**When:** Payment renews, a trial becomes paid, or a price changes.

**Read the national rules on:** renewal, price-change, cancellation. `python3 SKILL/scripts/rules.py renewal price-change cancellation --in it,de`

**What the software must do so that this page is true:** [Trials, renewals and new prices](../software/shop.md), [Leave](../software/shop.md)

## Before the trial ends

`<!-- trial -->`

- Date, price, how to stop. Practice everywhere, law in some countries: read the page.

> Your trial ends on [[date]]. From then you pay [[price]] every [[period]]. To stop: [[place]], by [[date]].

Law: [C-565-22 Operative part](../acts/eu-consumer.md#c-565-22-operative-part)

## Before the renewal

`<!-- renewal -->`

- Date, new period, price, last day to stop, the button. In the days the country asks for.

Law: [CRD 6(1)(o)](../acts/eu-consumer.md#crd-6-1-o), [UTD Annex point 1(h)](../acts/eu-consumer.md#utd-annex-point-1-h)

## Price change

`<!-- price -->`

- Old price, new price, from when, why (a reason that is in the contract), how to leave for free, and by when.

Law: [UTD Annex point 1(l)](../acts/eu-consumer.md#utd-annex-point-1-l), [DCD 19(2)](../acts/eu-consumer.md#dcd-19-2)

## Receipt of the cancellation

`<!-- cancelled -->`

- Received on, ends on, last payment, what happens to the data. Practice everywhere, law in some countries: Germany wants it at once and in text.

Law: [UCPD 9(d)](../acts/eu-consumer.md#ucpd-9-d), [BGB 312k(3)-(5)](../europe/de.md#bgb-312k-3-5)
