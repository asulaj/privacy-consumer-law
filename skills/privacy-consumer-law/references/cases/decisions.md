# decisions: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- SCHUFA (credit scoring agency, EU, 2023-12-07) `cases/eu/11`
  - Asked: Is producing a credit score an automated decision when another company makes the final choice?
  - What: It computed an automated credit score that lenders relied on heavily to refuse or grant contracts.
  - Why: Producing the score is itself an automated decision when the client draws strongly on it, so the GDPR limits on such decisions apply to the scorer.
  - Do: If your score, ranking or risk flag decides what happens to a person downstream, treat it as an automated decision: legal basis, explanation and human review.
  - Court of Justice of the EU, C-634/21 · GDPR Art. 22(1) · [source](https://publications.europa.eu/resource/cellar/acd82fb9-94e3-11ee-b164-01aa75ed71a1.0010.05/DOC_1), read 2026-12-29
  - «constitutes ‘automated individual decision-making’ within the meaning of that provision, where a third party, to which that probability value is transmitted, draws strongly on that probability value»

## Done right

- EDPS (guidance on human review of automated decisions, EU, 2025-09-23) `cases/eu/50`
  - What: The supervisor examined what makes human oversight of automated decisions real.
  - Why: A person added to the loop does not by itself prevent harmful outcomes; the reviewer needs control, training and authority to override.
  - Do: Give reviewers the inputs, time and an override button, log overrides and watch for rubber-stamping.
  - European Data Protection Supervisor, TechDispatch 2/2025 · Regulation (EU) 2018/1725; AI Act context · [source](https://www.edps.europa.eu/data-protection/our-work/publications/techdispatch/2025-09-23-techdispatch-22025-human-oversight-automated-making_en), read 2026-12-29
  - «simply adding a human within the decision-making process does not inherently ensure better outcomes, nor should it serve as a means to deflect accountability»
- controller not named by the authority (ride-hailing platform) (transport app, EE, 2025-05-30) [unknown] `cases/east/66`
  - What: After years of dispute over drivers rating passengers, the company produced a complete legitimate interest assessment, fixed its notices and deleted old ratings; the case ended with a reprimand and no fine.
  - Why: Rating users can rest on legitimate interest only with a real, documented balancing test, access to one's ratings and an easy way to object.
  - Do: If your app scores users, write the balancing test first, set retention, show people their rating and let them object in the app.
  - Andmekaitse Inspektsioon, 2.1.-1/23/1109-1754-1 · GDPR Art. 6(1)(f), 13 · [source](https://www.edpb.europa.eu/system/files/2025-08/ee-sa-05-25-decisionpublic_.pdf), read 2026-12-29
  - «this requires a proper legitimate interest assessment (LIA) to be carried out, including additional safeguards»

## Punished

- Uber (ride-hailing platform, NL, 2026-08-21), **EUR 824 990 000** [appeal pending] `cases/west/5`
  - What: Drivers were deactivated by fully automated processing without human assessment.
  - Why: Decisions with a significant effect on a person cannot rest on automation alone without the legal safeguards.
  - Do: Never suspend or ban a paying user or worker automatically: queue it for a human who can overturn it, and explain it.
  - AP (Netherlands, lead), with CNIL · Art. 22 GDPR · [source](https://www.autoriteitpersoonsgegevens.nl/en/current/uber-fined-nearly-825-million-euros-for-automated-driver-blocking), read 2026-12-29
  - «There was no human assessment here.»
- not named by the authority (finance, DE, 2025-09-30), **EUR 492 000** `cases/north/30`
  - What: Credit card applications were rejected automatically despite good credit, and applicants who asked were not properly told why. The company accepted the fine.
  - Why: People subject to automated decisions have a right to an explanation.
  - Do: For every automatic rejection, store the reasons and be able to give them to the person on request.
  - HmbBfDI, Zwischenbilanz 2025 · GDPR Art. 15, 22 · [source](https://datenschutz-hamburg.de/news/zwischenbilanz-2025-hmbbfdi-verhaengt-bussgelder-von-insgesamt-775000-euro), read 2026-12-29
  - «gegen ein Unternehmen aus der Finanzwirtschaft ein Bußgeld in Höhe von 492.000 Euro wegen Verstößen gegen die Rechte betroffener Kund:innen bei automatisierten Entscheidungen»
