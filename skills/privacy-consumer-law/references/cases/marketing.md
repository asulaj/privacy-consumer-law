# marketing: real cases

Generated from the data files: do not edit.

## Companies asked first: what the authority answered

- not named by the authority (loyalty programme, SI, 2026-12-24) [unknown] `cases/east/23`
  - Asked: Can a member stop all promotions, including app messages, and keep the loyalty membership, when the company says it cannot send only chosen offers?
  - What: A member of a loyalty programme asked to get only offers matching food preferences or to leave marketing altogether.
  - Why: The right to object covers email, in-app promotions and marketing profiling; the company must stop even if it cannot send selected offers, and tying membership to marketing consent is as a rule not allowed.
  - Do: Give marketing (email, push, in-app, profiling) its own off switch that leaves membership and service messages working.
  - Informacijski pooblaščenec, 07121-1/2026/1365 · Art. 21(2)-(3) and 7(4) GDPR; ZVOP-2 · [source](https://www.ip-rs.si/mnenja-zvop-2/ugovor-neposrednemu-trženju-v-programu-zvestobe-1798102928), read 2026-12-29
  - «Po ugovoru mora upravljavec obdelavo za ta namen ustaviti, tudi če nima možnosti izbirnega pošiljanja ponudb.»
- not named by the authority (digital services company, SI, 2026-11-09) [unknown] `cases/east/30`
  - Asked: May a company email dentists at publicly listed addresses about its services?
  - What: A company asked about contacting dentists using their published work emails.
  - Why: A named work address is personal data; publication does not make every later use allowed, and direct marketing must also follow the electronic communications act.
  - Do: Do not scrape published addresses into a campaign: record a legal basis and the electronic-marketing consent rule for each list.
  - Informacijski pooblaščenec, 07121-1/2026/1009 · GDPR; ZEKom-2 · [source](https://www.ip-rs.si/mnenja-zvop-2/uporaba-javno-objavljenih-e-naslovov-zobozdravnikov-za-obveščanje-o-storitvah-digitalne-gospodarske-družbe-1794296387), read 2026-12-29
  - «Javna objava elektronskega naslova sama po sebi še ne pomeni, da je njegova nadaljnja uporaba dopustna za katerikoli namen»
- juris (legal database, EU, 2024-04-11) `cases/eu/25`
  - Asked: Is a company liable when staff ignore a customer's objection to marketing?
  - What: A client objected to direct marketing but kept receiving advertising leaflets addressed to him.
  - Why: The company is not excused just by saying an employee failed to follow instructions; the client still has to show actual damage.
  - Do: Enforce objections in the system, with a suppression list checked by every campaign tool, instead of relying on staff to remember.
  - Court of Justice of the EU, C-741/21 · GDPR Art. 21, 29 and 82 · [source](https://publications.europa.eu/resource/cellar/bf026a15-f7e2-11ee-a251-01aa75ed71a1.0010.05/DOC_1), read 2026-12-29
  - «it is not sufficient for the controller, in order to be exempted from liability under paragraph 3 of that article, to claim that the damage in question was caused by the failure of a person acting under his or her authority»

## Done right

- SOLOCAL MARKETING SERVICES (direct marketing, FR, 2026-09-17) `cases/west/21`
  - What: The company set up checks of its partners' consent forms and the CNIL closed the injunction; the EUR 900 000 fine stayed.
  - Why: Buying leads requires being able to verify and prove the consent.
  - Do: Build a review of every lead source form, automated plus human, before importing contacts.
  - CNIL · GDPR art. 7 and CPCE · [source](https://www.cnil.fr/fr/cloture-injonction-solocal-marketing-services), read 2026-12-29
  - «la CNIL a clôturé l’injonction prononcée le 15 mai 2025 à l’encontre de la société SOLOCAL MARKETING SERVICES.»
- Inteligo Media (online legal news, EU, 2025-11-13) `cases/eu/21`
  - What: Creating a free account gave two extra articles and a daily e-mail newsletter summarising new law, linking to paid content.
  - Why: The address was obtained in the context of a sale, so the newsletter could be sent as marketing of similar services without separate GDPR consent, under the e-Privacy soft opt-in conditions.
  - Do: You may e-mail your own account holders about similar services if you gave a free, easy way to object at collection and in every message.
  - Court of Justice of the EU, C-654/23 · Directive 2002/58 Art. 13(1) and (2); GDPR Art. 95 · [source](https://publications.europa.eu/resource/cellar/efe59dec-c073-11f0-a612-01aa75ed71a1.0006.05/DOC_1), read 2026-12-29
  - «constitutes a use of electronic mail ‘for the purposes of direct marketing’ for ‘similar products or services’ within the meaning of that provision»
- TikTok (video social network, EU, 2022-06-21) `cases/eu/55`
  - What: TikTok added reporting of pushy ads and undisclosed branded content, a disclosure toggle, local-currency price for coins and 14-day withdrawal for coin purchases.
  - Why: Users, especially children, must be able to recognise advertising and understand what virtual coins cost.
  - Do: Label sponsored content with a built-in toggle and show real-money prices next to virtual currency.
  - Consumer Protection Cooperation network with the European Commission, IP/22/3823 · Unfair Commercial Practices, Consumer Rights and Unfair Contract Terms Directives · [source](https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_22_3823/IP_22_3823_EN.pdf), read 2026-12-29
  - «pop-up windows will provide the estimated price in local currencies. Consumers are allowed to withdraw within 14 days from the purchase»

## Punished

- Banco Bilbao Italia (bank app, IT, 2026-09-11), **EUR 5 500 000** [unknown] `cases/south/56`
  - What: In-app promotions kept appearing for 7 months after opt-out because two systems did not sync.
  - Why: The objection was not honoured.
  - Do: Make opt-out one source of truth read by every channel, and test the sync.
  - Garante per la protezione dei dati personali, Newsletter n. 551, doc. web 10291895 · GDPR arts 5, 7, 21 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10294220), read 2026-12-29
  - «Sanzionato Banco Bilbao Italia per 5,5 milioni di euro»
- not named by the authority (telecom company, LU, 2026-06-15), **EUR 19 000** [unknown] `cases/west/68`
  - What: Marketing kept arriving after repeated objections because of a technical fault, and replying STOP to SMS did not stop emails.
  - Why: An objection to direct marketing must stop it, on every channel.
  - Do: Store one suppression flag per person checked by every sending channel, and test it.
  - CNPD, 5FR/2026 · Art. 21(2) and (3) GDPR · [source](https://cnpd.public.lu/content/dam/cnpd/fr/decisions-fr/2026/dlibration-n5fr-2026.pdf), read 2026-12-29
  - «19.000 EUR (dix-neuf mille euros)»
- not named by the authority (fitness club, BE, 2026) [unknown] `cases/west/61`
  - What: A member ticked 'keep me informed of news by email' for the sports club and then got promotions for the owner's nightclub events.
  - Why: Consent for the club's news did not cover unrelated events, the purposes were not separated and the privacy notice did not cover members; order to comply within one month.
  - Do: Keep one unticked box per marketing purpose, so refusing one does not stop the others.
  - APD/GBA, 04/2026 · Art. 5(1)(b), 6, 12 and 13 GDPR · [source](https://www.gegevensbeschermingsautoriteit.be/publications/beslissing-ten-gronde-nr.-04-2026.pdf), read 2026-12-29
  - «dat deze e -mails dus niet vallen binnen de toestemming die de klager heeft»
- Shelby Rent Kft. (influencer company, HU, 2025-10-02), **HUF 1 300 000** `cases/east/20`
  - What: The influencer and his company promoted their own business services on TikTok and Instagram without marking the posts as advertising.
  - Why: Paid or self-promotional content must be clearly labelled, also when you advertise your own services.
  - Do: Give every sponsored or self-promotional post in your app an automatic, visible 'advertising' label that the author cannot remove.
  - GVH, VJ/14/2024 · Hungarian Unfair Commercial Practices Act · [source](https://www.gvh.hu/en/press_room/press_releases/press-releases-2025/prominent-influencer-collaborates-with-the-gvh-in-compliance-decision), read 2026-12-29
  - «disclosure remains mandatory even when influencers promote their own businesses, products, or services»
- Google (email and accounts, FR, 2025-09-01), **EUR 325 000 000** [unknown] `cases/west/13`
  - What: Ads shaped like emails appeared between Gmail messages without consent, and the account creation flow set cookies without valid consent.
  - Why: Ads that look like messages are direct marketing needing consent.
  - Do: Never insert ads that imitate messages or notifications without prior opt-in, and give equal weight to refusing cookies at signup.
  - CNIL · Art. L.34-5 CPCE and art. 82 loi Informatique et Libertés · [source](https://www.cnil.fr/fr/publicites-inserees-entre-les-courriels-et-cookies-la-cnil-sanctionne-google-dune-amende-de-325), read 2026-12-29
  - «pour avoir affiché des publicités entre les courriels des utilisateurs de Gmail sans leur accord, et pour avoir déposé des traceurs ( cookies ) lors de la création de comptes Google, sans consentement valide»
- Soleo, Powerfit and Zero Due Villa (02fitness gyms) (gym, IT, 2025-03-27), **EUR 6 000** [unknown] `cases/south/40`
  - What: Gyms sent promo SMS without consent, with no way to object and a privacy link that led to the home page; EUR 6 000 each.
  - Why: No consent, no objection route, no notice.
  - Do: Keep proof of opt-in per contact, put a working stop option in every message and check your policy link.
  - Garante per la protezione dei dati personali, reg. 174, doc. web 10140216 · GDPR arts 6, 7, 12, 13, 21; Codice art. 130 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10140216), read 2026-12-29
  - «numerosi sms promozionali, provenienti da palestre del circuito "02fitness", senza aver mai prestato il consenso e senza possibilità di opporsi»
- Energia Pulita (energy seller, IT, 2025-02-27), **EUR 300 000** [unknown] `cases/south/65`
  - What: Telemarketing through agencies to numbers on the opt-out register, with consent problems.
  - Why: Unlawful promotional calls.
  - Do: Screen against the opt-out register and check your agencies’ consent evidence yourself.
  - Garante per la protezione dei dati personali, doc. web 10114967 · GDPR arts 6, 7, 28; Codice art. 130 · [source](https://www.gpdp.it/home/docweb/-/docweb-display/docweb/10114967), read 2026-12-29
  - «debba applicarsi a Energia Pulita la sanzione amministrativa del pagamento di una somma di euro 300.000,00»
- Verkada (security cameras, US, 2024-08), **USD 2 950 000** [settled] `cases/us/34`
  - What: Sales e-mails had no unsubscribe link or postal address and opt-outs were not honoured; separately, weak security let a hacker see customers' cameras.
  - Why: CAN-SPAM requires an opt-out that works and a physical address in commercial e-mail.
  - Do: Every commercial e-mail, also B2B prospecting, carries a working unsubscribe and a postal address, and the opt-out is kept in one suppression list.
  - FTC · CAN-SPAM Act; FTC Act §5 · [source](https://www.ftc.gov/news-events/news/press-releases/2024/08/ftc-takes-action-against-security-camera-firm-verkada-over-charges-it-failed-secure-videos-other), read 2026-12-29
  - «flooding prospective customers with a barrage of commercial emails and failing to include the option to unsubscribe or opt-out»
- Accor (hotels, FR, 2022-08-03), **EUR 600 000** [unknown] `cases/eu/37`
  - What: Booking and account forms sent the group newsletter with the consent box pre-ticked, and it failed to honour objections and access requests in time.
  - Why: E-mail marketing needed prior consent; people's rights were not respected and data was not secured. The EDPB had required a more dissuasive GDPR fine.
  - Do: Leave marketing boxes empty, make unsubscribe work immediately, answer access requests within a month and never ask for ID copies by plain e-mail.
  - CNIL (France), after EDPB binding decision 01/2022, SAN-2022-017 · CPCE Art. L34-5; GDPR Art. 12, 13, 15, 21(2) and 32 · [source](https://www.edpb.europa.eu/system/files/2022-08/cnil_final_decision_redacted_20220819_en.pdf), read 2026-12-29
  - «€100,000 for the breach of the provisions of Article L. 34-5 of the CPCE and €500,000 for the Company's breaches of Articles 12.1, 12.3, 13, 15.1, 21.2 and 32»
