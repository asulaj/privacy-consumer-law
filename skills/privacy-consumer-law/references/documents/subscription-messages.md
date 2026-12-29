# Messages of a subscription

**For:** Subscribers.

**When:** Payment renews, a trial becomes paid, or a price changes.

**Read the national rules on:** renewal, price-change, cancellation. `python3 SKILL/scripts/rules.py renewal price-change cancellation --in it,de`

**What the software must do so that this page is true:** [Trials, renewals and new prices](../software/shop.md), [Leave](../software/shop.md)

## Before the trial ends

`<!-- trial -->`

- Date, price, how to stop. Practice everywhere, law in some countries: read the page.

> Your trial ends on [[date]]. From then you pay [[price]] every [[period]]. To stop: [[place]], by [[date]].

Law: `acts/eu-consumer/C-565-22/Operative-part`

## Before the renewal

`<!-- renewal -->`

- Date, new period, price, last day to stop, the button. In the days the country asks for.

Law: `acts/eu-consumer/CRD/6(1)(o)`, `acts/eu-consumer/UTD/Annex-point-1(h)`

## Price change

`<!-- price -->`

- Old price, new price, from when, why (a reason that is in the contract), how to leave for free, and by when.

Law: `acts/eu-consumer/UTD/Annex-point-1(l)`, `acts/eu-consumer/DCD/19(2)`

## Receipt of the cancellation

`<!-- cancelled -->`

- Received on, ends on, last payment, what happens to the data.

Law: `acts/eu-consumer/UCPD/9(d)`
