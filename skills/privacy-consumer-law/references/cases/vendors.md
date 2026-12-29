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

- French DPA (GDPR Processor certification for processors, EU, 2026-12-16) `cases/eu/44`
  - What: The French authority's criteria to certify companies acting as processors were submitted as a European seal.
  - Why: The Board approved them as a European Data Protection Seal for processors.
  - Do: As a SaaS or hosting vendor, consider this certification to show clients you handle their data as GDPR requires.
  - European Data Protection Board, EDPB news of 2026-12-16 (certification criteria) · GDPR Art. 42(5) · [source](https://www.edpb.europa.eu/news/edpb-adopts-opinion-on-processing-of-personal-data-about-criminal-offences-and-approves-french_en), read 2026-12-29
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
- NLdigital (IT sector association, NL, 2020-08-27) `cases/west/45`
  - What: The AP approved the sector's Data Pro Code for processors, later with an accredited monitoring body.
  - Why: It helps IT processors meet their GDPR duties and show clients their safeguards.
  - Do: Give each client a plain data processing statement describing what your software does and how it is protected.
  - AP · Art. 28 and 40 GDPR · [source](https://www.autoriteitpersoonsgegevens.nl/actueel/gedragscode-nldigital-goedgekeurd-door-ap), read 2026-12-29
  - «De Data Pro Code is de eerste gedragscode onder de AVG die de AP heeft goedgekeurd.»

## Punished

- BT Direct IFN SA (lender acting as processor for an insurer, RO, 2026-11-16), **EUR 3000** [unknown] `cases/east/41`
  - What: As processor it sent insurance documents to people other than those entitled to them.
  - Why: The processor itself answers for weak security, not only the controller who notified the breach.
  - Do: Match every outgoing document to the recipient's account automatically, and require the same from vendors.
  - ANSPDCP · Art. 32(1)(b) and (2) GDPR · [source](https://www.dataprotection.ro/?page=Comunicat_Presa_16_11_2026&lang=ro), read 2026-12-29
  - «a transmis documentația de asigurare către alte persoane decât destinatarii îndreptățiți»
- Comune di Piacenza and Engine Spa (traffic camera enforcement, IT, 2026-11-12), **EUR 10 000** [unknown] `cases/south/63`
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
- DPD Poland Ltd. (courier, PL, 2026-02-05), **EUR 2 728 232** [unknown] `cases/east/92`
  - What: Outside carriers handled parcel data without processing agreements, and authorisations were generated automatically after a knowledge test. Two fines totalling EUR 2 728 232.
  - Why: Processors need a contract, and an automatic certificate is not an authorisation from the controller.
  - Do: Sign processing terms with every subcontractor that sees customer data and grant access deliberately, by role.
  - Urząd Ochrony Danych Osobowych · GDPR Art. 28(3), 29, 32 · [source](https://www.edpb.europa.eu/news/polish-dpa-fines-courier-company-eur-2-728-232-for-gdpr-breach_en), read 2026-12-29
  - «Automatically generated authorisations, issued upon completion of a data protection knowledge test, could not be considered valid authorisations»
- Apitor (robot toy and companion app, US, 2025-09) [settled] `cases/us/13`
  - What: The government alleged a children's toy app included a third-party SDK that collected precise location on Android and could use it for advertising.
  - Why: The complaint alleged no notice to parents and no consent, although the SDK did the collecting. The proposed order has a 500 000 dollar penalty, suspended for inability to pay.
  - Do: Audit every SDK before adding it to a child-directed app: what it sends, where, and for what. Block it if you cannot get parental consent for it.
  - FTC · COPPA Rule · [source](https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-takes-action-against-robot-toy-maker-allowing-collection-childrens-data-without-parental-consent), read 2026-12-29
  - «Apitor integrated a third-party software development kit called JPush into its app that allowed JPush’s developer to collect location data»
- McDonald’s Polska (restaurant chain, PL, 2025-07-21), **PLN 16 932 657** [unknown] `cases/east/11`
  - What: A vendor managed staff work schedules; a file with names, ID numbers, passport numbers and shifts ended up in a public folder. The company had no risk analysis and never asked for admin access to the module.
  - Why: Handing work to a processor does not remove the controller's duty to assess the risk and check what the processor does; the processor was fined too.
  - Do: Keep access to the admin side of every vendor system that holds your people's data, and test that no export folder is publicly reachable.
  - UODO · Articles 5, 24, 25, 28, 32 GDPR (as described) · [source](https://uodo.gov.pl/en/553/1980), read 2026-12-29
  - «The controller did not have the powers to manage the resources and configuration of the IT system containing the employee graphics module.»
- Vodafone GmbH (telecom, DE, 2025-06-03), **EUR 15 000 000** `cases/north/35`
  - What: Fined because partner agencies selling contracts for it were not adequately checked; some of their employees committed fraud against customers.
  - Why: A controller must review and monitor its processors.
  - Do: Audit and monitor resellers and agencies that write customer data into your systems, and log who created each contract.
  - BfDI, Press release 6/2025 · GDPR Art. 28(1) · [source](https://www.bfdi.bund.de/SharedDocs/Pressemitteilungen/EN/2025/06_Geldbu%C3%9Fe-Vodafone.html), read 2026-12-29
  - «Vodafone GmbH had not adequately reviewed and monitored partner agencies working on its behalf.»
- Todd Snyder (clothing retailer, US-CA, 2025-05-06), **USD 345 178** [settled] `cases/us/55`
  - What: The agency alleged a third-party privacy portal was misconfigured, so opt-outs were not processed for 40 days, and that people had to verify identity and send more data than needed. The company settled.
  - Why: Using a consent management platform does not move responsibility to the vendor.
  - Do: Monitor your consent tool: an automated test that submits an opt-out and checks the tags stop, with an alert when it fails.
  - CalPrivacy (California Privacy Protection Agency) · CCPA · [source](https://cppa.ca.gov/announcements/2025/20250506.html), read 2026-12-29
  - «Failing to oversee and configure properly the technical infrastructure of its privacy portal, resulting in a failure to process consumer requests»
- not named by the authority (investment intermediary, CZ, 2025) [unknown] `cases/east/58`
  - What: It processed client data passed on by an estate agent without a legal ground, told clients little, and its processor contracts missed almost every required clause.
  - Why: Every processor contract must contain the items listed in Article 28(3), and data received from a partner needs its own ground and notice.
  - Do: Use one processor agreement template with every Article 28(3) item and do not import partner contact lists without a ground and a notice.
  - ÚOOÚ, UOOU-02489/22 · Art. 6(1), 13, 14 and 28(3) GDPR · [source](https://uoou.gov.cz/cinnost/ochrana-osobnich-udaju/ukoncene-kontroly/kontroly-za-rok-2025/kontrolni-cinnost-v-oblasti-ochrany-osobnich-udaju-2025/investicni-zprostredkovatel-uoou-0248922), read 2026-12-29
  - «nedoložila, že by tak činila na základě některého z právních důvodů»
- iHealth Solutions (Advantum Health) (health IT business associate, US, 2023), **USD 75 000** [settled] `cases/us/72`
  - What: A vendor left data on a server that was open to unauthorised access.
  - Why: Disclosure and no accurate risk analysis; business associates answer directly under HIPAA.
  - Do: Scan for storage and servers reachable without authentication, and do a written risk analysis before holding health data for clients.
  - HHS Office for Civil Rights · 45 CFR 164.502(a), 164.308(a)(1)(ii)(A) · [source](https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/ihealth-ra-cap/index.html), read 2026-12-29
  - «the electronic protected health information (ePHI) of 267 individuals was exfiltrated from an iHealth insecure server»
