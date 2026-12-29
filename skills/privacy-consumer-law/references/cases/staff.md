# staff: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- Comune di Pescara (municipal police body cameras, IT, 2026-02-20) [unknown] `cases/south/14`
  - Asked: Can the municipal police use body cameras as described in our DPIA?
  - What: The city filed its impact assessment on body cameras and got a negative opinion.
  - Why: Among other points, the vendor’s access to the footage counted as a transfer issue.
  - Do: Map every vendor access to recordings, including remote support, before claiming data stays local.
  - Garante per la protezione dei dati personali, Newsletter n. 543 · GDPR art. 36 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10222071), read 2026-12-29
  - «Garante privacy al comune di Pescara: no alle body cam della Polizia locale»
- Secure Practice (security training software, NO, 2022) [unknown] `cases/north/69`
  - Asked: Can a supplier profile employees to adapt security training, and who is responsible?
  - What: A vendor asked about profiling employees to tailor security training. It can be done lawfully; employer and vendor share responsibility in places, and more transparency than the law strictly requires was recommended.
  - Why: Who decides what at each stage determines who is controller.
  - Do: For employee-profiling features, hide individual profiles from the employer and document each party's role.
  - Datatilsynet (Norway) regulatory sandbox, Sandbox report: secure-practice-adapted-security-training · GDPR Art. 6, 26, 35 · [source](https://www.datatilsynet.no/en/regulations-and-tools/reports-on-specific-subjects/reports/secure-practice-adapted-security-training/), read 2026-12-29
  - «The sandbox project concerns how such a service can be made privacy-friendly.»

## Done right

- not named by the authority (electronics installer, LU, 2026-07-09) [unknown] `cases/west/69`
  - What: The CNPD examined CCTV, access control, a technicians' tablet app and call recording and retained no grievance, closing the inquiry.
  - Why: No breach was found on the points checked; the decision gives little detail.
  - Do: The decision does not say why the tools passed, so do not read it as approval of any particular setup.
  - CNPD, 6FR/2026 · GDPR · [source](https://cnpd.public.lu/content/dam/cnpd/fr/decisions-fr/2026/dlibration-n6fr-2026.pdf), read 2026-12-29
  - «l’avaient amené à ne pas retenir des griefs en lien avec l’objet de l’enquête à l’encontre du contrôlé.»

## Punished

- Selematic Spa (packaging machinery, IT, 2026-11-25), **EUR 27 000** [unknown] `cases/south/64`
  - What: A former employee’s address stayed active for almost three years with mail forwarded to the sales team, two messages used in court.
  - Why: Continuity of business did not justify it.
  - Do: At exit, close the address with an auto-reply pointing elsewhere instead of forwarding.
  - Garante per la protezione dei dati personali, provv. 913 · GDPR arts 5, 6, 13 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10328484), read 2026-12-29
  - «aveva mantenuto attivo per quasi tre anni l’indirizzo di posta elettronica aziendale di un ex dipendente»
- Amazon France Logistique (warehouse logistics, FR, 2025-12-23), **EUR 15 000 000** [reduced on appeal] `cases/west/17`
  - What: The CNIL fined EUR 32 million over scanner based monitoring of warehouse staff; the Conseil d’État cancelled part of the findings and cut the fine.
  - Why: The three productivity and idle time indicators were held lawful on legitimate interest. Keeping every indicator and its raw data per worker for 31 days breached data minimisation, and breaches on information and camera software security also stood.
  - Do: Monitoring indicators can be lawful, but justify each one and its retention, do not keep every detailed indicator per worker for a month, inform all staff including agency workers and secure camera software.
  - Conseil d'État, CE 492830 · Art. 5(1)(c), 12, 13 and 32 GDPR · [source](https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2025-12-23/492830), read 2026-12-29
  - «la société Amazon France Logistique par la délibération de la formation restreinte de la CNIL du 27 décembre 2023 est ramené à 15 000 000 euros.»
- MAJOREL SP SOLUTIONS, S.A. (contact centre, ES, 2025-11-19), **EUR 48 000** [settled] `cases/south/29`
  - What: The employer passed workers’ personal mobile numbers to a client for authentication codes; it paid the reduced amount.
  - Why: No legal basis: two-factor codes on a personal phone are not needed for the job contract.
  - Do: Give staff a work device or an app option; do not require a personal number for two-factor.
  - AEPD, PS/00456/2025 · GDPR art. 6(1)(b) · [source](https://www.aepd.es/documento/ps-00456-2025.pdf), read 2026-12-29
  - «MAJOREL SP SOLUTIONS, S.A. ha procedido al pago de la sanción en la cuantía de 48.000,00 euros»
- Sicuritalia S.p.A. (security services, IT, 2025-10-09), **EUR 500 000** [unknown] `cases/south/66`
  - What: The firm could systematically collect and consult staff email and internet data, and reached a former worker’s mailbox.
  - Why: Workplace monitoring without the required safeguards.
  - Do: Do not keep mail and browsing logs for open-ended uses; fix purpose, period and labour agreement first.
  - Garante per la protezione dei dati personali, doc. web 10185435 · GDPR arts 5, 6, 13, 88 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10185435), read 2026-12-29
  - «consistente nella raccolta sistematica delle informazioni e la possibilità di accesso alle stesse da parte della Società»
- Tractor Supply Company (retail chain, US-CA, 2025-09-30), **USD 1 350 000** `cases/us/53`
  - What: The privacy policy did not tell consumers their rights, job applicants got no notice, opt-out signals were not honoured and contracts with recipients were missing.
  - Why: Applicants and employees have CCPA rights too, and sharing needs a contract with privacy terms.
  - Do: Give job applicants their own privacy notice on the careers form, and sign privacy terms with every recipient.
  - CalPrivacy (California Privacy Protection Agency) · CCPA · [source](https://privacy.ca.gov/2025/09/nations-largest-rural-lifestyle-retailer-to-pay-1-35m-over-ccpa-violations/), read 2026-12-29
  - «Failing to notify California job applicants of their privacy rights and how to exercise them»
- SAMARITAINE SAS (department store, FR, 2025-09-18), **EUR 100 000** [unknown] `cases/west/10`
  - What: Cameras disguised as smoke detectors, also recording sound, were placed in stockrooms without prior documented analysis and without involving the DPO.
  - Why: Hidden monitoring is only allowed in exceptional, temporary and proportionate cases that are assessed beforehand.
  - Do: Do not offer hidden or audio recording of staff by default; require a documented assessment and an end date before any such feature is switched on.
  - CNIL · Art. 5 and 38 GDPR · [source](https://www.cnil.fr/fr/cameras-dissimulees-la-cnil-sanctionne-la-samaritaine), read 2026-12-29
  - «pour avoir dissimulé des caméras dans les réserves du magasin.»
- Aktiebolaget Storstockholms Lokaltrafik (public transport, SE, 2025-07-03), **SEK 75 000** [unknown] `cases/north/32`
  - What: Two companies in the group were each fined for storing ship captains' sobriety test results longer and more widely than needed.
  - Why: Testing could be justified, but storing everything for that long was not necessary.
  - Do: Do not collect or keep more test results than the safety check needs, and delete them on a short schedule.
  - IMY, SL group decisions · GDPR Art. 5(1)(c), 5(1)(e), 6 · [source](https://www.imy.se/en/news/administrative-fines-against-two-companies-in-the-sl-group2/), read 2026-12-29
  - «it is not necessary to collect and store employee’s sobriety tests to the extent SL and WÅAB have done»
- ROUMASPORT SRL (sports goods retailer, RO, 2025-05-09), **EUR 5000** [unknown] `cases/east/38`
  - What: It opened the video system of one site and used footage of employees, among other things to discipline them.
  - Why: Security cameras cannot be silently reused to investigate staff; the purpose and legal ground must cover it.
  - Do: Restrict camera playback to named roles and purposes, log every access, and write down before if footage may ever serve discipline.
  - ANSPDCP · Art. 5(1)(a)-(b) and 6(1) GDPR; Law 190/2018 art. 5 · [source](https://www.dataprotection.ro/?page=Comunicat_Presa_09.05.2025&lang=ro), read 2026-12-29
  - «a prelucrat ilegal imaginea angajaților săi, inclusiv în scopul cercetării disciplinare a acestora»
- Regione Lombardia (public employer, IT, 2025-04-29), **EUR 50 000** [unknown] `cases/south/43`
  - What: Email metadata kept 90 days and web browsing logs 12 months, without a union agreement.
  - Why: Staff monitoring needs the labour-law safeguard and short retention.
  - Do: Set short default retention for mail metadata and browsing logs and get the required agreement before collecting more.
  - Garante per la protezione dei dati personali, provv. 243 · GDPR arts 5, 6, 88; Statuto lavoratori art. 4 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10134221), read 2026-12-29
  - «di pagare la somma di euro 50.000,00 (cinquantamila/00) a titolo di sanzione amministrativa pecuniaria»
- not named by the authority (employer with home office staff, SK, 2025) [unknown] `cases/east/72`
  - What: An employer recorded where staff were when they logged their start and end of work from outside the office. The authority imposed a fine (amount not published) and corrective measures.
  - Why: Labour law asks for a record of working time, not of location, so there was no legal basis, and staff were not fully informed.
  - Do: A time clock in an app should not capture GPS unless you have a separate, documented reason.
  - Úrad na ochranu osobných údajov SR · GDPR Art. 6(1), 12(1), 13(1)(c) · [source](https://dataprotection.gov.sk/files/annual-reports/uoou_sprava-stave-ochrany-osobnych-udajov_2025.pdf), read 2026-12-29
  - «času svojich zamestnancov, nie zaznamenávanie ich polohy»
- Yakima Valley Memorial Hospital (community hospital, US, 2023), **USD 240 000** [settled] `cases/us/71`
  - What: Settlement after a breach report about staff looking into medical records (security guards snooping, as HHS titles it).
  - Why: Policies did not stop staff from reading records they had no job reason to open.
  - Do: Give staff roles only the records their job needs, log every read of a sensitive record and review the logs.
  - HHS Office for Civil Rights · 45 CFR 164.316 · [source](https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/yakima-ra-cap/index.html), read 2026-12-29
  - «The requirement to implement reasonable and appropriate policies and procedures to comply with the standards»
