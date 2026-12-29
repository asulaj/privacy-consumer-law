# price: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- Aldi Süd (supermarkets, EU, 2024-09-26) `cases/eu/5`
  - Asked: Must an advertised percentage discount be calculated on the lowest price of the last 30 days, or is it enough to show that price?
  - What: Its weekly leaflet showed percentage cuts and a 'price highlight' computed from the latest price, while the lowest price of the last 30 days was only mentioned in small text.
  - Why: Any announced reduction, percentage or slogan, must be calculated on the lowest price of the previous 30 days.
  - Do: Compute the discount badge from the 30-day lowest price stored per product, not from yesterday's price.
  - Court of Justice of the EU, C-330/23 · Directive 98/6 Art. 6a · [source](https://publications.europa.eu/resource/cellar/4927d12c-7be8-11ef-bbbe-01aa75ed71a1.0005.05/DOC_1), read 2026-12-29
  - «in the form of a percentage, or in the form of a promotional statement intended to highlight the advantageous nature of the announced price, must be determined on the basis of the ‘prior price’»
- not named by the authority (ticket sellers, NL, 2017-07-04) [unknown] `cases/west/57`
  - Asked: How must ticket sellers display mandatory costs?
  - What: ACM told ticket sellers how to show mandatory costs.
  - Why: Per ticket costs belong in the base price; per booking costs must be shown at the start; only optional extras later.
  - Do: Show fees per ticket inside the price and per order fees before the first step of checkout.
  - ACM · Price indication rules · [source](https://www.acm.nl/en/publications/publication/17431/Online-providers-of-tickets-to-list-unavoidable-costs-with-prices), read 2026-12-29
  - «The law stipulates that providers must include all unavoidable costs (calculated per ticket) in the base price.»

## Done right

- CPC Network (video games using virtual currencies, EU, 2026-09-30) `cases/eu/63`
  - What: The network's principles for games with virtual currency were published as the standard it is now enforcing against nine companies.
  - Why: Players must see real-money prices, not be forced to buy more currency than needed, and keep the 14-day withdrawal right.
  - Do: Show each in-game item's price in euros, sell currency in any amount, offer refunds of unused currency and protect children by default.
  - Consumer Protection Cooperation network with the European Commission, IP/26/2018 · EU consumer law; Key Principles on in-game virtual currencies · [source](https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_26_2018/IP_26_2018_EN.pdf), read 2026-12-29
  - «Clear and transparent pricing : show the real-world price of in-game items and currencies that consumers need to buy to play the game»
- CCC and Answear (online clothing and footwear shops, HU, 2025-11-19) [settled] `cases/east/19`
  - What: Investigated for misleading sale prices, both offered commitments to fix how prices are shown and the authority accepted them instead of fining.
  - Why: Early, concrete commitments on price display can end a case without a fine.
  - Do: When a price display is challenged, propose a concrete fix with a deadline; better, show the reference price and the real reduction from the start.
  - GVH · Hungarian Unfair Commercial Practices Act · [source](https://www.gvh.hu/en/press_room/press_releases/press-releases-2025/about-you-to-pay-more-than-one-billion-forints-to-hungarians), read 2026-12-29
  - «Investigations into CCC and Answear concluded with accepted commitments, under which both operators pledged to enhance price display practices»
- Vinted (second-hand marketplace, EU, 2024-06-18) `cases/eu/59`
  - What: Vinted now shows the total price including the automatic buyer protection fee, drops 'free' ads and explains refunds, seller identity checks and ratings. It did not accept the request on delivery fees.
  - Why: A fee added at checkout without warning misled consumers.
  - Do: Include every mandatory fee in the price shown on listings and say up front that delivery comes on top, with the minimum amount.
  - Consumer Protection Cooperation network with the European Commission, IP/24/3292 · Unfair Commercial Practices, Consumer Rights and Unfair Contract Terms Directives · [source](https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_24_3292/IP_24_3292_EN.pdf), read 2026-12-29
  - «Informing consumers upfront about the total price of goods offered for sale on Vinted, including the so-called ‘ buyer protection fee»
- D-reizen and CheapTickets.nl (online travel, NL, 2016-11-09) [settled] `cases/west/56`
  - What: After an investigation both changed their sites so prices include unavoidable costs.
  - Why: Comparable, honest prices.
  - Do: Put all unavoidable costs in the first price shown.
  - ACM · Price indication rules · [source](https://www.acm.nl/en/publications/publication/16602/From-now-on-D-reizen-and-CheapTicketsnl-are-clear-about-prices), read 2026-12-29
  - «This means that the prices will include all unavoidable costs.»

## Punished

- Netia (telecom operator, PL, 2026-12-17), **PLN 16 000 000** [unknown] `cases/east/6`
  - What: Advertised monthly prices already included two PLN 5 discounts, one for giving marketing consent and one for e-invoices, without saying so.
  - Why: A price that depends on a condition must be shown with the condition and the amount without it, from the start. The page says over PLN 16 million.
  - Do: If a discount needs marketing consent or e-billing, show the base price, the discount and its condition on the first screen, not at the end of checkout.
  - UOKiK · Act on competition and consumer protection (unfair market practices) · [source](https://uokik.gov.pl/en/discounted-price-in-the-advert-but-not-on-the-bill-netia-fined-over-pln-16-million), read 2026-12-29
  - «The prices presented in advertisements and during conversations with sales consultants already include these discounts.»
- Leen Bakker (furniture webshop, NL, 2025-11-11), **EUR 130 000** [confirmed on appeal] `cases/west/47`
  - What: Advertised discounts against a from-price that was not the real lowest price of the previous 30 days.
  - Why: The discount was fake or smaller; the court confirmed the fine and it is now final.
  - Do: Compute the reference price from your price history as the lowest of the last 30 days, never from a field typed by marketing.
  - ACM · Price indication rules (30 day rule) · [source](https://www.acm.nl/nl/publicaties/rechtbank-bevestigt-boetes-acm-voor-nepkortingen-leen-bakker-en-koopjedeal), read 2026-12-29
  - «De rechtbank bevestigt dat de ACM terecht boetes heeft opgelegd van respectievelijk 130.000 en 163.000 euro.»
- Koopjedeal (deal webshop, NL, 2025-11-11), **EUR 163 000** [confirmed on appeal] `cases/west/48`
  - What: It artificially raised from-prices to show discounts.
  - Why: Consumers saw a fake discount; the court confirmed the fine.
  - Do: Block publishing a strike-through price that exceeds the 30 day low.
  - ACM · Price indication rules · [source](https://www.acm.nl/nl/publicaties/rechtbank-bevestigt-boetes-acm-voor-nepkortingen-leen-bakker-en-koopjedeal), read 2026-12-29
  - «Koopjedeal kunstmatig ‘van-prijzen’ heeft opgehoogd.»
- Marion (mattress TV sales and home visits, IT, 2025-07-23), **EUR 3 000 000** [unknown] `cases/south/38`
  - What: A discount against a price never applied, no lowest price of the last 30 days, then pressure at home to buy more.
  - Why: Misleading price reductions and aggressive selling.
  - Do: Compute a strike-through price from the lowest price of the last 30 days, and do not upsell by pressure.
  - AGCM, PS12706 · Codice del consumo (unfair commercial practices) · [source](https://www.agcm.it/media/comunicati-stampa/2025/7/PS12706-), read 2026-12-29
  - «un elevato sconto rispetto a un prezzo pieno (o valore di mercato) barrato che non risulta mai applicato»
- NextMed (telehealth weight-loss membership, US, 2025-07) [settled] `cases/us/17`
  - What: A monthly price was advertised without saying that the drug, the lab work and the consultation cost extra, with a hidden one-year commitment and early termination fee.
  - Why: The advertised price and terms misled people about total cost and lock-in.
  - Do: Show next to the price what it does not include, the minimum term and the exit fee.
  - FTC · FTC Act §5; ROSCA · [source](https://www.ftc.gov/news-events/news/press-releases/2025/07/ftc-takes-action-against-telemedicine-firm-nextmed-over-charges-it-used-misleading-prices-fake), read 2026-12-29
  - «without adequately disclosing that the price did not include the cost of the actual GLP-1 drug, the cost of the lab work»
- Ryanair, Vueling, Easyjet, Norwegian and Volotea (low-cost airlines, ES, 2024-11-22), **EUR 178 933 631** [appeal pending] `cases/south/33`
  - What: Fined for cabin-bag surcharges, paid adjacent seats for dependants, no cash at airports, boarding-pass fees and unclear prices; told to stop.
  - Why: Very serious consumer infringements; the fine was based on the illicit profit. Courts have suspended some fines in interim orders.
  - Do: Do not charge extra for what comes with the service, seat carers next to dependants at no cost, and show the full comparable price.
  - Ministerio de Derechos Sociales, Consumo y Agenda 2030, Ministerial order · TRLGDCU art. 47(1) j, m, ñ · [source](https://www.dsca.gob.es/es/comunicacion/notas-prensa/consumo-sanciona-179-millones-euros-cinco-aerolineas-low-cost-practicas), read 2026-12-29
  - «sanciones por prácticas abusivas contra cinco aerolíneas lowcost por un importe total cercano a los 179 millones de euros»
- eBilet (ticket sales site, PL, 2023-11-16), **PLN 1 325 880** [appeal pending] `cases/east/9`
  - What: It advertised 'price from' amounts that nobody could buy at, adding a mandatory service fee later. A separate decision fined it for telling customers it had 180 days to refund cancelled events.
  - Why: Mandatory fees must be inside the first price shown; adding them at the end is drip pricing. The fine concerned the false refund deadline; for the fees it accepted binding commitments and refunds.
  - Do: Include every compulsory fee in the first price on lists, ads and emails.
  - UOKiK · Act on competition and consumer protection (unfair market practices) · [source](https://uokik.gov.pl/en/a-commitment-and-a-fine-two-decisions-by-president-of-uokik-in-the-ebilet-case), read 2026-12-29
  - «This price will have to include a service fee or other mandatory fees, if any.»
