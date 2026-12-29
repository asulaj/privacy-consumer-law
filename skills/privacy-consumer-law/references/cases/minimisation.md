# minimisation: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- not named by the authority (online ticket platform, SI, 2026-07-30) [unknown] `cases/east/25`
  - Asked: May a platform require a photo of a child's ID card or passport to give the child discount?
  - What: A platform asked users to upload the child's whole identity document to get a children's discount.
  - Why: The controller must be able to show the collected scope is necessary, and ID copying also has its own national rules; the authority would not approve it in the abstract.
  - Do: Prove age with the least data: a date of birth or a one-time visual check, not a stored copy of an identity document.
  - Informacijski pooblaščenec, 07121-1/2026/756 · Art. 5(1)(c) GDPR; Slovenian identity document acts · [source](https://www.ip-rs.si/mnenja-zvop-2/obdelava-osebnih-podatkov-mladoletnikov-pri-spletnem-nakupu-1785477570), read 2026-12-29
  - «vključno z načelom najmanjšega obsega podatkov ter biti sposoben izkazati, da je obseg zbranih osebnih podatkov nujen»
- SNCF Connect (rail ticket sales, EU, 2025-01-09) `cases/eu/18`
  - Asked: Is collecting customers' title (Mr or Ms) necessary to sell a ticket?
  - What: Customers had to tick 'Mr' or 'Ms' to buy a train ticket online.
  - Why: A title used to personalise marketing is not necessary to perform the transport contract, and legitimate interest fails if people are not told or a risk of discrimination prevails.
  - Do: Do not make title or gender mandatory at checkout; make it optional or drop the field.
  - Court of Justice of the EU, C-394/23 · GDPR Art. 5(1)(c) and 6(1)(b) and (f) · [source](https://publications.europa.eu/resource/cellar/c3103eab-ce72-11ef-be2a-01aa75ed71a1.0005.05/DOC_1), read 2026-12-29
  - «does not appear to be either objectively indispensable or essential to enable the proper performance of a contract»
- not named by the authority (telecom and finance deliveries, ES, 2023) [unknown] `cases/south/11`
  - Asked: May delivery firms capture the image of the recipient’s ID document?
  - What: Asked about couriers capturing images of ID documents on delivery and onboarding, the Gabinete recalled EDPB guidance on copies of identity documents for verification.
  - Why: Copying an ID is a security risk and is inadequate unless strictly necessary and allowed by law.
  - Do: Check identity by looking or matching a few fields; store a copy of an ID only where a law needs it, with strong protection.
  - AEPD, Informe 0048/2023 · GDPR arts 5(1)(c), 12(2), 32 · [source](https://www.aepd.es/documento/2023-0048.pdf), read 2026-12-29
  - «crea un riesgo para la seguridad de los datos personales y puede dar lugar a un tratamiento no autorizado o ilícito, por lo que debe considerarse inadecuada»
- Daylindo (skills portfolio edtech, FR, 2023) [unknown] `cases/west/26`
  - Asked: How can a portfolio avoid collecting images of third parties?
  - What: Sandbox work on learners uploading evidence that could show other people.
  - Why: A preview and a warning reduce third party data.
  - Do: Show a preview before upload and a prompt that no other person may be visible.
  - CNIL · GDPR art. 25 · [source](https://www.cnil.fr/sites/cnil/files/2023-07/bilan_bac_a_sable_edtech.pdf), read 2026-12-29
  - «insérer un message « pop-up » rappelant qu’aucune tierce personne ne doit être visible»

## Done right

- not named by the authority (online exams and courses (FAQ), IT, 2026-04-15) [unknown] `cases/south/23`
  - What: The Garante explains that remote exams may be supervised with video platforms that do not collect location or biometrics.
  - Why: Only data needed for a regular exam may be collected, also when a third party sells the tool.
  - Do: Choose or build proctoring without geolocation, face templates or behaviour analysis, with a set retention time.
  - Garante per la protezione dei dati personali, Newsletter n. 546, FAQ · GDPR art. 5(1)(c) · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10239073), read 2026-12-29
  - «che non consentano la raccolta di dati non pertinenti come la posizione geografica o i dati biometrici dei candidati»

## Punished

- SOKRATES Private Primary School (private school, PL, 2026-11-18), **PLN 52 511** [unknown] `cases/east/14`
  - What: It had filmed pupils inside classrooms, recording around the clock, under a decision taken in 2007 and never reviewed.
  - Why: Safety can be reached with less intrusive means, so constant classroom filming of children had no legal basis.
  - Do: Do not put cameras in training or class rooms by default; write down the alternative you considered and review the decision every year.
  - UODO · Articles 5 and 6 GDPR · [source](https://uodo.gov.pl/en/553/2330), read 2026-12-29
  - «these concerns could also be addressed through alternative, less intrusive measures, without interfering with the privacy of children»
- Azienda Speciale per la Gestione degli Impianti Sportivi del Comune di Trento (ASIS) (swimming pool, IT, 2026-09-11), **EUR 8 000** [unknown] `cases/south/57`
  - What: Cameras recorded the locker area of a pool changing room to stop theft, kept 72 hours.
  - Why: Disproportionate intrusion into a place where people undress.
  - Do: Never put cameras in changing rooms; use lockers and staff checks against theft.
  - Garante per la protezione dei dati personali, provv. 619 · GDPR arts 5(1)(a), 5(1)(c), 5(1)(e) · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10294220), read 2026-12-29
  - «una sanzione di 8mila euro nei confronti dell’Azienda Speciale per la Gestione degli Impianti Sportivi del Comune di Trento (ASIS)»
- Blackbaud (software provider to nonprofits, US, 2024-02) [settled] `cases/us/33`
  - What: A software vendor kept old data, including former customers', used weak passwords, did not segment its network and did not notice a three-month intrusion.
  - Why: Keeping data that is not needed made the breach worse; the order requires deletion and a retention schedule.
  - Do: When a customer leaves, delete their data on a set date; encrypt, separate tenants and require MFA.
  - FTC · FTC Act §5 · [source](https://www.ftc.gov/news-events/news/press-releases/2024/02/ftc-order-will-require-blackbaud-delete-unnecessary-data-boost-safeguards-settle-charges-its-lax), read 2026-12-29
  - «Blackbaud held onto data far longer than was necessary for the purpose for which it was maintained, including information belonging to former customers»
