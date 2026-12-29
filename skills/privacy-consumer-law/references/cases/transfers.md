# transfers: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- not named by the authority (health provider, SI, 2026-08-07) [unknown] `cases/east/32`
  - Asked: Does national law forbid putting health data in a cloud in another EU state run by a company with a US parent?
  - What: A controller asked whether it could move health data to such a cloud.
  - Why: The national rule on health data does not ban every transfer across the border; the controller still has to judge the legal basis, purposes and risks itself.
  - Do: Choosing an EU region is not the whole answer: assess the US-parent risk and security of the provider and keep the assessment.
  - Informacijski pooblaščenec, 07121-1/2026/775 · Art. 23(4) ZVOP-2; GDPR · [source](https://www.ip-rs.si/mnenja-zvop-2/prenos-zdravstvenih-podatkov-v-oblak-1786105959), read 2026-12-29
  - «da ne pomeni prepovedi vsakega prenosa podatkov o zdravju čez meje Republike Slovenije»
- European Medicines Agency (EU agency (medicine safety platform on cloud), EU, 2024) `cases/eu/48`
  - Asked: Are the planned safeguards enough for a high-risk data platform, and does possible foreign access make it a transfer?
  - What: Asked for a prior consultation on a new pharmacovigilance analytics platform using cloud providers.
  - Why: Its measures were judged sufficient if the recommendations are followed; the mere risk that a foreign authority or entity could get remote access is not itself a transfer.
  - Do: Separate real transfers written into contracts from the theoretical risk of foreign access, assess both and document the safeguards.
  - European Data Protection Supervisor, 2024-0531 · Regulation (EU) 2018/1725 Art. 40(2) and Chapter V · [source](https://www.edps.europa.eu/system/files/2025-01/2024-0531_edps_formal_supervisory_opinion_en.pdf), read 2026-12-29
  - «the mere risk that remote access by third country entities to data processed in the EEA may take place, does not constitute a transfer»
- European Commission (Q&A on standard contractual clauses, EU, 2022) `cases/eu/52`
  - Asked: Can the parties change the text of the standard contractual clauses?
  - What: Answers to businesses on whether the standard clauses can be edited.
  - Why: Filling options, modules and annexes is fine; changing the clause text means they can no longer be used for transfers unless an authority approves them.
  - Do: Never redline the standard clauses in contract templates; put extra terms outside them without contradicting them.
  - European Commission, SCC Q&A · Decision 2021/914; GDPR Art. 46 · [source](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/new-standard-contractual-clauses-questions-and-answers-overview_en), read 2026-12-29
  - «if the parties change the text of the SCCs themselves (i.e. beyond choosing the relevant modules and/or options and filling in square brackets and annexes), the modified clauses may no longer be used»

## Done right

- CISPE (code of conduct for cloud infrastructure providers, EU, 2021-05-19) `cases/eu/46`
  - What: A code for infrastructure-as-a-service providers was submitted for approval.
  - Why: The Board accepted it while stating it is not a transfer tool: transfers still need their own safeguards.
  - Do: Do not present adherence to a code as covering international transfers; add standard clauses or another Chapter V tool.
  - European Data Protection Board, Opinion 17/2021 · GDPR Art. 40, 46(2)(e) · [source](https://www.edpb.europa.eu/system/files/documents/2021-05/edpb_opinion_202117_cispecode_en_0.pdf), read 2026-12-29
  - «The present code is not a code of conduct according to article 46(2)(e) meant for international transfers of personal data»

## Punished

- MLU B.V. (taxi app (Yango), NL, 2026-05-08), **EUR 100 000 000** [appeal pending] `cases/west/30`
  - What: It passed personal data of drivers and riders in Norway and Finland to companies in Russia without protecting them properly.
  - Why: Transfers outside the EEA need real protection of the data.
  - Do: Map where every backend and support vendor stores data and do not ship data to a country without a valid safeguard.
  - AP · GDPR chapter V · [source](https://www.autoriteitpersoonsgegevens.nl/documenten/besluit-boete-yango), read 2026-12-29
  - «De Autoriteit Persoonsgegevens (AP) heeft MLU B.V. een boete van 100 miljoen euro opgelegd, voor het doorgeven van persoonsgegevens naar Rusland.»
- OkCupid and Match Group Americas (dating app, US, 2026-03) [settled] `cases/us/6`
  - What: The FTC alleged the app gave a company its founders had invested in millions of user photos and location data, against what the privacy policy said.
  - Why: The recipient was not a service provider or partner named in the policy, users were not told and had no opt-out.
  - Do: Share user data only with the kinds of recipients your privacy notice names, under a written contract that limits use. A founder's side investment is a third party.
  - FTC · FTC Act §5 · [source](https://www.ftc.gov/news-events/news/press-releases/2026/03/ftc-takes-action-against-match-okcupid-deceiving-users-sharing-personal-data-third-party), read 2026-12-29
  - «OkCupid provided the third party with access to nearly three million OkCupid user photos as well as location and other information without placing any formal or contractual restrictions»
- Hangzhou DeepSeek Artificial Intelligence and others (AI chatbot, IT, 2025-01-30) [unknown] `cases/south/42`
  - What: Immediate definitive limitation on processing data of people in Italy.
  - Why: The answers on legal basis, notice and storage were judged inadequate.
  - Do: Before launching an AI service in the EU, have a notice, legal basis, representative and transfer answers ready.
  - Garante per la protezione dei dati personali, doc. web 10098477 · GDPR arts 6, 12-14, 27, 31, 32 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10098477), read 2026-12-29
  - «la misura della limitazione definitiva del trattamento di dati personali di interessati che si trovano nel territorio italiano»
- Meta Ireland (social network, IE, 2023-05), **EUR 1 200 000 000** [unknown] `cases/eu/40`
  - What: Meta transferred Facebook users' data from the EU to the United States.
  - Why: The Irish authority imposed the fine following the EDPB's binding decision on these transfers.
  - Do: Map where personal data goes, use a valid transfer tool with real supplementary protection, and be able to switch a region off.
  - Data Protection Commission (Ireland), after EDPB binding decision 1/2023, Binding decision 1/2023 · GDPR Art. 46 and 65 · [source](https://www.edpb.europa.eu/system/files/documents/2024-04/edpb_ar_2023_executive_summary_en.pdf), read 2026-12-29
  - «€1.2 billion fine to Meta Ireland Limited issued by the Irish DPA following the EDPB's Binding Decision 1/2023»
- Instituto Nacional de Estatística (national statistics census, PT, 2022-12-12), **EUR 4 300 000** [unknown] `cases/south/68`
  - What: Health and religion data processed unlawfully, optional questions not shown as optional, poor processor choice, US transfers and no DPIA.
  - Why: Five GDPR infringements in an online census run over a US provider.
  - Do: Label optional sensitive questions, check where your CDN processes data and do a DPIA before mass collection.
  - CNPD, Deliberação/2022/1072 · GDPR arts 9, 13, 28, 35, 44 · [source](https://www.cnpd.pt/comunicacao-publica/noticias/cnpd-sanciona-ine-por-cinco-contraordenacoes/), read 2026-12-29
  - «tendo aplicado em cúmulo jurídico uma coima única no valor de 4,3 milhões de euros»
