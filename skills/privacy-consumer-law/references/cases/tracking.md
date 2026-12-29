# tracking: real cases

Generated from the data files: do not edit.

## Done right

- not named by the authority (email marketing (general guidance), IT, 2026-10-08) [unknown] `cases/south/22`
  - What: New guidelines say email tracking pixels need prior consent, with exceptions for security, strictly technical and service messages.
  - Why: Pixels track recipients silently.
  - Do: Do not load open-tracking pixels in marketing email without a specific opt-in; keep transactional mail clean of them.
  - Garante per la protezione dei dati personali, Guidelines on tracking pixels, newsletter n. 553 · GDPR; ePrivacy (Codice privacy art. 122) · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10305399), read 2026-12-29
  - «Per i tracking pixel è quindi necessario acquisire preventivamente un consenso libero, specifico e informato»

## Punished

- FNAC DARTY PARTICIPATIONS ET SERVICES and FNAC DIRECT (retail app, FR, 2026-10-22), **EUR 7 000 000** [unknown] `cases/west/1`
  - What: The mobile app used a tracker that collected browsing history to show product recommendations and train the algorithm, although users had not consented.
  - Why: Reading from or writing to the device for recommendations needs consent, also when done inside an app and through an API.
  - Do: Gate every recommendation and analytics SDK or API call behind the stored consent choice; test the app with consent refused.
  - CNIL, SAN-2026-015 · Art. 82 loi Informatique et Libertés · [source](https://www.cnil.fr/fr/sanction-cookies-app-fnac), read 2026-12-29
  - «La CNIL a constaté que les sociétés avaient recours à un traceur, dont les utilisateurs n’avaient pas consenti au dépôt, collectant notamment leur historique de navigation»
- not named by the authority (agricultural seed company, IT, 2026-01-29), **EUR 120 000** [unknown] `cases/south/46`
  - What: A car device scored the driving style of five employees and kept data 13 months; deletion ordered.
  - Why: Unlawful remote monitoring of workers.
  - Do: Do not tie driving or activity scoring to a named employee without a lawful basis and labour safeguards.
  - Garante per la protezione dei dati personali, Newsletter n. 542 · GDPR arts 5, 6, 88 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10214064), read 2026-12-29
  - «ha inflitto una sanzione di 120mila euro ad una società del settore della selezione e produzione di sementi agricole»
- not named by the authority (haulage company, IT, 2025-01-16), **EUR 50 000** [unknown] `cases/south/67`
  - What: A geolocation system in a driver’s vehicle without prior notice or the labour-law procedure.
  - Why: Unlawful monitoring of an employee.
  - Do: Before turning on vehicle tracking, give the notice and complete the workplace procedure.
  - Garante per la protezione dei dati personali, doc. web 10112287 · GDPR arts 5, 13, 88; Statuto lavoratori art. 4 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10112287), read 2026-12-29
  - «senza avergli preventivamente fornito l’informativa di cui all’art. 13 del Regolamento»
- Cerebral (mental health telehealth, US, 2024-04) [settled] `cases/us/30`
  - What: A mental health service shared patient data for advertising while calling itself discreet, buried the disclosure in the privacy policy and made cancelling hard.
  - Why: A disclosure hidden in a dense policy is not notice for sensitive data.
  - Do: Say on the screen where the data is collected who gets it and why; a privacy policy paragraph is not enough for health data.
  - FTC · FTC Act §5; Opioid Addiction Recovery Fraud Prevention Act · [source](https://www.ftc.gov/news-events/news/press-releases/2024/04/proposed-ftc-order-will-prohibit-telehealth-firm-cerebral-using-or-disclosing-sensitive-data), read 2026-12-29
  - «Cerebral failed to clearly disclose that it would be sharing consumers’ sensitive data with third parties for advertising and buried disclaimers»
- Easy Healthcare (Premom app) (fertility tracking app, US, 2023-05) [settled] `cases/us/27`
  - What: A cycle-tracking app sent health data through third-party SDKs, including to companies abroad, against its privacy policy.
  - Why: Users did not consent and were not told; unauthorised disclosure had to be notified under the Health Breach Notification Rule.
  - Do: In a health app, list what every analytics or attribution SDK receives, and send no event names or values that reveal health.
  - FTC, Easy Healthcare · FTC Act §5; Health Breach Notification Rule · [source](https://www.ftc.gov/news-events/news/press-releases/2023/05/ovulation-tracking-app-premom-will-be-barred-sharing-health-data-advertising-under-proposed-ftc), read 2026-12-29
  - «the developer of the fertility app Premom deceived users by sharing their sensitive personal information with third parties, including two China-based firms»
