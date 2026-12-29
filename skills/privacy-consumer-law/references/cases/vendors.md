# vendors: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- not named by the authority (company with an IT processor, SI, 2026-08-20) [unknown] `cases/east/33`
  - Asked: May a processor refuse to give the controller access to the controller's own database?
  - What: A company said its processor refused access to its database of personal data.
  - Why: A processor works for the controller and cannot resist lawful measures the controller asks for; controller supervision is part of the relationship.
  - Do: Put export, access and return of the whole database in every processor contract, and test an export before you need it.
  - Informacijski pooblaščenec, 07121-1/2026/840 · Art. 28 GDPR · [source](https://www.ip-rs.si/mnenja-zvop-2/zadrževanje-baze-osebnih-podatkov-s-strani-pogodbenega-obdelovalca-1790232011), read 2026-12-29
  - «Obdelovalec tako ne more oporekati določenim postopkom in ukrepom, ki jih od njega zahteva upravljavec»
- not named by the authority (controllers using cloud and other processors (request of the Danish authority), EU, 2024-10-07) `cases/eu/30`
  - Asked: Must a controller identify and verify the whole chain of sub-processors?
  - What: Asked how far a company must know and check its processors and their sub-processors.
  - Why: The controller should have the identity of every processor in the chain readily available, and must be able to show it verified their guarantees, more deeply where risk is higher.
  - Do: Keep a live register of all sub-processors with name, address and contact, and require vendors to update it before they add one.
  - European Data Protection Board, Opinion 22/2024 · GDPR Art. 24(1) and 28 · [source](https://www.edpb.europa.eu/system/files/2024-10/edpb_opinion_202422_relianceonprocessors-sub-processors_en.pdf), read 2026-12-29
  - «controllers should have the information on the identity (i.e. name, address, contact person) of all processors, sub-processors etc. readily available at all times»

## Done right

- French DPA (GDPR Processor certification for processors, EU, 2026-12-15) `cases/eu/44`
  - What: The French authority's criteria to certify companies acting as processors were submitted as a European seal.
  - Why: The Board approved them as a European Data Protection Seal for processors.
  - Do: As a SaaS or hosting vendor, consider this certification to show clients you handle their data as GDPR requires.
  - European Data Protection Board, Opinion 39/2026 · GDPR Art. 42(5) · [source](https://www.edpb.europa.eu/news/edpb-adopts-opinion-on-processing-of-personal-data-about-criminal-offences-and-approves-french_en), read 2026-12-29
  - «This certification helps organisations acting as processors across Europe demonstrate that personal data is handled responsibly, securely and in line with GDPR requirements»
- European Commission (EU institution using Microsoft 365, EU, 2025-07-11) `cases/eu/47`
  - What: After a 2024 decision finding breaches, the Commission and Microsoft changed contracts and technical measures.
  - Why: Data types and purposes were listed, processing limited to documented instructions, transfers limited to named countries and disclosure notices tightened; the case was closed.
  - Do: Copy this checklist into SaaS contracts: listed data and purposes, documented instructions only, named transfer destinations, notice of authority requests.
  - European Data Protection Supervisor, 2021-0518 · Regulation (EU) 2018/1725 · [source](https://www.edps.europa.eu/system/files/2025-07/2025-07-28_Press-Release_EDPS_Microsoft_EC_in_compliance_EN.pdf), read 2026-12-29
  - «The Commission has explicitly specified the types of personal data processed and the purposes of processing»
- EU Cloud CoC (code of conduct for cloud providers (SCOPE Europe), EU, 2021-05-20) `cases/eu/45`
  - What: An industry body submitted a code turning processor duties into concrete cloud requirements, with an accredited monitoring body.
  - Why: It was approved as the first transnational code; it covers IaaS, PaaS and SaaS and is reachable for small firms.
  - Do: Choose cloud vendors that adhere to an approved code, or adhere yourself; it does not by itself allow transfers outside the EEA.
  - Belgian Data Protection Authority, after EDPB Opinion 16/2021, Decision 05/2021 · GDPR Art. 28, 40 and 41 · [source](https://www.dataprotectionauthority.be/citizen/the-be-dpa-approves-its-first-european-code-of-conduct), read 2026-12-29
  - «The EU Cloud CoC concretizes requirements of Art. 28 GDPR (concerning the processor) – and other relevant related Articles of the GDPR – for practical implementation within the cloud market»
- NLdigital (IT sector association, NL, 2020-08-27) `cases/west/46`
  - What: The AP approved the sector's Data Pro Code for processors, later with an accredited monitoring body.
  - Why: It helps IT processors meet their GDPR duties and show clients their safeguards.
  - Do: Give each client a plain data processing statement describing what your software does and how it is protected.
  - AP · Art. 28 and 40 GDPR · [source](https://www.autoriteitpersoonsgegevens.nl/actueel/gedragscode-nldigital-goedgekeurd-door-ap), read 2026-12-29
  - «De Data Pro Code is de eerste gedragscode onder de AVG die de AP heeft goedgekeurd.»

## Punished

- Comune di Piacenza and Engine Spa (traffic camera enforcement, IT, 2026-11-12), **EUR 4 000** [unknown] `cases/south/63`
  - What: No sign near the cameras, no automatic deletion and a processing contract signed years late. EUR 10 000 and EUR 4 000.
  - Why: Missing notice, retention control and processor agreement.
  - Do: Sign the DPA before processing, put the notice where data are captured and automate deletion.
  - Garante per la protezione dei dati personali, provv. 819 and 820 · GDPR arts 5, 13, 28 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10324489), read 2026-12-29
  - «Il Garante ha sanzionato per 4mila euro anche Engine Spa»
- not named by the authority (debt recovery, IT, 2026-07-16), **EUR 50 000** [unknown] `cases/south/51`
  - What: Controller fined EUR 50 000 and its collection agency EUR 30 000 over calls to a number the debtor no longer used.
  - Why: The controller did not oversee the processor.
  - Do: Check the source and accuracy of contact data and audit the vendors who use it.
  - Garante per la protezione dei dati personali, Newsletter n. 549 · GDPR arts 5, 28 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10272004), read 2026-12-29
  - «30mila euro alla società incaricata del recupero del credito»
- Apitor (robot toy and companion app, US, 2025-09), **USD 500 000** [unknown] `cases/us/13`
  - What: A children's toy app included a third-party SDK that collected precise location on Android and could use it for advertising.
  - Why: The app maker is responsible for what the SDK collects: no notice to parents and no consent. The 500 000 dollar penalty was suspended for inability to pay.
  - Do: Audit every SDK before adding it to a child-directed app: what it sends, where, and for what. Block it if you cannot get parental consent for it.
  - FTC · COPPA Rule · [source](https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-takes-action-against-robot-toy-maker-allowing-collection-childrens-data-without-parental-consent), read 2026-12-29
  - «Apitor integrated a third-party software development kit called JPush into its app that allowed JPush’s developer to collect location data»
- McDonald’s Polska (restaurant chain, PL, 2025-07-21), **PLN 16 932 657** [unknown] `cases/east/11`
  - What: A vendor managed staff work schedules; a file with names, ID numbers, passport numbers and shifts ended up in a public folder. The company had no risk analysis and never asked for admin access to the module.
  - Why: Handing work to a processor does not remove the controller's duty to assess the risk and check what the processor does; the processor was fined too.
  - Do: Keep access to the admin side of every vendor system that holds your people's data, and test that no export folder is publicly reachable.
  - UODO · Articles 5, 24, 25, 28, 32 GDPR (as described) · [source](https://uodo.gov.pl/en/553/1980), read 2026-12-29
  - «The controller did not have the powers to manage the resources and configuration of the IT system containing the employee graphics module.»
