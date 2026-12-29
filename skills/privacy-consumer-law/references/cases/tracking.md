# tracking: real cases

Generated from the data files: do not edit.

## Done right

- not named by the authority (email marketing (general guidance), IT, 2026-10-08) [unknown] `cases/south/22`
  - What: The Garante's guidelines (to be applied by 29 October 2026) say email tracking pixels need prior consent, with exceptions for security, strictly technical needs and service messages.
  - Why: Pixels track recipients silently.
  - Do: Do not load open-tracking pixels in marketing email without a specific opt-in; keep transactional mail clean of them.
  - Garante per la protezione dei dati personali, Guidelines on tracking pixels, newsletter n. 553 · GDPR; ePrivacy (Codice privacy art. 122) · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10305399), read 2026-12-29
  - «Per i tracking pixel è quindi necessario acquisire preventivamente un consenso libero, specifico e informato»
- HHS, sued by hospital associations (health providers' websites, US, 2024-06-20) `cases/us/73`
  - What: A court struck down the part of HHS guidance saying an IP address plus a visit to a public page about a condition is already protected health information.
  - Why: That combination alone on an unauthenticated public page does not trigger HIPAA; the rest of the guidance on tracking technologies remains published.
  - Do: This is not a licence: keep trackers off logged-in and booking pages of health services, and remember FTC and state law still apply to public pages.
  - US District Court for the Northern District of Texas, 4:23-cv-1110 · HIPAA; Am. Hosp. Ass'n v. Becerra, No. 4:23-cv-1110 · [source](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/hipaa-online-tracking/index.html), read 2026-12-29
  - «the Court vacated the guidance to the extent it provides that HIPAA obligations are triggered in “circumstances where an online technology connects (1) an individual’s IP address with (2) a visit»

## Punished

- Federal Express (shipping, US-CA, 2026-11-10), **USD 2 975 000** [settled] `cases/us/48`
  - What: The agency alleged the company said it did not sell or share data while running behavioural ads; its board's decision says opt-out signals such as Global Privacy Control were not honoured and cookie controls and request form did not stop the trackers.
  - Why: An opt-out must really stop the sharing, and the agency alleged the statement that nothing was sold or shared was false. The agency says the law also covers business-to-business settings.
  - Do: Honour Global Privacy Control, wire every opt-out to the tags themselves, and test each quarter that trackers stop. List trackers before adding one.
  - CalPrivacy (California Privacy Protection Agency) · CCPA · [source](https://privacy.ca.gov/2026/11/federal-express-to-change-practices-and-pay-close-to-3-million-fine-over-ccpa-privacy-violations/), read 2026-12-29
  - «its webform for CCPA requests did not apply to online tracking technologies, and its cookie controls—which were supposed to address online tracking technologies—did not work properly»
- FNAC DARTY PARTICIPATIONS ET SERVICES and FNAC DIRECT (retail app, FR, 2026-10-22), **EUR 7 000 000** [unknown] `cases/west/1`
  - What: The mobile app used a tracker that collected browsing history to show product recommendations and train the algorithm, although users had not consented.
  - Why: Reading from or writing to the device for recommendations needs consent, also when done inside an app and through an API.
  - Do: Gate every recommendation and analytics SDK or API call behind the stored consent choice; test the app with consent refused.
  - CNIL, SAN-2026-015 · Art. 82 loi Informatique et Libertés · [source](https://www.cnil.fr/fr/sanction-cookies-app-fnac), read 2026-12-29
  - «La CNIL a constaté que les sociétés avaient recours à un traceur, dont les utilisateurs n’avaient pas consenti au dépôt, collectant notamment leur historique de navigation»
- Google (technology, IE, 2026-09-21), **EUR 403 000 000** [appeal pending] `cases/north/13`
  - What: Fined after an inquiry into how it processed location data.
  - Why: The findings concerned lawfulness, transparency and retention of location processing.
  - Do: Ask separately and clearly before keeping location history, say how long it lives and delete it on time.
  - Data Protection Commission, Inquiry into location data · GDPR: lawfulness, fairness, accountability, transparency and retention (articles not named in the press release) · [source](https://www.dataprotection.ie/en/news-media/latest-news/data-protection-commission-fines-google-eu403-million-following-inquiry-googles-processing-location), read 2026-12-29
  - «its transparency obligations in respect of all three features referred to above; and its retention of location data in Web & App Activity and Location History.»
- Yliopiston Apteekki (online pharmacy, FI, 2026-06-01) [reduced on appeal] `cases/north/34`
  - What: The online pharmacy broke the GDPR by using Google and Meta tracking services that received data on pharmacy shopping; the reprimand could stand. The court cancelled the EUR 1.1 million fine because it was unclear whether a university-owned body can be fined at all.
  - Why: The data protection breach was confirmed; the fine fell for a reason specific to public-law bodies in Finland.
  - Do: No third-party analytics on pages that reveal health; use tools you control or that receive no personal data.
  - Helsinki Administrative Court, 3839/2026 · GDPR Art. 25, 32 · [source](https://www.tuomioistuimet.fi/ajankohtaista/tiedotteet/helsingin-hallinto-oikeus-kumosi-yliopiston-apteekille-yleisen-tietosuoja-asetuksen-rikkomisesta-maaratyn-11-miljoonan-euron-hallinnollisen-seuraamusmaksun/), read 2026-12-29
  - «Yliopiston Apteekki oli toiminut vastoin yleistä tietosuoja-asetusta käyttäessään verkkoapteekissa Googlen ja Metan seurantapalveluita»
- not named by the authority (agricultural seed company, IT, 2026-01-29), **EUR 120 000** [unknown] `cases/south/46`
  - What: A car device scored the driving style of five employees and kept data 13 months; deletion ordered.
  - Why: Unlawful remote monitoring of workers.
  - Do: Do not tie driving or activity scoring to a named employee without a lawful basis and labour safeguards.
  - Garante per la protezione dei dati personali, Newsletter n. 542 · GDPR arts 5, 6, 88 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10214064), read 2026-12-29
  - «ha inflitto una sanzione di 120mila euro ad una società del settore della selezione e produzione di sementi agricole»
- Google (search, maps, browser, US-TX, 2025-10-31), **USD 1 375 000 000** [settled] `cases/us/81`
  - What: Claims over location tracking, activity in incognito mode and biometric identifiers.
  - Why: Texas alleged the tracking and collection were unlawful; the announcement reports a settlement, not a court finding.
  - Do: Make «off» and «private» mean off: no location or activity logging behind a setting that says otherwise.
  - Texas Attorney General · not named in the announcement · [source](https://www.texasattorneygeneral.gov/news/releases/attorney-general-ken-paxton-finalizes-historic-settlement-google-and-secures-1375-billion-big-tech), read 2026-12-29
  - «unlawfully tracking and collecting users’ private data regarding geolocation , incognito browsing activity , and biometric identifiers»
- Apoteket AB (pharmacy, SE, 2025-07-03), **SEK 37 000 000** [unknown] `cases/north/33`
  - What: Fined after turning on a new Meta Pixel sub-feature that sent more personal data to Meta than intended, including sensitive data.
  - Why: Security measures did not stop or detect the excess transfer.
  - Do: Review every new switch in a third-party pixel before enabling it, and monitor what actually leaves the page.
  - IMY, Apoteket decision · GDPR Art. 32 · [source](https://www.imy.se/en/news/administrative-fines-against-apoteket-and-apohem-for-transferring-personal-data-to-meta/), read 2026-12-29
  - «IMY) has decided to impose administrative fines of SEK 37 million on Apoteket AB and SEK 8 million on Apohem AB»
- Healthline Media (health information website, US-CA, 2025-07-01), **USD 1 550 000** [settled] `cases/us/59`
  - What: The Attorney General alleged trackers sent advertisers identifiers with article titles that suggested a diagnosis, and opting out did not stop all sharing. Healthline settled.
  - Why: Alleged: no working opt-out, missing contract terms and use of diagnosis-revealing titles beyond the purpose people expect; the settlement bans sending such titles.
  - Do: Never send page titles, URLs or event names that reveal a health condition to ad or analytics partners.
  - California Attorney General · CCPA; Unfair Competition Law · [source](https://oag.ca.gov/news/press-releases/attorney-general-bonta-announces-largest-ccpa-settlement-date-secures-155), read 2026-12-29
  - «Healthline shared data that could uniquely identify the consumer, in addition to the title of the article they were reading.»
- not named here (a haulage company) (haulage company, IT, 2025-01-16), **EUR 50 000** [unknown] `cases/south/67`
  - What: A geolocation system in a driver’s vehicle without prior notice or the labour-law procedure.
  - Why: Unlawful monitoring of an employee.
  - Do: Before turning on vehicle tracking, give the notice and complete the workplace procedure.
  - Garante per la protezione dei dati personali, doc. web 10112287 · GDPR arts 5, 13, 88; Codice privacy art. 114 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10112287), read 2026-12-29
  - «senza avergli preventivamente fornito l’informativa di cui all’art. 13 del Regolamento»
- Cerebral (mental health telehealth, US, 2024-04), **USD 7 000 000** [settled] `cases/us/30`
  - What: The FTC charged that a mental health service shared patient data for advertising while calling itself discreet, buried the disclosure in dense privacy policies and made cancelling hard. The company settled.
  - Why: The FTC alleged that a disclosure buried in a dense policy did not clearly tell people their sensitive data went to advertisers.
  - Do: Say on the screen where the data is collected who gets it and why; a privacy policy paragraph is not enough for health data.
  - FTC · FTC Act §5; Opioid Addiction Recovery Fraud Prevention Act · [source](https://www.ftc.gov/news-events/news/press-releases/2024/04/proposed-ftc-order-will-prohibit-telehealth-firm-cerebral-using-or-disclosing-sensitive-data), read 2026-12-29
  - «Cerebral failed to clearly disclose that it would be sharing consumers’ sensitive data with third parties for advertising and buried disclaimers»
- Easy Healthcare (Premom app) (fertility tracking app, US, 2023-05), **USD 100 000** [settled] `cases/us/27`
  - What: The FTC charged that a cycle-tracking app sent health and other data through third-party SDKs, including to companies in China, against its privacy policy. The company settled and also pays 100 000 dollars to Connecticut, DC and Oregon.
  - Why: The FTC alleged users had not consented and were not told, and that the unauthorised disclosure had to be notified under the Health Breach Notification Rule.
  - Do: In a health app, list what every analytics or attribution SDK receives, and send no event names or values that reveal health.
  - FTC, Easy Healthcare · FTC Act §5; Health Breach Notification Rule · [source](https://www.ftc.gov/news-events/news/press-releases/2023/05/ovulation-tracking-app-premom-will-be-barred-sharing-health-data-advertising-under-proposed-ftc), read 2026-12-29
  - «the developer of the fertility app Premom deceived users by sharing their sensitive personal information with third parties, including two China-based firms»
