# breach: real cases

Generated from the data files: do not edit.

## Done right

- FTC (health and fitness apps, US, 2024) [unknown] `cases/us/91`
  - What: FTC guidance explains that for health apps that keep personal health records and are not covered by HIPAA, an unauthorised share is a breach, not only a hack.
  - Why: Sharing without authorisation is unauthorised access under the Rule.
  - Do: If your app is covered by the Rule, treat an SDK or pixel that sends health data without the person's authorisation as a notifiable breach, and inventory every outbound flow.
  - FTC staff guidance · Health Breach Notification Rule, 16 CFR Part 318 · [source](https://www.ftc.gov/business-guidance/resources/complying-ftcs-health-breach-notification-rule-0), read 2026-12-29
  - «Incidents of unauthorized access, including a company’s disclosure of covered information without a person’s authorization, triggers notification obligations under the Rule.»

## Punished

- HÔPITAL PRIVÉ DE LA LOIRE (private hospital, FR, 2026-09-03), **EUR 500 000** [unknown] `cases/west/4`
  - What: External doctors could log in without VPN or multi factor authentication, any account reached all patients and nothing detected the mass extraction of 524 867 patient records.
  - Why: Security was not adapted to health data.
  - Do: Require MFA for external users, scope each account to its own patients and alert on unusual bulk reads.
  - CNIL · Art. 32 GDPR · [source](https://www.cnil.fr/fr/sanction-hopital-prive-loire), read 2026-12-29
  - «pour ne pas avoir pris des mesures adaptées pour assurer la sécurité des données de ses patients et de certains de leurs proches.»
- Wind Tre Spa (telecom, IT, 2026-07-16), **EUR 1 715 600** [unknown] `cases/south/50`
  - What: Attackers posing as support staff got shop operators’ access and took data of over 365 000 customers, payment details for some.
  - Why: Weak credential management and system security.
  - Do: Use phishing-resistant multi-factor for partner and shop accounts and alert on bulk reads.
  - Garante per la protezione dei dati personali, provv. 14 May 2026, doc. web 10263796 · GDPR arts 5(1)(f), 32 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10272004), read 2026-12-29
  - «ha inflitto una sanzione di 1.715.600 euro a Wind Tre Spa»
- 23andMe (genetic testing, US-NY, 2026-07-14), **USD 18 000 000** [settled] `cases/us/79`
  - What: Credential-stuffing exposed data of 6.9 million customers; the company noticed months after data was public, denied it and blamed users. 43 attorneys general.
  - Why: The states found no password blocklist or required MFA, too little rate limiting and monitoring, and known vulnerabilities left unfixed.
  - Do: Treat reused passwords as your problem: blocklist and MFA, alerts on login spikes, and an incident plan that does not start with denial.
  - New York Attorney General · not named in the announcement · [source](https://ag.ny.gov/press-release/2026/attorney-general-james-secures-18-million-23andme-failing-protect-customers), read 2026-12-29
  - «The company first denied a breach and then, once it confirmed the breach, blamed costumers for how their accounts were set up»
- not named by the authority (housing community, PL, 2026-04-20), **PLN 5000** [unknown] `cases/east/17`
  - What: A property manager gave a resident's fee statement, with bank account and meter data, to a neighbour; the community did not report it because it was one person and 'ordinary' data.
  - Why: One affected person and no special data do not remove the duty to report within 72 hours when there is a risk.
  - Do: Give staff a one-click breach log with a 72-hour clock, and do not let them dismiss a breach just because it concerns one person.
  - UODO · Article 33 GDPR · [source](https://uodo.gov.pl/en/553/2244), read 2026-12-29
  - «failing to report the personal data breach without undue delay, no later than 72 hours after the breach was detected»
- FREE MOBILE and FREE (telecom, FR, 2026-01-13), **EUR 42 000 000** [unknown] `cases/west/8`
  - What: An attacker reached data of 24 million subscriber contracts; VPN authentication was weak and detection ineffective, the notice to people had shortcomings, and FREE MOBILE also kept former subscribers’ data too long.
  - Why: Security measures were not adapted to the risk.
  - Do: Protect remote access with strong authentication, monitor for abnormal access and purge old customer records.
  - CNIL · Art. 32, 34 and 5(1)(e) GDPR · [source](https://www.cnil.fr/fr/sanction-free-2026), read 2026-12-29
  - «compte tenu du caractère inadapté des mesures prises pour assurer la sécurité des données de leurs abonnés.»
- Gyncentrum (medical centre, PL, 2025-10), **PLN 40 000** [confirmed on appeal] `cases/east/12`
  - What: A refund confirmation for one patient, showing the name of a prenatal test, was emailed to another person; the centre decided not to report it or tell the patient.
  - Why: The message revealed health information, so there was a risk that had to be notified to the authority. The Warsaw Administrative Court dismissed the appeal in November 2026; the page does not say the judgment is final.
  - Do: Treat a misdirected email that reveals a health service as a notifiable breach by default; check the recipient by account, not by first name.
  - UODO · Articles 33 and 34 GDPR · [source](https://uodo.gov.pl/en/553/2346), read 2026-12-29
  - «The message contained: first name, last name, bank account number, and address. It also included the amount and the name of the test»
- Ordine degli Psicologi della Regione Lombardia (professional order, IT, 2025-05-30), **EUR 30 000** [unknown] `cases/south/44`
  - What: A ransomware attack reached personal data.
  - Why: Technical and organisational security measures were inadequate.
  - Do: Patch, segment and back up before the incident; notification does not excuse weak security.
  - Garante per la protezione dei dati personali, Newsletter n. 535 · GDPR arts 5(1)(f), 32 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10135126), read 2026-12-29
  - «Il Garante privacy ha sanzionato per 30mila euro l’Ordine degli Psicologi della Regione Lombardia»
