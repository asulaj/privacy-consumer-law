# retention: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- not named by the authority (employer, SI, 2026-10-22) [unknown] `cases/east/29`
  - Asked: What must an employer do with the mailbox of an employee who leaves?
  - What: An employer asked how long and how it may keep former employees' email.
  - Why: The mailbox must be deactivated at the end of employment; work messages are handed over before, with the employee, who can remove private ones.
  - Do: Offboarding should disable the personal address and move work mail to a shared box before the last day, not keep the account open and read it.
  - Informacijski pooblaščenec, 07120-1/2026/450 · GDPR; ZVOP-2; secrecy of communications in the Constitution · [source](https://www.ip-rs.si/mnenja-zvop-2/hramba-elektronske-pošte-nekdanjih-zaposlenih-1792650609), read 2026-12-29
  - «Delodajalec mora ob prenehanju delovnega razmerja deaktivirati elektronski poštni predal bivšega delavca.»
- ILVA (furniture store chain, EU, 2025-02-13) `cases/eu/26`
  - Asked: Is a GDPR fine on a subsidiary calculated on its own turnover or the group's?
  - What: A subsidiary of a group was prosecuted for keeping the data of at least 350000 former customers too long, and the fine was calculated using group turnover.
  - Why: The fine ceiling and the economic capacity look at the whole corporate group, not only the subsidiary.
  - Do: Set automatic deletion for former customers; size the risk on the group's turnover, not on the small company's.
  - Court of Justice of the EU, C-383/23 · GDPR Art. 83(4)-(6); recital 150 · [source](https://publications.europa.eu/resource/cellar/525d3ba3-e9ec-11ef-b5e9-01aa75ed71a1.0006.05/DOC_1), read 2026-12-29
  - «the maximum amount of the fine is to be determined on the basis of a percentage of the undertaking’s total worldwide annual turnover in the preceding business year»
- not named by the authority (healthcare research, IE, 2025) [unknown] `cases/north/56`
  - Asked: Is it enough to answer an access request if the recording was already overwritten by routine?
  - What: A hospital could not give a study participant video that had been overwritten after two weeks, and had not told the person about that period. It was asked to be more transparent.
  - Why: Retention periods must be told to people when data is collected.
  - Do: State in the notice how long each recording type is kept, including short auto-overwrite cycles.
  - Data Protection Commission, Case Studies 2025, Case Study 9 · GDPR Art. 13, 15 · [source](https://www.dataprotection.ie/sites/default/files/uploads/2026-06/DPC-Case-Studies-Booklet-2025-Final.pdf), read 2026-12-29
  - «the hospital had not been transparent with the complainant in relation to the retention periods for the video or the audio file.»
- Resilience (cancer care app, FR, 2023) [unknown] `cases/west/27`
  - Asked: How long may a health data warehouse keep data?
  - What: Sandbox on a health data warehouse fed by a patient app.
  - Why: Pseudonymise at source and set retention per category, with alerts at expiry.
  - Do: Give each data category a retention period and an automatic alert or purge when it is exceeded.
  - CNIL · GDPR art. 5(1)(e) and 9 · [source](https://www.cnil.fr/sites/cnil/files/2023-07/bilan_bac_a_sable_sante_numerique.pdf), read 2026-12-29
  - «Dans le cas de Resilience, une durée de quinze ans a été retenue pour les données de santé. Il est également prévu de mettre en place des alertes automatisées en cas de dépassement de cette durée.»

## Done right

- not named by the authority (banking, IE, 2025) [unknown] `cases/north/58`
  - What: A bank could not supply statements of an account closed 20 years earlier because they had been deleted under its retention schedule. No infringement was found.
  - Why: Deleting on schedule complies with storage limitation; data that no longer exists need not be provided.
  - Do: Write a retention schedule, run it automatically and keep proof it ran.
  - Data Protection Commission, Case Studies 2025, Case Study 11 · GDPR Art. 5(1)(e) · [source](https://www.dataprotection.ie/sites/default/files/uploads/2026-06/DPC-Case-Studies-Booklet-2025-Final.pdf), read 2026-12-29
  - «the personal data requested had been erased by the bank in accordance with its record management policies and storage limitation principle»

## Punished

- not named by the authority (car dealer, DK, 2026-11-09) [unknown] `cases/north/5`
  - What: Seriously criticised after a hack: data on 25 000 to 30 000 people that should have been deleted still sat on an old server drive.
  - Why: Rules and automatic deletion existed, but nobody checked they worked.
  - Do: Monitor your deletion jobs and sweep old drives and backups that fall outside them.
  - Datatilsynet (Denmark), 2025-441-4624 · GDPR Art. 5(1)(e), 30, 32 · [source](https://www.datatilsynet.dk/afgoerelser/afgoerelser/2026/nov/autoforhandler-faar-alvorlig-kritik-for-manglende-sletning), read 2026-12-29
  - «virksomheden ikke havde sikret rettidig sletning af personoplysninger om mellem 25.000 og 30.000 personer.»
- Télémaque (telephone advice service, FR, 2026-10-16), **EUR 150 000** [confirmed on appeal] `cases/west/19`
  - What: Call recordings, including health matters, were kept six years, and sensitive data were processed without explicit consent.
  - Why: Six years is far above the recommended three and was not justified, especially for sensitive data.
  - Do: Set a documented retention period per data type, shorter for sensitive data, and delete automatically.
  - Conseil d'État, CE 499597 · Art. 5(1)(e) and 9 GDPR · [source](https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2026-10-16/499597), read 2026-12-29
  - «cette durée, qui s’écarte significativement de la durée de trois ans recommandée par la CNIL et s’applique notamment à des données sensibles, n’est pas justifiée»
- Verkkokauppa.com (online retail, FI, 2026-06-12), **EUR 792 639** [reduced on appeal] `cases/north/19`
  - What: The top court kept a fine, already reduced to this amount, for having no defined storage period for customer accounts; online purchases also required an account.
  - Why: Keeping accounts until the customer asks for deletion is not a storage period.
  - Do: Give every account an inactivity deadline and allow buying without one.
  - Supreme Administrative Court of Finland, KHO Verkkokauppa.com · GDPR Art. 5(1)(e), 25 · [source](https://www.tietosuoja.fi/en/news/news-archive/supreme-administrative-court-upholds-the-administrative-fine-imposed-on-verkkokauppa-com-for-data-protection-violations/), read 2026-12-29
  - «The company violated data protection provisions by failing to specify the storage periods for customer account data.»
- not named by the authority (large technology company, BE, 2026-05-12), **EUR 176 000** [unknown] `cases/west/63`
  - What: A former employee's mailbox was still active about half a year after she left and her access request was not respected.
  - Why: Keeping it about a month to hand over contacts is legitimate, a year is not; she and her contacts were not informed.
  - Do: Deactivate and delete mailboxes on departure with an autoreply pointing to a successor, and automate the deadline.
  - APD/GBA, 101/2026 · Art. 5, 6, 12-15 GDPR · [source](https://www.gegevensbeschermingsautoriteit.be/burger/de-geschillenkamer-legt-3-boetes-op), read 2026-12-29
  - «Het bedrijf heeft weliswaar een gerechtvaardigd belang om een mailbox nog een maand na het vertrek van een werknemer te behouden, maar niet langer dan een jaar»
- not named by the authority (real estate agency, HR, 2026-03-01), **EUR 100 000** [unknown] `cases/east/47`
  - What: It kept files of 11,887 clients long after the purpose ended, including copies of ID cards, passports and bank cards with no legal ground.
  - Why: Data must be kept only as long as needed, and copying documents needs a ground of its own.
  - Do: Set a retention period per record type and delete on a schedule; never store ID or bank card scans you do not need.
  - AZOP · Art. 5(1)(c), 5(1)(e), 6(1) and 32(4) GDPR · [source](https://azop.hr/a-real-estate-agency-fined-eur-100000-00/), read 2026-12-29
  - «the controller retained the personal data of 11,887 clients after the purpose of processing had expired»
- not named by the authority (company, IT, 2026-01-29), **EUR 40 000** [unknown] `cases/south/47`
  - What: A dismissed chief executive’s mailbox stayed open about two months, against the firm’s 30-day rule, with forwarding; his access request was ignored.
  - Why: Violated confidentiality of the account and the access right.
  - Do: Automate account disabling at exit and answer access requests; follow your own retention rule.
  - Garante per la protezione dei dati personali, Newsletter n. 542 · GDPR arts 5, 15 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10214064), read 2026-12-29
  - «ha inflitto una sanzione di 40mila euro a una società per violazione della segretezza dell’account email»
- ILVA A/S (furniture retail, DK, 2025-09-02), **DKK 1 500 000** [unknown] `cases/north/38`
  - What: Fined on appeal for not following the GDPR rules on how long personal data is stored; the lower court had imposed a much smaller fine.
  - Why: Data was kept without deletion in line with storage limitation; the fine level took account of the group.
  - Do: Set deletion deadlines in old systems too; fines are measured against group turnover.
  - Vestre Landsret, ILVA case · GDPR Art. 5(1)(e), 83 · [source](https://www.datatilsynet.dk/presse-og-nyheder/nyhedsarkiv/2025/sep/vestre-landsret-har-afsagt-dom-i-straffesagen-mod-ilva-a/s), read 2026-12-29
  - «ILVA A/S blev idømt en bøde på 1,5 mio. kr.»
- Amazon (voice assistant, US, 2023-05) [settled] `cases/us/22`
  - What: Children's voice recordings were kept indefinitely and parents' deletion requests did not remove everything.
  - Why: COPPA does not allow keeping children's data forever, not even to train algorithms, and deletion promises must be true.
  - Do: Give every data type a retention period, make deletion reach copies, transcripts and training sets, and delete inactive child accounts.
  - FTC · COPPA Rule; FTC Act §5 · [source](https://www.ftc.gov/news-events/news/press-releases/2023/05/ftc-doj-charge-amazon-violating-childrens-privacy-law-keeping-kids-alexa-voice-recordings-forever), read 2026-12-29
  - «Amazon prevented parents from exercising their deletion rights under the COPPA Rule, kept sensitive voice and geolocation data for years»
