# consent: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- not named by the authority (company, SI, 2026-09-01) [unknown] `cases/east/34`
  - Asked: May proof of consent be stored by a third party?
  - What: A company asked whether consent evidence may sit outside its own systems.
  - Why: Yes, with a proper processor contract, as long as the controller can show the consent existed when processing began.
  - Do: Store a consent record (who, what text, when, how) that you can produce at once, even if a vendor holds it.
  - Informacijski pooblaščenec, 07120-1/2026/364 · Art. 7(1) and 28 GDPR · [source](https://www.ip-rs.si/mnenja-zvop-2/dokazovanje-privolitve-in-mesto-njene-hrambe-1791373671), read 2026-12-29
  - «Bistveno je, da je upravljavec zmožen dokazati obstoj privolitve v trenutku začetka obdelave osebnih podatkov»
- not named by the authority (large online platforms (request of three supervisory authorities), EU, 2024-04-17) `cases/eu/28`
  - Asked: Is consent valid in a 'consent or pay' model used for behavioural advertising by large platforms?
  - What: Asked whether platforms may offer only a choice between consent to behavioural advertising and paying a fee.
  - Why: In most cases a binary choice does not give valid consent; platforms should consider a free alternative without behavioural advertising.
  - Do: Do not ship a bare accept-or-pay wall at large scale: add a free option with less data, explain the effect of each choice and do not price refusal out of reach.
  - European Data Protection Board, Opinion 08/2024 · GDPR Art. 4(11), 6(1)(a) and 7 · [source](https://www.edpb.europa.eu/system/files/2024-04/edpb_opinion_202408_consentorpay_en.pdf), read 2026-12-29
  - «it will not be possible for large online platforms to comply with the requirements for valid consent if they confront users only with a binary choice»
- IAB Europe (advertising trade association, EU, 2024-03-07) `cases/eu/20`
  - Asked: Is a recorded consent string personal data, and is the body that writes the consent framework a controller?
  - What: It set the technical and contractual framework that members used to record users' consent choices as a coded string.
  - Why: The consent string is personal data when it can be linked to a person, and an organisation that shapes how it is stored and shared can be a joint controller.
  - Do: If your SDK, standard or platform dictates how partners collect and pass consent, plan for joint-controller duties and an arrangement under Art. 26.
  - Court of Justice of the EU, C-604/22 · GDPR Art. 4(1), 4(7) and 26(1) · [source](https://publications.europa.eu/resource/cellar/e87758fb-dc64-11ee-b9d9-01aa75ed71a1.0011.05/DOC_1), read 2026-12-29
  - «must be classified as a ‘joint controller’ for the purpose of those provisions where, in the light of the particular circumstances of the individual case, it exerts influence»
- News Media Europe (news publishers' associations, EU, 2020-11-19) `cases/eu/33`
  - Asked: Does the French Conseil d'Etat ruling of June 2020 mean cookie walls are lawful?
  - What: Publishers asked about a French court ruling said to allow cookie walls.
  - Why: The court did not decide whether cookie walls are lawful; e-Privacy consent still has to meet the GDPR standard of free, specific and informed choice.
  - Do: Do not read a procedural court win as permission for a cookie wall; design consent to the GDPR standard.
  - European Data Protection Board, OUT2020-0122 · Directive 2002/58 Art. 5(3) and recital 17; GDPR Art. 94(2) · [source](https://www.edpb.europa.eu/system/files/documents/files/file1/out2020-0122_reply_letter_on_cookie_walls.pdf), read 2026-12-29
  - «the French Court did not take a position on whether “cookie walls” are lawful or not on the merits»
- Orange România (mobile telecom, EU, 2020-11-11) `cases/eu/2`
  - Asked: Does a signed contract with a consent clause and a ticked box prove the customer consented?
  - What: It kept copies of customers' identity documents, relying on a contract clause saying the customer agreed; the box had been ticked before signature and refusing needed an extra form.
  - Why: The company must prove an active, informed and free choice. A box ticked by the company, unclear terms or a harder way to say no do not prove it.
  - Do: Store evidence of the user's own action for each consent. Leave boxes empty, make no look as easy as yes, and say that the contract can be signed without it.
  - Court of Justice of the EU, C-61/19 · GDPR Art. 4(11) and 6(1)(a) · [source](https://publications.europa.eu/resource/cellar/e0efd353-2402-11eb-b57e-01aa75ed71a1.0010.05/DOC_1), read 2026-12-29
  - «the box referring to that clause has been ticked by the data controller before the contract was signed, or … the terms of that contract are capable of misleading the data subject»

## Done right

- Google (email and accounts, FR, 2026-09-23) `cases/west/20`
  - What: After the fine Google added at account creation that the account requires ad cookies and made Gmail ads clearly distinct from emails; the injunction was closed.
  - Why: The changes met the injunction.
  - Do: State plainly at signup what consent is tied to the account, and style ads so they cannot be mistaken for messages.
  - CNIL · Art. 82 loi Informatique et Libertés and L.34-5 CPCE · [source](https://www.cnil.fr/fr/cloture-injonction-google), read 2026-12-29
  - «Elles ont également modifié le format des annonces présentées dans la messagerie Gmail de sorte qu’elles se distinguent désormais clairement des véritables courriels.»
- Meta (social networks, EU, 2025-12-08) `cases/eu/74`
  - What: Meta undertook to offer EU users full data sharing with fully personalised ads, or less data with more limited personalisation.
  - Why: The Commission acknowledged this as the first such choice on Meta's networks after the breach decision.
  - Do: Offer a real middle option with less data next to full personalisation.
  - European Commission (DMA), Meta undertaking · Digital Markets Act Art. 5(2) · [source](https://digital-markets-act.ec.europa.eu/meta-commits-give-eu-users-choice-personalised-ads-under-digital-markets-act-2025-12-08_en), read 2026-12-29
  - «opting to share less personal data for an experience with more limited personalised advertising»

## Punished

- Enel (energy, IT, 2026-03-26), **EUR 563 052** [unknown] `cases/south/48`
  - What: Sales offers were added to service calls despite refusal, and consents were not checked for identity.
  - Why: Marketing without valid consent along the sales chain.
  - Do: Verify consent with double opt-in and keep service calls free of upsell for those who refused.
  - Garante per la protezione dei dati personali, Newsletter n. 545 · GDPR arts 6, 7, 24 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10233427), read 2026-12-29
  - «oltre alla sanzione di 563.052 euro, il Garante ha ordinato a Enel»
- General Motors (connected vehicles, US, 2026-01) `cases/us/8`
  - What: GM and OnStar enrolled drivers through a misleading flow and did not clearly say that precise location and driving behaviour were sold, including to consumer reporting agencies.
  - Why: Collection and sale without clear notice and affirmative consent; the order bans disclosure to consumer reporting agencies for five years and requires consent, access, deletion and an off switch.
  - Do: Never fold data sale into an enrolment screen for a feature. Ask separately, in plain words, and let people turn off location and ask for deletion.
  - FTC · FTC Act §5 · [source](https://www.ftc.gov/news-events/news/press-releases/2026/01/ftc-finalizes-order-settling-allegations-gm-onstar-collected-sold-geolocation-data-without-consumers), read 2026-12-29
  - «GM used a misleading enrollment process to get consumers to sign up for its OnStar connected vehicle service and OnStar Smart Driver feature»
- Meta (social networks, EU, 2025-04-23), **EUR 200 000 000** [appeal pending] `cases/eu/73`
  - What: EU users had to accept the combination of their data for personalised ads or pay a subscription.
  - Why: Users who refuse must get a less personalised but equivalent service; the binary choice was not freely given consent.
  - Do: Where you combine data across services, offer a no-combination version that works the same, not only a paid one.
  - European Commission (DMA), IP/25/1085 · Digital Markets Act Art. 5(2) · [source](https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_25_1085/IP_25_1085_EN.pdf), read 2026-12-29
  - «it did not give users the required specific choice to opt for a service that uses less of their personal data»
- YOTI LTD (identity and age verification app, ES, 2025), **EUR 950 000** [unknown] `cases/south/28`
  - What: Users’ biometric data, children’s included, fed research and development by default, and were kept too long.
  - Why: A default-on setting is no valid consent for special data.
  - Do: Keep training or research use of biometrics off until the user turns it on, and verify age.
  - AEPD, PS/00164/2025 · GDPR arts 9, 7, 5(1)(e) · [source](https://www.aepd.es/documento/ps-00164-2025.pdf), read 2026-12-29
  - «consienten por defecto a que sus datos biométricos se empleen en tratamientos de ‘investigación y desarrollo’»
- Freedelity (loyalty data company, BE, 2024-11-28) [confirmed on appeal] `cases/west/64`
  - What: It collected consumer identity data by reading eID cards at retailers' terminals, shared them between shops, with consent that was not free, specific or informed, and kept too much for too long.
  - Why: Consent failed the GDPR tests; ordered to comply under penalty payments; the Market Court upheld the substance but found the deadline too short, and it was doubled.
  - Do: Do not treat inserting an ID card as consent; collect only the fields you need, one consent per purpose, withdrawable as easily.
  - APD/GBA · Art. 4(11), 7 and 5 GDPR · [source](https://www.autoriteprotectiondonnees.be/citoyen/actualites/2025/12/08/dossier-freedelity-l-apd-donne-plus-de-temps-a-freedelity-et-ses-enseignes-clientes), read 2026-12-29
  - «si la Cour suit le raisonnement de l’APD sur le fond du dossier, elle estime que le délai de 4 mois accordé à Freedelity pour se mettre en conformité est trop court»
- Monument (alcohol addiction telehealth, US, 2024-04) [settled] `cases/us/29`
  - What: An addiction service promised data was «100% confidential» and HIPAA compliant while sharing it with Meta and Google ad systems.
  - Why: Disclosure without affirmative consent and false confidentiality and HIPAA claims.
  - Do: Do not claim HIPAA compliance or confidentiality unless the trackers on your pages and apps make it true.
  - FTC · FTC Act §5; Opioid Addiction Recovery Fraud Prevention Act · [source](https://www.ftc.gov/news-events/news/press-releases/2024/04/alcohol-addiction-treatment-firm-will-be-banned-disclosing-health-data-advertising-settle-ftc), read 2026-12-29
  - «disclosed users’ health information to third-party advertising platforms, including highly sensitive data that revealed that its customers were receiving help»
- Meta Platforms Ireland (social networks, EU, 2023-10-27) [unknown] `cases/eu/42`
  - What: Meta kept using behavioural data for advertising on contract or legitimate interest after being found in breach.
  - Why: The EDPB ordered Ireland to ban that processing across the EEA because waiting risked people's rights.
  - Do: When a regulator says your legal basis is wrong, change the flow at once; a ban can follow across the whole EEA.
  - European Data Protection Board (urgent decision, request of Norway), Urgent Binding Decision 01/2023 · GDPR Art. 6(1)(b) and (f) and 66(2) · [source](https://www.edpb.europa.eu/system/files/documents/2023-12/edpb_urgentbindingdecision_202301_no_metaplatformsireland_en_0.pdf), read 2026-12-29
  - «the EDPB considers that the ban should refer to Meta IE’s processing of personal data collected on Meta’s products for behavioural advertising purposes on the basis of Article 6(1)(b) GDPR and Article 6(1)(f) GDPR across the entire EEA»
- Meta Platforms Ireland Limited (social network (Facebook), IE, 2022-12), **EUR 210 000 000** [unknown] `cases/eu/39`
  - What: It processed users' data for behavioural advertising on the basis of its terms of use; Instagram got a separate EUR 180 million fine.
  - Why: The EDPB found contract was the wrong legal basis and demanded much higher fines than the drafts proposed.
  - Do: Do not hide advertising profiling behind 'necessary for the contract'; ask consent for it.
  - Data Protection Commission (Ireland), after EDPB binding decision 3/2022, Binding decisions 3/2022 and 4/2022 · GDPR Art. 6(1) and 65 · [source](https://www.edpb.europa.eu/system/files/documents/2023-04/edpb_ar_2022_-_executive_summary_en.pdf), read 2026-12-29
  - «an administrative fine for the additional infringement of Art. 6(1) GDPR should be imposed. This led to the Irish SA significantly increasing the fines in its final decisions»
