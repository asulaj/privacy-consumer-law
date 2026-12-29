# deletion: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- not named by the authority (occupational health, IE, 2025) [unknown] `cases/north/49`
  - Asked: Can a health provider refuse to erase medical notes?
  - What: An occupational health provider was right to keep medical notes despite an erasure request, but broke the law by not answering within one month.
  - Why: A valid ground to refuse does not remove the deadline to reply.
  - Do: Put a one-month timer on every erasure request, including those you will refuse.
  - Data Protection Commission, Case Studies 2025, Case Study 12 · GDPR Art. 9(2)(h), 12(3), 17 · [source](https://www.dataprotection.ie/sites/default/files/uploads/2026-06/DPC-Case-Studies-Booklet-2025-Final.pdf), read 2026-12-29
  - «the organisation had a valid legal basis to refuse the erasure request. However, the DPC further found that the organisation failed to meet its obligation under Article 12(3)»
- not named by the authority (recruitment, IE, 2025) [unknown] `cases/north/50`
  - Asked: May an employer refuse to delete an unsuccessful job application before its retention period ends?
  - What: An organisation kept unsuccessful job applications for 12 months and refused erasure without saying which legal exception it relied on.
  - Why: A refusal must name the exception, here the defence of legal claims.
  - Do: Make refusal templates state the exact Article 17(3) ground and the date the data will go.
  - Data Protection Commission, Case Studies 2025, Case Study 14 · GDPR Art. 12, 17(3)(e) · [source](https://www.dataprotection.ie/sites/default/files/uploads/2026-06/DPC-Case-Studies-Booklet-2025-Final.pdf), read 2026-12-29
  - «it had failed to properly rely on Article 17(3)(e) of the GDPR when responding to the complainant’s erasure request»

## Done right

- not named by the authority (website operator, SK, 2025) [unknown] `cases/east/75`
  - What: A person complained that their email address stayed published despite three erasure requests. The operator removed it and the authority set the complaint aside as manifestly unfounded.
  - Why: The person had given the address knowing it would be published, and the operator then honoured the request.
  - Do: Delete published contact details as soon as someone asks, even if you were allowed to publish them.
  - Úrad na ochranu osobných údajov SR · GDPR Art. 17 · [source](https://dataprotection.gov.sk/files/annual-reports/uoou_sprava-stave-ochrany-osobnych-udajov_2025.pdf), read 2026-12-29
  - «prevádzkovateľ vyhovel žiadosti dotknutej osoby o výmaz»
- not named by the authority (gaming, IE, 2025) [unknown] `cases/north/52`
  - What: A gaming company that had asked many extra identity questions before deleting an account agreed to delete on a request from the registered email, and pointed to its self-service deletion tool.
  - Why: A simpler proof of ownership and an automated route were available.
  - Do: Offer in-app account deletion, and verify by the registered email or existing two-factor before asking anything else.
  - Data Protection Commission, Case Studies 2025, Case Study 39 · GDPR Art. 12, 17 · [source](https://www.dataprotection.ie/sites/default/files/uploads/2026-06/DPC-Case-Studies-Booklet-2025-Final.pdf), read 2026-12-29
  - «prepared to delete the individual’s account if the individual contacted them from the email address registered with the account»
- Crowd Tech (trading platform, CY, 2021) [unknown] `cases/east/91`
  - What: An erasure request was lost because the employee who received it did not forward it. It was handled once the complaint arrived and the case was closed with no further measure.
  - Why: A short delay that was then cured, with cooperation and a request register, was a minor infringement.
  - Do: Keep a register of rights requests and make any staff inbox forward them automatically.
  - Office of the Commissioner for Personal Data Protection (Cyprus), 11.17.001.008.076 · GDPR Art. 17 · [source](https://www.edpb.europa.eu/system/files/2022-04/cy_2021-08_decisionpublic.pdf), read 2026-12-29
  - «the controller eventually complied with the erasure request, Cyprus SA is of the view that the mere delay appears to be a minor infringement»

## Punished

- Barbuti Spa (menswear retail, IT, 2026-09-23), **EUR 5 000** [unknown] `cases/south/60`
  - What: A deletion request sent to a company address other than the privacy one was ignored and SMS kept coming.
  - Why: Requests count wherever they reach the company, and SMS must offer a way to stop.
  - Do: Route any deletion or stop request from any inbox into one queue, and put an opt-out in every SMS.
  - Garante per la protezione dei dati personali, provv. 644 · GDPR arts 12, 17, 21 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10313206), read 2026-12-29
  - «Le aziende devono garantire che tali richieste siano gestite correttamente, anche quando vengono inviate a un indirizzo email aziendale diverso»
- EXTIA (IT consulting and recruitment, FR, 2026-07-21), **EUR 300 000** [unknown] `cases/west/3`
  - What: Erasure requests were not handled properly: of 265 received in 2024 more than three quarters were not processed or not satisfactorily, and many people were not told the outcome.
  - Why: The controller must act on erasure requests and inform the person within the legal time limit.
  - Do: Put every erasure request in a tracked queue with a deadline, run the deletion across all stores and send the person the result.
  - CNIL · Art. 12 and 17 GDPR · [source](https://www.cnil.fr/fr/sanction-non-respect-droits-personnes-extia), read 2026-12-29
  - «sur les 265 demandes d’effacement reçues par la société en 2024 … plus des trois quarts n’avaient pas été traitées ou ne l’avaient pas été de manière satisfaisante.»
- Criteo (advertising technology, FR, 2026-03-04), **EUR 40 000 000** [confirmed on appeal] `cases/west/18`
  - What: On withdrawal Criteo only stopped showing ads but kept the identifiers and used the data to improve its algorithms.
  - Why: Stopping ads is not erasure.
  - Do: A deletion or withdrawal must remove identifiers and exclude the data from model training, not just hide ads.
  - Conseil d'État, CE 482872 · Art. 7 and 17 GDPR · [source](https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2026-03-04/482872), read 2026-12-29
  - «mais ne supprimait pas de ses bases les identifiants individuels qu'elle leur avait précédemment attribués»
- Vinted, UAB (second-hand marketplace app, LT, 2024-07-02), **EUR 2 385 276** [unknown] `cases/east/88`
  - What: Users' erasure and access requests were mishandled and some accounts were silently 'shadow blocked'.
  - Why: It refused erasure because the user gave no ground, did not say what it would keep, hid the blocking and could not prove what it had done.
  - Do: Do not make users justify erasure, say what stays and why, and never restrict an account without telling the person.
  - Valstybinė duomenų apsaugos inspekcija · GDPR Art. 5(1)(a), 5(2), 6(1), 12(1), 12(4) · [source](https://www.edpb.europa.eu/news/lithuanian-sa-fine-of-eu-2-385-276-on-vinted-uab-company_en), read 2026-12-29
  - «processing of personal data with the intention that a person who allegedly violates the company’s platform’s principles of operation should leave the platform without being aware»
- Ambitious People Group (recruitment agency, NL, 2024-06-04), **EUR 6 000** [unknown] `cases/west/34`
  - What: Data of three people stayed in the database after they asked for deletion, and they were contacted again about vacancies.
  - Why: The right to erasure was not honoured.
  - Do: A deleted contact must disappear from search, outreach lists and imports, not only from the screen.
  - AP · Art. 17 GDPR · [source](https://www.autoriteitpersoonsgegevens.nl/actueel/boete-voor-recruitmentbedrijf-om-negeren-verwijderverzoeken), read 2026-12-29
  - «APG krijgt deze boete omdat het bedrijf de gegevens van 3 verschillende mensen niet had verwijderd nadat zij dat hadden gevraagd.»
- Towards Mars LTD (mobile game app, CY, 2023-10-09) [unknown] `cases/east/90`
  - What: A mobile game deleted an account on request but never told the user. The company received a warning to review how it handles rights requests.
  - Why: Doing what was asked is not enough; the person must be informed.
  - Do: Send a confirmation when you delete an account.
  - Office of the Commissioner for Personal Data Protection (Cyprus), 11.17.001.010.149 · GDPR Art. 12(3), 17 · [source](https://www.edpb.europa.eu/system/files/2024-01/cy_2023-10_decisionpublic.pdf), read 2026-12-29
  - «the Controller did not inform the complainant that his request was satisfied, in line with Article 12(3) GDPR»
