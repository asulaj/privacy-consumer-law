# People and their data: what the software must do

Generated from tools/software.json: do not edit.

## Know what you hold, and hold less

`data-map`

**Must**

- Every field has a purpose written down before it is collected, and only what that purpose needs is asked. `acts/eu-privacy/GDPR/5(1)`
- Every purpose has one legal basis: consent, contract, legal obligation, vital interest, public task or legitimate interest. `acts/eu-privacy/GDPR/6(1)`
- Using old data for something new needs a compatibility test or a new consent, and people are told before. `acts/eu-privacy/GDPR/6(4)`, `acts/eu-privacy/GDPR/13(3)`
- Keep a record of the processing, unless the exemption for smaller companies really covers you. `acts/eu-privacy/GDPR/30(1)`, `acts/eu-privacy/GDPR/30(5)-(current-text)`, `acts/eu-privacy/regulation-eu-2026-2835-amending/1(2)-new-GDPR-30(5)`
- Assess the impact before starting anything likely to be of high risk: large amounts of health data, systematic scoring or tracking, new technology on vulnerable people. `acts/eu-privacy/GDPR/35(1)`, `acts/eu-privacy/GDPR/35(3)`, `acts/eu-privacy/GDPR/35(7)`

**How we would build it**

- Write purpose, basis, retention and recipients next to each table in the schema, in a form a script can read. Generate the record from there: a hand-written one is false in a month.
- Refuse in review any new column about people without those four words.
- Three states for optional data: not asked, refused, given. An empty field does not tell them apart.

**Done when**

- A script lists every table with personal data and fails if one is missing from the record.
- For each field asked in a form, someone can point at the code that uses it.

**Seen too often**

- «Legitimate interest» for everything.
- Consent asked for what the contract needs: when the person withdraws it, the service falls.

The DPO asks: ROLE-1, ROLE-2, ROLE-3, ROLE-4, ROLE-5. National law: dpo, dpia-list.

## Tell people, at the right moment

`notice`

**Must**

- The notice is there when the data is collected, not after the form. `acts/eu-privacy/GDPR/13(1)`, `acts/eu-privacy/GDPR/13(2)`
- Plain words, easy to reach, readable by a child if children use the product. `acts/eu-privacy/GDPR/12(1)`
- Data that came from somebody else (an import, a coach, an employer, an address book): tell the person at the first contact and at the latest within a month. `acts/eu-privacy/GDPR/14(3)`
- The right to object is shown on its own, separate from the rest, at the first contact. `acts/eu-privacy/GDPR/21(4)`

**How we would build it**

- Give the notice a version and a date, keep every old version, and store which one each person was shown.
- Put one line next to the field that needs it («We use your phone only for…») and the link to the rest.
- Notify a new version inside the product when a purpose, a recipient or a right changes.

**Done when**

- From every form that collects data, the notice is one tap away before sending.
- Search the code for vendors: each one is in the notice, by name or category.

**Seen too often**

- A box «I accept the privacy policy». The notice informs: nobody has to accept it, and accepting it proves no consent.

The DPO asks: INFO-1, INFO-2, INFO-3, SHOP-18. National law: language.

## Ask for consent, and be able to prove it

`consent-ledger`

**Must**

- A clear act of the person: nothing ticked, switched on, assumed from silence or from scrolling. `acts/eu-privacy/GDPR/4(11)`, `acts/eu-privacy/GDPR-recitals/recital-32`, `acts/eu-privacy/EDPB-05-2020/para-86`
- One yes for each purpose, apart from the terms and from the other purposes. `acts/eu-privacy/GDPR/7(2)`, `acts/forms-signatures/EDPB-05-2020/para-60`
- Saying no costs nothing that does not depend on that data. `acts/eu-privacy/GDPR/7(4)`, `acts/eu-privacy/C-252-21/para-150`
- For health and other special data the yes is explicit: a sentence that says it, and an act that answers exactly that sentence. `acts/eu-privacy/GDPR/9(2)(a)`, `acts/eu-privacy/EDPB-05-2020/para-93`
- You can show who agreed, when, and to which words. `acts/eu-privacy/GDPR/7(1)`, `acts/forms-signatures/EDPB-05-2020/para-108`

**How we would build it**

- A table where rows are only added: person, purpose, version of the text, language, given or withdrawn, time, screen and app version. Never a true or false on the profile alone.
- The texts live in versions and are never edited. A new text is a new version.
- The current state is computed from the last row. Whoever sends or shares asks for that state in the same moment, not from a copied list.
- A code by email or SMS strengthens the proof of who agreed. It is not required for a simple consent, and it does not repair a bad question.

**Done when**

- For any person and any purpose, you can print the sentence they saw and the moment they said yes.
- A new account has every optional purpose off.
- Refuse everything: the product still does what the person pays for.

**Seen too often**

- `marketing_consent boolean default true`.
- One box for «terms, privacy and news».
- Asking again at every visit until the person gives in.

The DPO asks: CONS-1, CONS-2, CONS-3, CONS-5, CONS-11. National law: marketing, special-data.

## Take a consent back

`consent-withdraw`

**Must**

- Withdrawing is as easy as giving, in the same place, and people know it before they say yes. `acts/eu-privacy/GDPR/7(3)`, `acts/forms-signatures/EDPB-05-2020/para-114-115`
- The processing stops, and the data goes unless another basis, chosen from the start, covers it. `acts/eu-privacy/GDPR/17(1)`
- Whoever received the data is told. `acts/eu-privacy/GDPR/19`

**How we would build it**

- One screen with every consent, its text and its switch. The switch writes a new row in the ledger and puts the consequences in a queue: stop sending, tell vendors, delete.
- Jobs already in the queue check the consent again just before they act.

**Done when**

- Withdraw while a campaign is being sent: the person receives nothing more.
- Count the taps to give and to withdraw. They match.

**Seen too often**

- The switch changes colour and the vendor keeps its copy.

The DPO asks: CONS-4.

## Cookies, SDKs and everything you read on a device

`device-storage`

**Must**

- Before writing or reading anything on the device, ask, unless it is strictly necessary for what the person requested. Apps and pixels too, not only cookies. `acts/eu-privacy/ePrivacy/5(3)`, `acts/eu-privacy/ePrivacy/5(3)-second-sentence`, `acts/eu-privacy/EDPB-2-2023/section-3.1`
- It does not matter whether the information is personal data. `acts/eu-privacy/C-673-17/operative-part-2`
- Say what each one is for, how long it lasts and who else reads it. `acts/eu-privacy/C-673-17/operative-part-3`
- No wall that forces a yes. `acts/eu-privacy/EDPB-05-2020/para-39`

**How we would build it**

- One gate in the code: no analytics, advertising, replay or marketing package is imported or started before the gate says yes for its category. A tag manager that loads first has already failed.
- «Refuse» on the first screen, as visible as «accept». A link to change one's mind on every page.
- Load fonts, videos and maps from your own server, or after a tap.
- In an app, start SDKs by hand after the choice: many start alone at launch. The system prompt of the phone for tracking is a rule of the store and does not replace consent.

**Done when**

- Clean browser, no choice: the network panel shows only your own hosts and what is strictly necessary. `dpo/site.mjs` does this.
- After «refuse», open five pages: still nothing. After «accept» and then «refuse», it stops again.
- In the app, the same with a network proxy, at first launch.

**Seen too often**

- A banner that only informs.
- «Legitimate interest» switched on in the second layer of the banner.

The DPO asks: CONS-8, CONS-9. National law: cookies.

## Ages, children and parents

`age`

**Must**

- When consent is the basis of an online service offered to a child, below the national age (between 13 and 16) a parent says yes. `acts/eu-privacy/GDPR/8(1)`, `acts/eu-privacy/GDPR/8(1)-second-subparagraph`
- Make a reasonable effort to check that it is the parent, in proportion to the risk. `acts/eu-privacy/GDPR/8(2)`, `acts/forms-signatures/EDPB-05-2020/para-137-footnote-68`
- The age for data consent says nothing about who can sign a contract. That is national law, and it is nearly always 18. `acts/eu-privacy/GDPR/8(3)`
- Online platforms, unless micro or small, do not show minors adverts based on profiling. `acts/eu-platforms-ai-health/DSA/28(2)`, `acts/eu-platforms-ai-health/DSA/19(1)`

**How we would build it**

- Ask the date of birth or the year with an empty field, before anything else is collected. Never «I am over 16».
- A table country → age of consent, with the date it was checked. Use the country of the person, not of the server.
- Two different links to an adult: who consents for the data, who signs and pays. Often the same person, never the same record.
- The parent acts from their own address or device, sees what the child will share, and can see and stop it later.
- On the birthday that changes the rules, ask the young person again.

**Done when**

- One account for each age and country at the border: 13, 14, 15, 16, 17, 18.
- A child cannot reach the payment, and cannot go back and type another age.

**Seen too often**

- One age for the whole of Europe.
- A child's subscription signed with the child's tick. The family can undo it.

The DPO asks: CONS-7, KIDS-1, KIDS-3, KIDS-4. National law: consent-age, contract-capacity, minors-online.

## Health and other special data

`special-data`

**Must**

- It is forbidden unless one of the listed exceptions applies. For an app it is nearly always explicit consent. `acts/eu-privacy/GDPR/9(1)`, `acts/eu-privacy/GDPR/9(2)(a)`
- «Needed for the contract» is not one of the exceptions. `acts/forms-signatures/EDPB-05-2020/para-99`
- Data that reveals health indirectly counts too: an order, a note, a pattern. `acts/eu-privacy/C-21-23/operative-part-2`, `acts/eu-privacy/GDPR/4(15)`
- On a large scale it needs an impact assessment and, when it is at the heart of what you do, a data protection officer. `acts/eu-privacy/GDPR/35(3)`, `acts/eu-privacy/GDPR/37(1)(c)`
- Software meant to diagnose, treat or monitor a disease may be a medical device. What decides is what you say it is for. `acts/eu-platforms-ai-health/MDR/2(1)`, `acts/eu-platforms-ai-health/MDR/2(12)`

**How we would build it**

- Separate tables, separate permission, every read recorded with who and why.
- Off by default for everybody, staff included. The person decides who sees it, one by one, with an end date.
- Never in notifications, emails, logs, analytics events, crash reports, search indexes or prompts.
- Ask at the moment of use («Do you want to add an injury?»), not at sign-up.

**Done when**

- Sign in as each role: what is not shared does not come back from the API, not only from the screen.
- Search logs and vendor dashboards for a test injury with an unusual name.

**Seen too often**

- A free note field called «goals» full of diagnoses.
- A photo of a medical certificate kept forever, when its end date was enough.

The DPO asks: CONS-6, RISK-1, BIO-1, HEALTH-1. National law: special-data, dpia-list.

## Give people their data

`access-export`

**Must**

- Answer within a month of the request, free. Two more months only for complex cases, and saying so within the first. `acts/eu-privacy/GDPR/12(3)`, `acts/eu-privacy/GDPR/12(5)`
- Give the data, why it is used, who received it, how long it stays, where it came from. `acts/eu-privacy/GDPR/15(1)-(3)`
- What the person provided, handled on consent or contract, comes in a format another machine can read. `acts/eu-privacy/GDPR/20(1)`, `acts/eu-privacy/GDPR/20(2)`
- Do not reveal other people's data while doing it. `acts/eu-privacy/GDPR/15(4)`
- Do not ask for an identity document from somebody already signed in. `acts/eu-privacy/EDPB-01-2022/para-73`

**How we would build it**

- One function that walks the data map: a new table enters the export by itself, or the test fails.
- A request has a date, a due date, a state and somebody who answers. An alarm rings before the month ends.
- A download that expires, behind the login. Never an attachment with everything inside.

**Done when**

- Export an account that has used everything: each table of the data map is in the file or has a written reason.
- The names of the vendors are in the answer.

**Seen too often**

- Exporting the profile and forgetting messages, notes about the person, scores and logs.

The DPO asks: RIGHT-3.

## Correct, limit, object

`rectify-object`

**Must**

- Correct wrong data without delay. `acts/eu-privacy/GDPR/16`
- Freeze data while a dispute about it is open. `acts/eu-privacy/GDPR/18(1)-(2)`
- Stop marketing at once when a person objects. No reasons, no balancing. `acts/eu-privacy/GDPR/21(2)-(3)`
- For anything based on legitimate interest, stop unless you have compelling reasons for that person's case. `acts/eu-privacy/GDPR/21(1)`
- Tell those who received the data. `acts/eu-privacy/GDPR/19`

**How we would build it**

- A flag for each purpose, read by the code that processes. «Object to statistics» must turn off statistics.
- Frozen rows stay readable for the dispute and invisible to everything else.

**Done when**

- Object to marketing: the address stays only in the list of those who must not be contacted.

**Seen too often**

- Answering the email and changing nothing in the system.

The DPO asks: RIGHT-4.

## Delete, really

`erase`

**Must**

- Erase without undue delay when the data is no longer needed, consent is withdrawn, the person objects and is right, or the use was unlawful. `acts/eu-privacy/GDPR/17(1)`
- Keep only what a law obliges you to keep, or what a legal claim needs. Say which. `acts/eu-privacy/GDPR/17(3)`
- Tell every recipient, and whoever copied what you made public. `acts/eu-privacy/GDPR/19`, `acts/eu-privacy/GDPR/17(2)`

**How we would build it**

- Delete by the data map: tables, files, thumbnails, search index, caches, queues, logs, analytics, every vendor. Each one confirms, and what fails is tried again.
- Rows a law makes you keep (invoices) move apart, stripped of what the law does not ask for, with their own end date and no access from the product.
- Backups: do not open them to erase one person. Keep them for a short, stated time, and keep a list of deleted ids to apply again after a restore.
- Inside the app, not by email: the big app stores ask for it too.

**Done when**

- Create a person who has used everything, delete, then search every system for their id, email and an unusual word they wrote. Zero.
- Restore a backup: the person does not come back.

**Seen too often**

- `deleted_at` and nothing else.
- Replacing the name with «Deleted user» and keeping email, health data and photos.
- «For legal reasons», without the law.

The DPO asks: RIGHT-1, RIGHT-2. National law: deceased.

## Everything has an end date

`retention`

**Must**

- Keep data in a form that identifies people only as long as the purpose needs it. `acts/eu-privacy/GDPR/5(1)`
- Say the period, or how it is decided, in the notice. `acts/eu-privacy/GDPR/13(2)`

**How we would build it**

- One table of periods in the repository: data, purpose, event that starts the clock, length, law or reason, what happens at the end. The job reads it; nobody writes numbers in the code.
- A daily job that deletes, writes how many rows, and rings if it did not run or found nothing for too long.
- Accounts never used again: warn, wait, delete.

**Done when**

- Move the clock forward in a test: every category disappears on its day.
- Ask the database for the oldest row of each table. It is younger than its limit.

**Seen too often**

- A period in the notice that no code applies.

The DPO asks: KEEP-1.

## Only who must see, sees

`security`

**Must**

- Protection in proportion to the risk: encryption, pseudonyms, resilience, recovery, regular tests. `acts/eu-privacy/GDPR/32(1)`, `acts/eu-privacy/GDPR/32(2)`
- People who work for you touch data only on instruction. `acts/eu-privacy/GDPR/29`, `acts/eu-privacy/GDPR/32(4)`
- The most private setting is the default, and nothing becomes public without the person doing it. `acts/eu-privacy/GDPR/25(1)`, `acts/eu-privacy/GDPR/25(2)`
- A product with digital elements on the EU market reports exploited flaws and serious incidents since 11 September 2026. The other duties of the Cyber Resilience Act start on 11 December 2027. `acts/eu-platforms-ai-health/CRA/14(1)-(2)`, `acts/eu-platforms-ai-health/CRA/14(3)-(4)`, `acts/eu-platforms-ai-health/CRA/71(2)`

**How we would build it**

- Permission checked on the server, on the row, at every request. Never by hiding a button.
- Encryption on every hop. Secrets in a vault, changed when somebody leaves.
- Passwords in a slow hash made for passwords. A second factor for staff and administrators.
- Logs with ids, never with names, emails, tokens, health or bodies of requests.
- Test data is invented. A copy of production on a laptop is a breach that has not happened yet.
- Alarms for reading many people at once, exports and sign-ins from new places.

**Done when**

- Two accounts, two companies: change every id in every request. Nothing of the other comes back.
- Run the scanner on the repository and on the logs of one day.

**Seen too often**

- Protected screens over an open API.

The DPO asks: SAFE-1, SAFE-2, SAFE-3, SAFE-4, SAFE-6, SAFE-7.

## The night it goes wrong

`breach`

**Must**

- Tell the authority within 72 hours of knowing, unless a risk for people is unlikely. In stages, if not everything is known. `acts/eu-privacy/GDPR/33(1)`, `acts/eu-privacy/GDPR/33(3)-(4)`
- A processor tells the controller without undue delay. `acts/eu-privacy/GDPR/33(2)`
- If the risk is high, tell the people too, in plain words. `acts/eu-privacy/GDPR/34(1)`
- Write down every breach, also those you do not notify. `acts/eu-privacy/GDPR/33(5)`

**How we would build it**

- A page that opens in one click: who decides, who writes, the form of the authority, the texts ready, the numbers of vendors.
- A switch to cut access, tokens and keys at once, tried before it is needed.
- A query that tells, for a table and a period, which people and how many. Without it the 72 hours go in counting.
- Lost and altered data are breaches too, not only leaked data.

**Done when**

- Once a year, a pretend leak on a Friday evening, with a clock.

**Seen too often**

- Starting the clock when the lawyer answers.

The DPO asks: SAFE-5. National law: authorities, privacy-sanctions.

## Everyone else who touches the data

`vendors`

**Must**

- A binding contract with each processor: documented instructions, secrecy, security, sub-processors, help, deletion, audits. `acts/eu-privacy/GDPR/28(3)`, `acts/eu-privacy/GDPR/28(3)(a)`, `acts/eu-privacy/GDPR/28(3)(b)-(f)`, `acts/eu-privacy/GDPR/28(3)(g)-(h)`
- No sub-processor without your authorisation, and time to object to a new one. `acts/eu-privacy/GDPR/28(2)`, `acts/eu-privacy/GDPR/28(4)`
- Outside the EEA only with an adequacy decision, standard clauses or another tool of the law, and a real look at that country. `acts/eu-privacy/GDPR/44`, `acts/eu-privacy/GDPR/45(1)`, `acts/eu-privacy/GDPR/46(1)-(2)`, `acts/eu-privacy/C-311-18/operative-part-2`
- A vendor that uses the data for its own purposes is not a processor: it needs its own basis, and people must know. `acts/eu-privacy/GDPR/28(10)`

**How we would build it**

- A file in the repository: vendor, what it receives, why, where, contract with date, sub-processors page, who checks it. A test compares it with the packages and hosts in the code.
- Send ids and not names, the minimum and not the object. Put your own service between the app and the vendor.
- Remote support from outside the EEA is a transfer, even when the disk is in Frankfurt.

**Done when**

- Add a new vendor package: the build fails until the file has its line.

**Seen too often**

- «They are GDPR compliant», copied from their website.

The DPO asks: INFO-4, VEND-1, VEND-2, VEND-3, VEND-4.

## Scores and automatic decisions

`decisions`

**Must**

- No decision with legal or similarly serious effects by software alone, except for a contract, a law or explicit consent. `acts/eu-privacy/GDPR/22(1)`, `acts/eu-privacy/GDPR/22(2)-(3)`
- A score that others follow almost always is already a decision. `acts/eu-privacy/C-634-21/operative-part`
- Explain in plain words the procedure and the criteria really applied to that person. `acts/eu-privacy/C-203-22/operative-part-1`
- Not on children, and not on health data without explicit consent. `acts/eu-privacy/GDPR-recitals/recital-71`, `acts/eu-privacy/GDPR/22(4)`

**How we would build it**

- Store for each decision: inputs, version of the rule or model, result, who confirmed. Without it nobody can explain or correct.
- A person with the power, the time and the information to change the result. Measure how often they do.
- «Ask for a human» next to the result.

**Done when**

- Take a refused person and explain why in three sentences, from the stored data.

**Seen too often**

- A human who clicks «confirm» on 400 cases a day.

The DPO asks: RIGHT-5. National law: ai.

## Send promotions

`marketing`

**Must**

- Consent before email, SMS, automated calls and similar messages. `acts/eu-privacy/ePrivacy/13(1)`
- Exception: your own customers, their address taken during a sale, your own similar products, a way out offered then and in every message. `acts/eu-privacy/ePrivacy/13(2)`
- Say who writes, with a valid address to say stop. `acts/eu-privacy/ePrivacy/13(4)`

**How we would build it**

- Two separate roads in the code: service messages and promotions. A receipt with an offer inside is a promotion.
- The function that sends asks the ledger for each person, at that moment, for that channel.
- A way out with one tap, without login, that writes in the ledger and reaches every tool.
- A list of those who must not be contacted, kept as a hash, applied to imports.

**Done when**

- Unsubscribe, then import an old list with that address: nothing goes out.

**Seen too often**

- «All users» as a list.
- A push with a discount treated as a service message.

The DPO asks: CONS-10. National law: marketing.

## Your own staff and other people's

`staff`

**Must**

- Staff have the same rights as customers, and their consent is rarely free. `acts/forms-signatures/EDPB-05-2020/para-21`
- National law and collective agreements add rules on monitoring. Read them before counting, timing or locating anybody. `acts/eu-privacy/GDPR/88(1)-(2)`
- AI that recruits, assigns tasks on behaviour or judges performance is on the high-risk list. Those duties start on 2 December 2027. `acts/eu-ai-act/AIAct/Annex-III-point-4(a)`, `acts/eu-ai-act/AIAct/Annex-III-point-4(b)`, `acts/eu-ai-act/AIAct/113(c)`

**How we would build it**

- Statistics on classes, rooms and hours. Not on a named person, unless a lawful purpose needs it and that person was told.
- Access records exist for security and are read for security: write who may open them, and record who does.

**Done when**

- Search the product for every screen that ranks or times a worker.

**Seen too often**

- A dashboard «most punctual coaches», added because the data was there.

The DPO asks: STAFF-1. National law: employees.
