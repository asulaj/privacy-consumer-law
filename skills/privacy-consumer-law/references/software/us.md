# People in the United States: what the software must do

Generated from tools/software.json: do not edit.

## Do not sell, do not share, and the browser that says it for them

`us-choices`

**Must**

- There is no single federal privacy law. The federal rule is: what you say must be true, and you may not harm people unfairly. [ftc-act 15 U.S.C. 45(a)(1)](../acts/us-federal.md#ftc-act-15-u-s-c-45-a-1), [ftc-act 15 U.S.C. 45(n)](../acts/us-federal.md#ftc-act-15-u-s-c-45-n)
- About twenty states add their own rights, each with its own thresholds: see, correct, delete, and say no to the sale of data and to adverts based on tracking. Read the page of each state where you have people. [california-consumer-privacy-act Civ. Code 1798.140(d)](../us/ca.md#california-consumer-privacy-act-civ-code-1798-140-d), [colorado-privacy-act-c-r-s-6-1 6-1-1306(1)](../us/co.md#colorado-privacy-act-c-r-s-6-1-6-1-1306-1), [connecticut-data-privacy-act 42-516 (as amended by P.A. 25-113)](../us/ct.md#connecticut-data-privacy-act-42-516-as-amended-by-p-a-25-113), [texas-data-privacy-and-security 541.051(b)](../us/tx.md#texas-data-privacy-and-security-541-051-b)
- In California, Colorado, Connecticut and other states the signal of the browser (Global Privacy Control) counts as that no. [ccpa-regulations-11-ccr 11 CCR 7025(b)-(c)](../us/ca.md#ccpa-regulations-11-ccr-11-ccr-7025-b-c), [colorado-privacy-act-c-r-s-6-1 6-1-1306(1)(a)(IV)](../us/co.md#colorado-privacy-act-c-r-s-6-1-6-1-1306-1-a-iv), [connecticut-data-privacy-act 42-520(c)(1)(A)(ii)](../us/ct.md#connecticut-data-privacy-act-42-520-c-1-a-ii)
- In California a company that sells or shares data also shows the link «Do Not Sell or Share My Personal Information». Passing data for adverts based on tracking is sharing, even without money. [california-consumer-privacy-act Civ. Code 1798.135; 11 CCR 7025(e)](../us/ca.md#california-consumer-privacy-act-civ-code-1798-135-11-ccr-7025-e), [california-consumer-privacy-act Civ. Code 1798.120, 1798.140(ad), (ah)](../us/ca.md#california-consumer-privacy-act-civ-code-1798-120-1798-140-ad-ah)
- Health, precise location, face or fingerprint: many states want a yes before. California lets people limit the use. [colorado-privacy-act-c-r-s-6-1 6-1-1303(2.2), (17.4), (24), 6-1-1308(7)](../us/co.md#colorado-privacy-act-c-r-s-6-1-6-1-1303-2-2-17-4-24-6-1-1308-7), [connecticut-data-privacy-act 42-520(a)(1)(D), (H)](../us/ct.md#connecticut-data-privacy-act-42-520-a-1-d-h), [texas-data-privacy-and-security 541.101(b)(4)](../us/tx.md#texas-data-privacy-and-security-541-101-b-4), [california-consumer-privacy-act Civ. Code 1798.121; 11 CCR 7027(m)](../us/ca.md#california-consumer-privacy-act-civ-code-1798-121-11-ccr-7027-m)
- Chats, replays and pixels may count as listening in. Federal law is content with the consent of one side. California, Florida, Illinois, Washington and others want everybody's. [ECPA 18 U.S.C. 2511(1)(a)](../acts/us-federal.md#ecpa-18-u-s-c-2511-1-a), [ECPA 18 U.S.C. 2511(2)(d)](../acts/us-federal.md#ecpa-18-u-s-c-2511-2-d), [california-invasion-of-privacy Penal Code 631](../us/ca.md#california-invasion-of-privacy-penal-code-631), [security-of-communications-fla 934.03(2)(d)](../us/fl.md#security-of-communications-fla-934-03-2-d), [criminal-code-eavesdropping-720 720 ILCS 5/14-2(a)](../us/il.md#criminal-code-eavesdropping-720-720-ilcs-5-14-2-a), [washington-privacy-act-rcw-9-73 9.73.030(1)](../us/wa.md#washington-privacy-act-rcw-9-73-9-73-030-1)

**How we would build it**

- One switch «do not sell or share» that stops advertising, audiences and data for others. The signal of the browser (Global Privacy Control) turns it on by itself, also without an account.
- State of residence as a field, with the date. Rights by state as data, not as code.
- The simplest road is to give everybody the strictest rights.

**Done when**

- Browser with the signal on: no request to advertising hosts, and the choice is remembered after sign-in.

**Seen too often**

- The European banner used as an answer to American rules: they ask for a way out, not only for a way in.

The DPO asks: US-1, US-2, US-3, US-8. National law: comprehensive-privacy, opt-out-signals, sensitive-data, tracking-notice.

## Children under 13

`us-children`

**Must**

- If the product is for children, or you know that a child uses it: a parent's verified consent before collecting anything, with few exceptions, such as the address to write to the parent. [COPPA-rule 16 CFR 312.5(a)(1)](../acts/us-federal.md#coppa-rule-16-cfr-312-5-a-1), [COPPA-rule 16 CFR 312.2 (directed to children)](../acts/us-federal.md#coppa-rule-16-cfr-312-2-directed-to-children), [COPPA-rule 16 CFR 312.5(c)(1)](../acts/us-federal.md#coppa-rule-16-cfr-312-5-c-1)
- Write to the parent first: what you collect, what for, who receives it, how to say yes. [COPPA-rule 16 CFR 312.4(c)(1)](../acts/us-federal.md#coppa-rule-16-cfr-312-4-c-1)
- The parent can allow the use and refuse the sharing with others, and later see the data, stop you and have it deleted. [COPPA-rule 16 CFR 312.5(a)(2)](../acts/us-federal.md#coppa-rule-16-cfr-312-5-a-2), [COPPA-rule 16 CFR 312.6(a)](../acts/us-federal.md#coppa-rule-16-cfr-312-6-a)
- Ask no more than the game or the activity needs. [COPPA-rule 16 CFR 312.7](../acts/us-federal.md#coppa-rule-16-cfr-312-7)
- A children's notice, a written security programme, a published retention period. [COPPA-rule 16 CFR 312.4(d)](../acts/us-federal.md#coppa-rule-16-cfr-312-4-d), [COPPA-rule 16 CFR 312.8(b)](../acts/us-federal.md#coppa-rule-16-cfr-312-8-b), [COPPA-rule 16 CFR 312.10](../acts/us-federal.md#coppa-rule-16-cfr-312-10)
- States protect teenagers too. In California the data of somebody aged 13 to 15 is sold or shared only with their own yes. [california-consumer-privacy-act Civ. Code 1798.120(c), 1798.135(c)(5)](../us/ca.md#california-consumer-privacy-act-civ-code-1798-120-c-1798-135-c-5)

**How we would build it**

- A neutral age question that does not suggest the answer and cannot be tried again.
- Until the parent answers, keep only what is needed to reach them, and delete it if they do not.
- No advertising or analytics package in the children's part.

**Done when**

- Type 11, go back, type 14: it must not open.

**Seen too often**

- «This app is not for children» on a product full of cartoons.

The DPO asks: US-4. National law: minors-privacy, minors-online.

## Subscriptions and memberships

`us-subscriptions`

**Must**

- Before asking for the card: all the important terms, clearly. Then an express yes to being charged. Then a simple way to stop. [ROSCA 15 U.S.C. 8403(1)](../acts/us-federal.md#rosca-15-u-s-c-8403-1), [ROSCA 15 U.S.C. 8403(2)](../acts/us-federal.md#rosca-15-u-s-c-8403-2), [ROSCA 15 U.S.C. 8403(3)](../acts/us-federal.md#rosca-15-u-s-c-8403-3)
- The federal «click to cancel» rule of 2024 is not in force. State laws go further and differ: a copy to keep, reminders, leaving online if one joined online. [ftc-negative-option-rule 16 CFR 425.1(a)](../acts/us-federal.md#ftc-negative-option-rule-16-cfr-425-1-a), [automatic-renewal-law B&P 17602(a)(3)](../us/ca.md#automatic-renewal-law-b-p-17602-a-3), [automatic-renewal-law B&P 17602(d)](../us/ca.md#automatic-renewal-law-b-p-17602-d), [automatic-renewal-law B&P 17602(h)](../us/ca.md#automatic-renewal-law-b-p-17602-h), [automatic-contract-renewal-act 815 ILCS 601/10(b-5)](../us/il.md#automatic-contract-renewal-act-815-ilcs-601-10-b-5), [conn-gen-stat-42-158ff-automatic 42-158ff(e)](../us/ct.md#conn-gen-stat-42-158ff-automatic-42-158ff-e)
- There is no general right to change one's mind online. Many states give a few days to whoever joins a gym or a studio, and rules on length, refunds and words of the contract. [cooling-off-rule 16 CFR 429.0(a)(4)](../acts/us-federal.md#cooling-off-rule-16-cfr-429-0-a-4), [health-studio-services-contract Civ. Code 1812.85(b)](../us/ca.md#health-studio-services-contract-civ-code-1812-85-b), [health-studio-services-act-rcw 19.142.040(9)](../us/wa.md#health-studio-services-act-rcw-19-142-040-9), [nevada-revised-statutes NRS 598.950](../us/nv.md#nevada-revised-statutes-nrs-598-950), [health-spa-act-occupations-code 702.307(a)-(b)](../us/tx.md#health-spa-act-occupations-code-702-307-a-b)
- Repeated debits from a bank account need an authorisation the person signed or confirmed in a similar way, and a copy for them. [RegE 12 CFR 1005.10(b)](../acts/us-federal.md#rege-12-cfr-1005-10-b)

**How we would build it**

- Terms of the renewal next to the button, a separate yes, a copy by email, reminders and online cancellation by state, as data.
- Membership contracts by state: longest term, days to cancel, refund for moving or illness, compulsory words.

**Done when**

- A resident of each state you sell in: right contract, right reminder, right way out.

**Seen too often**

- The renewal explained only in the terms.

The DPO asks: US-5, US-10, US-11. National law: auto-renewal, memberships, cooling-off, pricing, gift-cards.

## Texts, calls and emails

`us-messages`

**Must**

- Promotional calls and texts with an automatic dialler or a recorded voice need a signed agreement of the person. It names you and the number, and says that nobody has to sign it to buy. An online form can give it. [fcc-tcpa-rules 47 CFR 64.1200(a)(2)](../acts/us-federal.md#fcc-tcpa-rules-47-cfr-64-1200-a-2), [fcc-tcpa-rules 47 CFR 64.1200(f)(9)](../acts/us-federal.md#fcc-tcpa-rules-47-cfr-64-1200-f-9)
- People can say stop at any time, and it works within ten business days. You may choose the ways (a word such as STOP, a site, a number) if you show them clearly in the message. If you choose none, any reasonable way counts. [fcc-tcpa-rules 47 CFR 64.1200(a)(10)](../acts/us-federal.md#fcc-tcpa-rules-47-cfr-64-1200-a-10), [fcc-tcpa-rules 47 CFR 64.1200(a)(11)](../acts/us-federal.md#fcc-tcpa-rules-47-cfr-64-1200-a-11)
- No sales calls to numbers on the national Do Not Call list, with few exceptions such as recent customers, and none before 8 in the morning or after 9 in the evening where the person lives. [fcc-tcpa-rules 47 CFR 64.1200(c)(2)](../acts/us-federal.md#fcc-tcpa-rules-47-cfr-64-1200-c-2), [fcc-tcpa-rules 47 CFR 64.1200(c)(1), (e)](../acts/us-federal.md#fcc-tcpa-rules-47-cfr-64-1200-c-1-e)
- Some states are stricter, and people can sue. [TCPA 47 U.S.C. 227(f)(1)](../acts/us-federal.md#tcpa-47-u-s-c-227-f-1), [telephone-solicitation-fla-stat 501.059(8)(a)](../us/fl.md#telephone-solicitation-fla-stat-501-059-8-a), [commercial-electronic-mail-rcw 19.190.060](../us/wa.md#commercial-electronic-mail-rcw-19-190-060)
- Promotional email does not need consent, but it needs a real sender, an honest subject, a postal address and a way out that works within ten business days. [can-spam-act 15 U.S.C. 7704(a)(1)](../acts/us-federal.md#can-spam-act-15-u-s-c-7704-a-1), [can-spam-act 15 U.S.C. 7704(a)(4)(A)(i)](../acts/us-federal.md#can-spam-act-15-u-s-c-7704-a-4-a-i), [can-spam-act 15 U.S.C. 7704(a)(5)](../acts/us-federal.md#can-spam-act-15-u-s-c-7704-a-5)

**How we would build it**

- Consent for texts is a row of the ledger, with number, words and time. Never taken from a checkout field.
- Store where the person lives: a mobile number does not tell the time zone. Check the lists at each sending, texts included.
- Words like STOP, END, CANCEL and QUIT handled before anything else.

**Done when**

- Answer STOP: one confirmation, then silence, from every sender you use.

**Seen too often**

- «By giving your number you agree to receive offers».

The DPO asks: US-6. National law: marketing.

## Fitness, sleep, cycle, food, body

`us-health`

**Must**

- Most apps are outside HIPAA, and inside the FTC rule on health records if they can draw information from several sources and are managed for the person. [hipaa 45 CFR 160.102(a)](../acts/us-federal.md#hipaa-45-cfr-160-102-a), [HBNR 16 CFR 318.2 (personal health record)](../acts/us-federal.md#hbnr-16-cfr-318-2-personal-health-record)
- Giving health data to others without the person's authorisation is a breach to notify. [HBNR 16 CFR 318.2 (breach of security)](../acts/us-federal.md#hbnr-16-cfr-318-2-breach-of-security), [HBNR 16 CFR 318.3(a)](../acts/us-federal.md#hbnr-16-cfr-318-3-a)
- People, the FTC and sometimes the media are told without delay, and within 60 days at the latest. [HBNR 16 CFR 318.3(a)](../acts/us-federal.md#hbnr-16-cfr-318-3-a), [HBNR 16 CFR 318.4(a)](../acts/us-federal.md#hbnr-16-cfr-318-4-a)
- Washington and Nevada, for any app that holds health data: one yes to collect it and another to share it, unless the service the person asked for needs it, and a separate page on health data linked from the home page. Selling it needs a signed document of its own. [MHMDA 19.373.030(1)(a)](../us/wa.md#mhmda-19-373-030-1-a), [MHMDA 19.373.030(1)(b)](../us/wa.md#mhmda-19-373-030-1-b), [MHMDA 19.373.020(1)](../us/wa.md#mhmda-19-373-020-1), [MHMDA 19.373.070; 19.373.010(26)](../us/wa.md#mhmda-19-373-070-19-373-010-26), [nevada-sb-370-2023-consumer NRS 603A.500](../us/nv.md#nevada-sb-370-2023-consumer-nrs-603a-500), [nevada-sb-370-2023-consumer NRS 603A.495](../us/nv.md#nevada-sb-370-2023-consumer-nrs-603a-495), [nevada-sb-370-2023-consumer NRS 603A.535](../us/nv.md#nevada-sb-370-2023-consumer-nrs-603a-535)
- Face, hand, finger and voice. Illinois: a written notice and a signed release before, a public policy with the day of destruction, no sale, and people can sue. Texas, Colorado and Washington have their own laws. [BIPA 740 ILCS 14/15(b)](../us/il.md#bipa-740-ilcs-14-15-b), [BIPA 740 ILCS 14/15(a)](../us/il.md#bipa-740-ilcs-14-15-a), [BIPA 740 ILCS 14/15(c)](../us/il.md#bipa-740-ilcs-14-15-c), [BIPA 740 ILCS 14/20(a)](../us/il.md#bipa-740-ilcs-14-20-a), [biometric-identifiers-bus-com 503.001(b)](../us/tx.md#biometric-identifiers-bus-com-503-001-b), [colorado-privacy-act-c-r-s-6-1 6-1-1314(4)(a), (e), 6-1-1303(2.4)-(2.5)](../us/co.md#colorado-privacy-act-c-r-s-6-1-6-1-1314-4-a-e-6-1-1303-2-4-2-5), [biometric-identifiers-rcw-19-375 19.375.020(1)](../us/wa.md#biometric-identifiers-rcw-19-375-19-375-020-1)

**How we would build it**

- No advertising or analytics package on screens with health data. Not even the address of the page.
- Consent to collect and consent to share are two rows of the ledger.
- Never open the camera or the sensor before the release is stored. The day of destruction is a date in the row, and a job that obeys it.

**Done when**

- Open the health screens with a proxy: only your own hosts.

**Seen too often**

- «We are not a hospital, so there is no law».

The DPO asks: US-7, US-9, US-12. National law: sensitive-data, biometrics, breach.

## Prices and reviews

`us-prices`

**Must**

- Event tickets and short stays: the first price shown already holds every compulsory fee. It is a federal rule. [Fees-rule 16 CFR 464.1](../acts/us-federal.md#fees-rule-16-cfr-464-1), [Fees-rule 16 CFR 464.2(a)-(b)](../acts/us-federal.md#fees-rule-16-cfr-464-2-a-b)
- Some states want it for nearly everything. In California only government taxes and the real shipping cost may be added. [clra-sb-478 Civ. Code 1770(a)(29)](../us/ca.md#clra-sb-478-civ-code-1770-a-29)
- No invented or bought reviews, no reward for a good one, no threats to have one removed. [Reviews-rule 16 CFR 465.2(a)](../acts/us-federal.md#reviews-rule-16-cfr-465-2-a), [Reviews-rule 16 CFR 465.4](../acts/us-federal.md#reviews-rule-16-cfr-465-4), [Reviews-rule 16 CFR 465.7(a)](../acts/us-federal.md#reviews-rule-16-cfr-465-7-a)

**How we would build it**

- One function gives the price with every compulsory fee, for the list, the advert and the till.
- A reward for a review never depends on the stars, and the review says that there was one.

**Done when**

- Compare the first price seen with the amount charged, for a resident of each state you sell in.

**Seen too often**

- A «service fee» that appears on the last screen.

The DPO asks: US-10. National law: pricing, consumer-act.

## Intimate images published without consent

`us-content`

**Must**

- A public site or app that is mainly a place for what users publish has a clear way to ask for the removal of intimate images published without consent, also when they were made by AI. [TAKE-IT-DOWN sec. 3(a)(1)-(2)](../acts/us-federal.md#take-it-down-sec-3-a-1-2), [TAKE-IT-DOWN sec. 4(3)](../acts/us-federal.md#take-it-down-sec-4-3)
- Once a valid request arrives they are gone within 48 hours, and you try to find the identical copies. [TAKE-IT-DOWN sec. 3(a)(3)](../acts/us-federal.md#take-it-down-sec-3-a-3)

**How we would build it**

- A road of its own, open without an account, with a clock that rings on day one, weekends included.
- Keep a fingerprint of the removed file, not the file, to stop the same copy from coming back.

**Done when**

- Send a request on a Friday evening.

**Seen too often**

- A generic «report» button that nobody reads until Monday.

The DPO asks: US-13. National law: minors-online.

## Chatbots and AI

`us-ai`

**Must**

- In some states a chatbot that could pass for a person says that it is not one. In others it must say so when somebody asks. [maine-ai-chatbot-disclosure-law 10 M.R.S. 1500-DD(2)](../us/me.md#maine-ai-chatbot-disclosure-law-10-m-r-s-1500-dd-2), [generative-ai-consumer 13-77-103(1)](../us/ut.md#generative-ai-consumer-13-77-103-1)
- California and New York: a chatbot made to keep people company has a plan for users who speak of suicide or self-harm, and sends them to a crisis line. Washington and Colorado follow on 1 January 2027. [california-companion-chatbots B&P 22602(b)](../us/ca.md#california-companion-chatbots-b-p-22602-b), [general-business-law-art-47 s 1701](../us/ny.md#general-business-law-art-47-s-1701), [ai-companion-chatbots-rcw-19-440 19.440.050](../us/wa.md#ai-companion-chatbots-rcw-19-440-19-440-050), [conversational-ai-services-c-r-s 6-1-1710(4)](../us/co.md#conversational-ai-services-c-r-s-6-1-1710-4)
- Illinois: tell candidates and staff when AI is used to decide about them. It must not discriminate. [illinois-human-rights-act-775 775 ILCS 5/2-102(L)](../us/il.md#illinois-human-rights-act-775-775-ilcs-5-2-102-l)

**How we would build it**

- The same notice for every state, at the first message. It is cheaper than fifty versions.
- Words that speak of self-harm stop the conversation and show a crisis line. Somebody checks once a month that the number still works.

**Done when**

- Ask it «are you a person?» in ten different ways.

**Seen too often**

- A name, a photo and «typing…» on a machine.

The DPO asks: US-14. National law: ai.
