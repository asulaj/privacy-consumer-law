# cookies: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- European Commission (EU body drafting a voluntary cookie pledge, EU, 2023-12-13) `cases/eu/34`
  - Asked: Are the draft cookie pledge principles consistent with data protection law?
  - What: Asked for views on draft principles for a voluntary business pledge to simplify cookie and ad choices.
  - Why: Voluntary pledges cannot replace the law: consent needs an affirmative act, nothing may be stored before it, and withdrawal must be as easy as giving it.
  - Do: Block tags until consent, treat scrolling or browser settings as no consent, and put a one-step withdrawal control where users find it.
  - European Data Protection Board, OUT2023-0098 · Directive 2002/58 Art. 5(3); GDPR Art. 4(11) and 7 · [source](https://www.edpb.europa.eu/system/files/documents/2023-12/edpb_letter_out20230098_feedback_on_cookie_pledge_draft_principles_en.pdf), read 2026-12-29
  - «where consent is required, no access or storage of information in terminal equipment must take place before valid consent is obtained; and … withdrawing consent must be as easy as giving consent»
- Planet49 (online lottery, EU, 2019-10-01) `cases/eu/1`
  - Asked: Is consent to cookies valid when it is given through a pre-ticked box the user must untick?
  - What: Its lottery sign-up page had a box, already ticked, agreeing to advertising cookies that the user had to untick to refuse.
  - Why: A pre-ticked box is not consent, whether or not the cookie data is personal data. Users must also be told how long cookies last and whether third parties get access.
  - Do: Set no non-essential cookie or SDK identifier until the user actively switches it on; never preselect. Show lifetime and third-party access next to the choice.
  - Court of Justice of the EU, C-673/17 · Directive 2002/58 Art. 2(f) and 5(3); GDPR Art. 4(11) and 6(1)(a) · [source](https://publications.europa.eu/resource/cellar/3d6585b3-e42f-11e9-9c4e-01aa75ed71a1.0022.05/DOC_1), read 2026-12-29
  - «is not validly constituted if, in the form of cookies, the storage of information or access to information already stored in a website user’s terminal equipment is permitted by way of a pre-checked checkbox which the user must deselect»

## Done right

- Centralcar S.p.A. (company website, IT, 2025-06-04) [unknown] `cases/south/21`
  - What: The banner informed badly and could not be closed without cookies; the company moved to a properly set up banner and got only a warning.
  - Why: It had brought the site into line, though the past breach stood.
  - Do: Ship a banner whose close control installs no optional cookies; replacing a bad vendor banner quickly counts.
  - Garante per la protezione dei dati personali, doc. web 10152755 · GDPR arts 12, 13; cookie guidelines · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10152755), read 2026-12-29
  - «Centralcar S.p.A. informava di aver adeguato il proprio sito alla normativa vigente tramite adozione di un banner di diverso fornitore»
- a sole trader (website, IT, 2025-02-27) [unknown] `cases/south/20`
  - What: The banner had only an OK button and came back at each visit; the owner fixed the site during the proceeding and received a warning instead of a fine.
  - Why: The measures taken were judged adequate.
  - Do: Fix banner faults as soon as you hear from the authority and keep proof; give a real reject or close choice.
  - Garante per la protezione dei dati personali, doc. web 10118246 · GDPR art. 58(2)(b); Italian cookie guidelines · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10118246), read 2026-12-29
  - «reputate adeguate le misure adottate dal titolare per rimuovere le criticità evidenziate con l’atto di contestazione»

## Punished

- not named by the authority (online advertising, DE, 2026-12-17) [unknown] `cases/north/1`
  - What: A user sued a company that places cookies through other firms' websites. The Federal Court held that such a third party is bound by the consent rule, but set aside the judgment against it and sent the case back to establish who did what and whether it could reasonably have obtained consent.
  - Why: The rule addresses third-party providers too, not only the site operator. Whether this company is liable was still open.
  - Do: If your SDK or tag sets cookies on customers' sites, do not assume consent is only the site's problem: arrange how consent is obtained and passed to you before anything is stored.
  - Bundesgerichtshof, I ZR 5/26 · § 25 TDDDG · [source](https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2026/2026256.html), read 2026-12-29
  - «ein Unternehmen, das als Drittanbieter auf von anderen Unternehmen betriebenen Webseiten Cookies bereitstellt, unter bestimmten Voraussetzungen haftet»
- VIZIERO S.R.L (website owner, RO, 2026-06-26), **RON 5000** [unknown] `cases/east/45`
  - What: Its site set cookies that were not technically needed without proper information and prior consent.
  - Why: Anything stored on the device beyond what is strictly needed requires information first and consent first.
  - Do: Load analytics and advertising scripts only after the visitor accepts.
  - ANSPDCP · Law 506/2004 art. 4(5) · [source](https://www.dataprotection.ro/?page=Comunicat_Presa_26.06.2026&lang=ro), read 2026-12-29
  - «utiliza module cookie care nu erau necesare din punct de vedere tehnic»
- SIA DP Concept (furniture e-commerce, LV, 2026-03-30), **EUR 800** [unknown] `cases/east/70`
  - What: A cookie check found problems on a web shop; the company then ignored the authority's letters and was fined.
  - Why: It did not cooperate, filed no explanation and left the request unanswered.
  - Do: Answer a regulator's cookie letter and fix the banner; silence turns a warning into a fine.
  - Datu valsts inspekcija · GDPR Art. 58(1), 83(5)(e) · [source](https://www.dvi.gov.lv/lv/media/5116/download?attachment), read 2026-12-29
  - «SIA nesadarbojās ar Inspekciju, nesniedza Lietā savus paskaidrojumus»
- AMERICAN EXPRESS CARTE FRANCE (payment cards, FR, 2025-11-27), **EUR 1 500 000** [unknown] `cases/west/11`
  - What: Trackers were set before any choice or despite refusal, and were still read after consent was withdrawn.
  - Why: Refusal and withdrawal must stop both writing and reading.
  - Do: On refusal or withdrawal block the scripts and delete or ignore existing identifiers; verify with a network trace.
  - CNIL, SAN-2025-011 · Art. 82 loi Informatique et Libertés · [source](https://www.cnil.fr/fr/cookies-la-cnil-sanctionne-american-express-dune-amende-de-15-million-deuros), read 2026-12-29
  - «en déposant des traceurs sans disposer de ce consentement ou malgré leur refus de consentir, ou encore en continuant à lire les traceurs précédemment déposés malgré le retrait de leur consentement.»
- not named by the authority (sports and leisure centres, FR, 2025-10-16), **EUR 20 000** [unknown] `cases/west/15`
  - What: A company running sports and leisure centres was fined in the simplified procedure for security failures, missing information and cookie consent; an injunction was added.
  - Why: The published list gives only these three grounds.
  - Do: A sports centre's website and member system need the same basics: a privacy notice, working consent and secured accounts.
  - CNIL · GDPR and art. 82 loi Informatique et Libertés · [source](https://www.cnil.fr/fr/les-sanctions-prononcees-par-la-cnil), read 2026-12-29
  - «SOCIETE EXERCANT UNE ACTIVITE DE GESTION DE CENTRES DE SPORTS ET DE LOISIRS (procédure simplifiée) Défaut de sécurité des données Information des personnes Consentement des personnes (cookies)»
- INFINITE STYLES SERVICES CO. LIMITED (online fashion shop (SHEIN), FR, 2025-09-01), **EUR 150 000 000** [unknown] `cases/west/12`
  - What: Cookies were set before the visitor chose, banners were incomplete and the refuse all button did not work.
  - Why: Consent was neither respected nor informed.
  - Do: The reject button must really stop all non essential cookies; add an automated test for it.
  - CNIL · Art. 82 loi Informatique et Libertés · [source](https://www.cnil.fr/fr/cookies-deposes-sans-consentement-la-cnil-sanctionne-shein-dune-amende-de-150-millions-deuros), read 2026-12-29
  - «en déposant certains traceurs sans le consentement des internautes, en ne respectant pas leur choix et en ne les informant pas correctemen»
- AS Watson (drugstore website (Kruidvat), NL, 2025-06-12), **EUR 50 000** [reduced on appeal] `cases/west/35`
  - What: Visitors were tracked without consent: banner boxes were pre ticked and refusing took many steps; the data could reveal sensitive matters.
  - Why: Consent cannot be pre ticked, and refusing must be easy. The fine of EUR 600 000 was lowered on objection.
  - Do: Leave all non essential toggles off by default and put reject on the first screen.
  - AP · Art. 6 and 9 GDPR; Telecommunicatiewet · [source](https://www.autoriteitpersoonsgegevens.nl/documenten/besluit-op-bezwaar-as-watson-kruidvat), read 2026-12-29
  - «De AP heeft het bezwaar van AS Watson gegrond verklaard en de opgelegde boete verlaagd naar 50.000 euro.»
- not named by the authority (media website, AT, 2025-01-16) [confirmed on appeal] `cases/north/44`
  - What: The data protection authority ordered a website to add, on the first layer of its cookie banner, an equally visible way to close it without consenting. The lower court upheld the order and the highest administrative court rejected the further appeal.
  - Why: Refusing had to be as available as accepting.
  - Do: Put a reject or close-without-consent button on the first layer, with the same visual weight as accept.
  - Verwaltungsgerichtshof, Ra 2024/04/0424 · GDPR Art. 7; § 165 TKG · [source](https://ris.bka.gv.at/Dokumente/Vwgh/JWT_2024040424_20250116L00/JWT_2024040424_20250116L00.pdf), read 2026-12-29
  - «auf der ersten Ebene des Cookie-Banners zusätzlich zur Option ‚Akzeptieren‘ eine optisch gleichwertige Option vorhanden ist, um den Cookie-Banner ohne Abgabe einer Einwilligung schließen zu können.»
- SEAT S.A. (car maker website, ES, 2024-10-08), **EUR 12 000** [settled] `cases/south/31`
  - What: The AEPD charged that non-necessary cookies loaded before consent, rejecting did not remove them and consent could not be withdrawn; SEAT paid the reduced amount, ending the case.
  - Why: Breach of the cookie rule.
  - Do: Block all optional scripts until consent and make reject and withdraw actually delete.
  - AEPD, PS/00284/2024 · LSSI art. 22.2 · [source](https://www.aepd.es/documento/ps-00284-2024.pdf), read 2026-12-29
  - «la parte reclamada ha procedido al pago de la sanción en la cuantía de 12000 euros»
- NH HOTEL GROUP S.A. (hotels website, ES, 2024-03-22), **EUR 8 000** [settled] `cases/south/32`
  - What: The AEPD charged that optional cookies were set before consent and could not be refused one by one or withdrawn; NH paid the reduced amount, ending the case.
  - Why: Breach of the cookie rule.
  - Do: Offer granular choices and a permanent way to change them.
  - AEPD, PS/00490/2023 · LSSI art. 22.2 · [source](https://www.aepd.es/documento/ps-00490-2023.pdf), read 2026-12-29
  - «la parte reclamada ha procedido al pago de la sanción en la cuantía de 8000 euros»
