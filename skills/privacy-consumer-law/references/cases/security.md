# security: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- CCIA Europe (tech industry association, EU, 2025-09-17) `cases/eu/36`
  - Asked: Should the fine calculation guidelines be revised after the ILVA judgment?
  - What: Asked for a revision of the fine calculation guidelines after the Court's ILVA ruling.
  - Why: The Board found its guidelines consistent with the ruling: turnover of the group counts, as one element next to the nature and seriousness of the breach.
  - Do: Assume fine exposure is measured on group turnover and reduced or raised by how serious the failure is.
  - European Data Protection Board, letter to CCIA Europe · GDPR Art. 83; Guidelines 04/2022 · [source](https://www.edpb.europa.eu/system/files/documents/2025-09/edpb_letter_20250917_replycciaedpbguidelinesfines_en.pdf), read 2026-12-29
  - «align with this ruling, and that no change is needed at this stage»
- European Payments Council (payments industry body, EU, 2023-11-30) `cases/eu/32`
  - Asked: May payment providers share personal data about fraud and threats in a common platform?
  - What: Asked for advice on sharing personal data in a platform of threat and fraud intelligence about payments.
  - Why: Fraud prevention can be a legitimate interest, assessed case by case, but sharing fraud data must be strictly limited and rest on a clear and specific legal framework.
  - Do: Do not pool customers' fraud flags with other companies without a specific legal provision; keep what you share minimal.
  - European Data Protection Board, OUT2023-0087 · GDPR Art. 6; PSD2 Guidelines 06/2020 · [source](https://www.edpb.europa.eu/system/files/documents/2023-12/edpb_letter_out2023-0087_psd2_en.pdf), read 2026-12-29
  - «the sharing of such personal data pertaining to fraud must be strictly limited and be provided by a clear and specific legal framework»
- Österreichische Post (address broker, EU, 2023-05-04) `cases/eu/24`
  - Asked: Does a GDPR infringement alone entitle a person to damages, and can a seriousness threshold apply?
  - What: It inferred people's political affinities by algorithm without consent; one person claimed damages for the upset.
  - Why: A breach of the GDPR alone does not give compensation: damage must be shown, but no minimum seriousness may be required.
  - Do: Do not infer political or other sensitive traits; even small emotional harm can be claimed once proven.
  - Court of Justice of the EU, C-300/21 · GDPR Art. 82(1) · [source](https://publications.europa.eu/resource/cellar/b3fcbc6d-ea58-11ed-a05c-01aa75ed71a1.0006.05/DOC_1), read 2026-12-29
  - «the mere infringement of the provisions of that regulation is not sufficient to confer a right to compensation»
- not named by the authority (bank and payment associations, EU, 2022-05-12) `cases/eu/35`
  - Asked: Will the Board revise its guidelines on PSD2 and the GDPR after industry concerns?
  - What: Banking and payment associations asked the Board to revise its guidelines on PSD2 and the GDPR.
  - Why: It declined to revise them and pointed the sector to national authorities and to a GDPR code of conduct for legal certainty.
  - Do: For sector-specific certainty, consider drafting an Art. 40 code of conduct instead of waiting for the guidance to change.
  - European Data Protection Board, OUT2022-0031 · GDPR Art. 40 and 70(1); Guidelines 06/2020 · [source](https://www.edpb.europa.eu/system/files/documents/2022-05/edpb_letter_out2022-0031_psd2guidelines_en.pdf), read 2026-12-29
  - «the EDPB considers it is not necessary to revise these Guidelines for the moment»

## Done right

- FRANCE TRAVAIL (public employment service, FR, 2026-09-23) `cases/west/22`
  - What: Within the deadline it strengthened the password policy, added multi factor authentication, supervised logs and limited advisers' access to what they need.
  - Why: Compliance closed the injunction without penalty payments.
  - Do: Use this as a minimum list: lockout, MFA for staff, watched logs and least privilege.
  - CNIL · Art. 32 GDPR · [source](https://www.cnil.fr/fr/cloture-injonction-france-travail), read 2026-12-29
  - «la CNIL a clos l’injonction prononcée le 22 janvier 2026 à l’encontre de FRANCE TRAVAIL, sans liquider l’astreinte prévue compte tenu de sa mise en conformité.»
- Europrivacy (GDPR certification scheme, EU, 2026-04-15) `cases/eu/43`
  - What: A scheme with updated certification criteria was submitted for use in all Member States.
  - Why: The Board found the criteria consistent with the GDPR and approved them as a European Data Protection Seal.
  - Do: If customers ask for proof of GDPR compliance, a certification under an approved seal is recognised evidence, not a guarantee.
  - European Data Protection Board, Opinion 14/2026 · GDPR Art. 42(5) and 70(1)(o) · [source](https://www.edpb.europa.eu/system/files/2026-05/edpb_opinion_202614_europrivacy_en.pdf), read 2026-12-29
  - «the EDPB considers that the Europrivacy certification criteria are consistent with the GDPR and approves them»

## Punished

- ALAB Laboratoria (medical laboratory chain, PL, 2026-12-10), **PLN 29 994 426** [unknown] `cases/east/10`
  - What: A ransomware attack encrypted and leaked health data of more than 200,000 people; the company had ignored critical weaknesses found by its own audits and first handed over only selected audit reports.
  - Why: Ignoring known critical vulnerabilities and not doing a thorough risk assessment breaks the duty to secure data.
  - Do: Track every audit or pentest finding to closure with an owner and date, and keep the risk assessment current for the systems that hold health data.
  - UODO · Articles 24, 25, 32 GDPR (as described) · [source](https://uodo.gov.pl/en/553/2349), read 2026-12-29
  - «despite processing the personal data of hundreds of thousands of patients, had failed to conduct a thorough risk assessment and had disregarded identified threats»
- Mazovian Voluntary Labour Corps (public employment body, PL, 2026-11-13), **PLN 15 000** [confirmed on appeal] `cases/east/13`
  - What: A manager's laptop with personal data, not encrypted although its own risk document recommended it, was stolen from a car.
  - Why: The fine was for the weak risk assessment and missing safeguards, not for the theft itself; two levels of courts upheld it.
  - Do: Encrypt every laptop and phone that holds personal data, and date your risk assessment and act on what it recommends.
  - UODO · Articles 5, 24, 25, 32 GDPR · [source](https://uodo.gov.pl/en/553/2328), read 2026-12-29
  - «The President of the Personal Data Protection Office does not impose administrative fines merely because a data leak has occurred.»
- not named by the authority (company with customer accounts, FR, 2026-11), **EUR 5 000 000** [unknown] `cases/west/2`
  - What: Customer account passwords were kept in clear text, and contact form data was kept for more than 10 years.
  - Why: Basic security and retention limits were not respected.
  - Do: Store only salted slow hashes of passwords and security answers, and delete contact form data on a short, automated schedule.
  - CNIL · Art. 5(1)(e) and 32 GDPR · [source](https://www.cnil.fr/fr/conservation-des-mots-de-passe-sanction-5-millions-deuros), read 2026-12-29
  - «En novembre 2026, la CNIL a infligé une sanction de 5 millions d’euros à une société en raison de l’insuffisance des mesures prises pour assurer la sécurité des données de ses clients et d’une durée excessive de conservation»
- Centro Radiologico Madonna della Bruna and MedStore Srl (medical reports online, IT, 2026-10-07), **EUR 16 000** [unknown] `cases/south/61`
  - What: Changing a number at the end of a report URL showed other patients’ reports; auto-delete failed. EUR 16 000 and EUR 12 000.
  - Why: Missing authorisation check and unchecked deletion job.
  - Do: Check ownership on every record request, use unguessable ids and monitor your deletion job.
  - Garante per la protezione dei dati personali, provv. 764 and 754 · GDPR arts 5(1)(f), 9, 25, 28, 32 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10319176), read 2026-12-29
  - «rispettivamente per 16mila (provvedimento n. 764 del 7 ottobre 2026) e 12mila euro»
- not named by the authority (tax advisory firm, PL, 2026-07-06), **PLN 11 594** [unknown] `cases/east/16`
  - What: An outsider took over an employee mailbox holding data of clients, staff and children; the firm had no logs and could not tell whether data was taken.
  - Why: A breach is unauthorised access even without proof of copying, and a controller without safeguards or logs cannot show the data is safe.
  - Do: Turn on two-factor authentication and access logs for every mailbox and admin account that holds customer data.
  - UODO · Articles 24, 25, 32 GDPR · [source](https://uodo.gov.pl/en/553/2225), read 2026-12-29
  - «The lack of evidence of obtaining personal data by an unauthorised entity does not mean the personal data breach has not occurred.»
- The European House – Ambrosetti (consulting and events, IT, 2026-05-21), **EUR 85 000** [unknown] `cases/south/54`
  - What: Some passwords stored in clear or weakly, unused credentials kept, and people told about the breach about two months late.
  - Why: Weak storage and late notice.
  - Do: Hash passwords with a current algorithm, delete dead credentials and tell affected people promptly.
  - Garante per la protezione dei dati personali, Newsletter n. 547 · GDPR arts 5, 32, 34 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10252530), read 2026-12-29
  - «conservava una parte delle password in chiaro»
- HAN University of Applied Sciences (university, NL, 2025-12-17), **EUR 175 000** `cases/west/32`
  - What: A hacker used a web form to reach web and database servers and data of students and staff.
  - Why: Security was insufficient, including unrestricted account rights.
  - Do: Parameterise queries, give the web application a database account with minimal rights and test public forms.
  - AP · Art. 32 GDPR · [source](https://www.autoriteitpersoonsgegevens.nl/actueel/han-krijgt-boete-van-175000-euro-voor-onvoldoende-beveiliging-van-persoonsgegevens), read 2026-12-29
  - «De HAN zal geen bezwaar aantekenen tegen de boete.»
- Illuminate Education (education software, US, 2025-12) `cases/us/9`
  - What: An education vendor left a former employee's credentials active; an attacker used them to reach data of over 10 million students. A vendor had warned about weaknesses two years earlier.
  - Why: Security promises in the website and contracts were not matched by access controls, detection or patching; the order also requires deleting data no longer needed.
  - Do: Revoke every credential the day someone leaves, review access regularly, fix reported vulnerabilities, and delete data you no longer need.
  - FTC · FTC Act §5 · [source](https://www.ftc.gov/news-events/news/press-releases/2025/12/ftc-takes-action-against-education-technology-provider-failing-secure-students-personal-data), read 2026-12-29
  - «a hacker used the credentials of a former employee—who had departed Illuminate three and a half years prior—to breach Illuminate’s databases»
- Illusory Systems (crypto software, US, 2025-12) [unknown] `cases/us/10`
  - What: The company advertised «security-first», released poorly tested code and could not react in time; attackers took 186 million dollars.
  - Why: Releasing untested code and having no process to receive vulnerability reports or handle incidents is not reasonable security.
  - Do: Test security-relevant changes before release, publish a way to report vulnerabilities and keep an incident plan. Claim nothing about security you do not do.
  - FTC · FTC Act §5 · [source](https://www.ftc.gov/news-events/news/press-releases/2025/12/ftc-will-require-illusory-systems-return-money-stolen-hackers-implement-information-security-program), read 2026-12-29
  - «Nomad introduced inadequately tested code that included a significant vulnerability.»
- GoDaddy (web hosting, US, 2025-05) `cases/us/19`
  - What: A host advertising «award-winning security» lacked MFA, monitoring and secured connections, and suffered several breaches.
  - Why: Security claims were false and the basic tools were missing; the order requires a security programme and independent assessments.
  - Do: Turn on MFA for every administrative access, log and monitor, encrypt connections, and only then describe your security.
  - FTC · FTC Act §5 · [source](https://www.ftc.gov/news-events/news/press-releases/2025/05/ftc-finalizes-order-godaddy-over-data-security-failures), read 2026-12-29
  - «it failed to use multi-factor authentication, monitor for security threats, and secure connections to its consumer data»
- COLEGIO VIRGEN DE EUROPA, S.L. (school, ES, 2025), **EUR 24 000** [settled] `cases/south/30`
  - What: A teacher secretly recorded children; the school’s measures to control images were not enough; it paid the reduced amount.
  - Why: Security of images of minors was inadequate.
  - Do: Control which devices can capture or keep children’s images and log access; a signed consent form does not protect them.
  - AEPD, PS/00070/2025 · GDPR art. 32 · [source](https://www.aepd.es/documento/ps-00070-2025.pdf), read 2026-12-29
  - «el COLEGIO ha procedido al pago de la sanción en la cuantía de 24.000,00 euros haciendo uso de las dos reducciones»
