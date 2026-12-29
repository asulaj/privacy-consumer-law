# People in the United States: what the software must do

Generated from tools/software.json: do not edit.

## Do not sell, do not share, and the browser that says it for them

`us-choices`

**Must**

- There is no single federal privacy law. The federal rule is: what you say must be true, and you may not harm people unfairly. [ftc-act 15 U.S.C. 45(a)(1)](../acts/us-federal.md#ftc-act-15-u-s-c-45-a-1), [ftc-act 15 U.S.C. 45(n)](../acts/us-federal.md#ftc-act-15-u-s-c-45-n)
- About twenty states add rights and thresholds. Read the page of each state where you have people. [ftc-act 15 U.S.C. 45(a)(1)](../acts/us-federal.md#ftc-act-15-u-s-c-45-a-1)
- Chats, replays and pixels may count as listening in. Federal law is content with the consent of one side, several states want everybody's. [ECPA 18 U.S.C. 2511(1)(a)](../acts/us-federal.md#ecpa-18-u-s-c-2511-1-a), [ECPA 18 U.S.C. 2511(2)(d)](../acts/us-federal.md#ecpa-18-u-s-c-2511-2-d)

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

- If the product is for children, or you know that a child uses it: a parent's verified consent before collecting anything. [COPPA-rule 16 CFR 312.5(a)(1)](../acts/us-federal.md#coppa-rule-16-cfr-312-5-a-1), [COPPA-rule 16 CFR 312.2 (directed to children)](../acts/us-federal.md#coppa-rule-16-cfr-312-2-directed-to-children)
- The parent can allow the use and refuse the sharing with others. [COPPA-rule 16 CFR 312.5(a)(2)](../acts/us-federal.md#coppa-rule-16-cfr-312-5-a-2)
- A children's notice, a written security programme, a published retention period. [COPPA-rule 16 CFR 312.4(d)](../acts/us-federal.md#coppa-rule-16-cfr-312-4-d), [COPPA-rule 16 CFR 312.8(b)](../acts/us-federal.md#coppa-rule-16-cfr-312-8-b), [COPPA-rule 16 CFR 312.10](../acts/us-federal.md#coppa-rule-16-cfr-312-10)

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
- The federal «click to cancel» rule of 2024 is not in force. State laws go further and differ. [ftc-negative-option-rule 16 CFR 425.1(a)](../acts/us-federal.md#ftc-negative-option-rule-16-cfr-425-1-a)
- There is no general right to change one's mind online. States give it to gyms, studios and others. [cooling-off-rule 16 CFR 429.0(a)(4)](../acts/us-federal.md#cooling-off-rule-16-cfr-429-0-a-4)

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

- Promotional calls and texts with automatic systems need a written agreement of the person, which an online form can give. [fcc-tcpa-rules 47 CFR 64.1200(f)(9)](../acts/us-federal.md#fcc-tcpa-rules-47-cfr-64-1200-f-9)
- People can say stop in any reasonable way, and it works quickly. [fcc-tcpa-rules 47 CFR 64.1200(a)(10)](../acts/us-federal.md#fcc-tcpa-rules-47-cfr-64-1200-a-10)
- Promotional email does not need consent, but it needs a real sender, an honest subject, a postal address and a way out that works within ten business days. [can-spam-act 15 U.S.C. 7704(a)(1)](../acts/us-federal.md#can-spam-act-15-u-s-c-7704-a-1), [can-spam-act 15 U.S.C. 7704(a)(4)(A)(i)](../acts/us-federal.md#can-spam-act-15-u-s-c-7704-a-4-a-i), [can-spam-act 15 U.S.C. 7704(a)(5)](../acts/us-federal.md#can-spam-act-15-u-s-c-7704-a-5)

**How we would build it**

- Consent for texts is a row of the ledger, with number, words and time. Never taken from a checkout field.
- Send by the time zone of the number, and against the do-not-call lists.
- Words like STOP, END, CANCEL and QUIT handled before anything else.

**Done when**

- Answer STOP: one confirmation, then silence, from every sender you use.

**Seen too often**

- «By giving your number you agree to receive offers».

The DPO asks: US-6. National law: marketing.

## Fitness, sleep, cycle, food, body

`us-health`

**Must**

- Most apps are outside HIPAA, and inside the FTC rule on health records if they can draw health information from several sources. [hipaa 45 CFR 160.102(a)](../acts/us-federal.md#hipaa-45-cfr-160-102-a), [HBNR 16 CFR 318.2 (personal health record)](../acts/us-federal.md#hbnr-16-cfr-318-2-personal-health-record)
- Giving health data to others without the person's authorisation is a breach to notify. [HBNR 16 CFR 318.2 (breach of security)](../acts/us-federal.md#hbnr-16-cfr-318-2-breach-of-security), [HBNR 16 CFR 318.3(a)](../acts/us-federal.md#hbnr-16-cfr-318-3-a)
- People, the FTC and sometimes the media are told within 60 days. [HBNR 16 CFR 318.4(a)](../acts/us-federal.md#hbnr-16-cfr-318-4-a)

**How we would build it**

- No advertising or analytics package on screens with health data. Not even the address of the page.
- Consent to collect and consent to share are two rows, as Washington wants.
- Face, finger and voice: the release first, a destruction date, a public policy.

**Done when**

- Open the health screens with a proxy: only your own hosts.

**Seen too often**

- «We are not a hospital, so there is no law».

The DPO asks: US-7, US-9, US-12. National law: sensitive-data, biometrics, breach.
