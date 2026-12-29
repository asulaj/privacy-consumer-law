# United States: the map

Checked on 29 December 2026. «Opened» means the text was read at the official source that day; the rest is marked or must be opened first.
`usc` and `cfr` entries are arguments for `scripts/law.py`. There is no single US privacy or consumer law: federal rules, plus each state's.

**Before a US launch, an American lawyer reads the plan.** This map says what to build towards and what to ask.

## 1. Applies whatever the company's size

| Law | Where | What to check |
|---|---|---|
| Unfair or deceptive acts | FTC Act, `usc 15 45` | Do what the privacy notice and the adverts promise. A broken promise is the violation |
| **Online subscriptions (ROSCA)** | `usc 15 8403` (opened) | Three duties: all material terms before asking for billing details; express informed consent before charging; «simple mechanisms» to stop recurring charges |
| **Health Breach Notification Rule** | `cfr 16 318.2` to `318.5` (opened) | For health apps outside HIPAA. Its definition of health services names **fitness, sleep and diet**. Disclosing data without the person's authorisation is also a «breach». Notice within 60 days to people and, from 500 people, to the FTC at the same time |
| **Children under 13 (COPPA)** | `cfr 16 312.2`, `312.4`, `312.5`, `312.10` (opened in part) | Services directed at children, or that know the age. Notice and verifiable parental consent **before** collecting; separate consent to disclose to third parties; delete when no longer needed. A birth date below 13 is likely knowledge: ask a lawyer |
| Marketing email (CAN-SPAM) | `usc 15 7704` (opened) | Working opt-out honoured within 10 business days, postal address, clearly an advert. No prior consent needed |
| Marketing SMS and automated calls (TCPA) | `usc 47 227` (opened in part) | Prior express consent for calls made with an automatic dialing system. $500 per violation, claimed by the person. Ask a lawyer before the first SMS |
| **Washington, consumer health data** | [RCW 19.373](https://app.leg.wa.gov/RCW/default.aspx?cite=19.373&full=true) (opened) | No revenue threshold. Covers vital signs, bodily functions, measurements and what is inferred from them. Separate consents to collect and to share, unless needed for the service requested; its own privacy policy; consent never through general terms or deceptive design |

HIPAA normally does not cover a consumer app that does not act for a healthcare provider or an insurer. Working with clinics or insurers changes
that: ask.

## 2. Subscriptions and cancelling

**The FTC «click to cancel» rule is not in force.** A court struck down the 2024 version; the text in force since 12 February 2026 covers only prenotification plans
(`cfr 16 425.1`, opened). The FTC [asked for comments](https://www.ftc.gov/legal-library/browse/rules/negative-option-rule) on a new one in March 2026. Many guides still get
this wrong. The duty comes from ROSCA and from the states:

| State | Law | What to check |
|---|---|---|
| California | Automatic Renewal Law, Bus. & Prof. Code 17600 ff. (code not opened; [Attorney General](https://oag.ca.gov/news/press-releases/attorney-general-bonta-issues-consumer-alert-california%E2%80%99s-automatic-renewal-law) opened) | Express consent. Joined online: cancel online, with no obstacles. Notice 15–45 days before a yearly term renews; 7–30 days before a price rise; a reminder every year |
| New York | [GBL 527-a](https://www.nysenate.gov/legislation/laws/GBS/527-A) (read through a summary) | Cancelling as easy as joining, in the same medium. Notice 15–45 days before the deadline for yearly plans. Price rise: notice 5 business days to 30 days before |
| New York, **health clubs** | [GBL 624](https://www.nysenate.gov/legislation/laws/GBS/624) (read through a summary) | 3 business days to cancel, refund within 10. Online cancellation if they joined on a website. Exit when moving over 25 miles or disabled |
| California, **health studios** | Civil Code 1812.80 ff. (not opened) | Secondary sources: written contract, 5 business days to cancel, maximum length |

About 30 states have renewal laws, according to secondary sources. Some sectors have their own: gyms, dating, home security. For each launch state
search «automatic renewal» **and** the sector.

**Build once for the strictest:** terms next to the button, a separate consent to renewal, an email with how to cancel, online cancellation in the same
place as sign-up, a reminder before a yearly renewal, notice before any price rise.

## 3. State privacy laws, by size

They apply above a threshold. Count residents of the state, not the total.

- **California (CCPA)**: revenue above **$28,488,750 from 1 January 2027** ($26,625,000 before; older guides say $25 million), or data of 100,000
  consumers or households bought, sold or shared, or half of revenue from selling or sharing data.
  [Figures](https://cppa.ca.gov/regulations/cpi_adjustment.html) opened; Civil Code 1798.140 not opened.
  If it applies: notice at collection, know, delete, correct, limit sensitive data, «Do Not Sell or Share», Global Privacy Control, 45 days to answer.
- **Others**: about 20 states in force. New on 1 January 2027: Oklahoma and Louisiana; Delaware lowers its threshold to 10,000 consumers. Alabama follows on 1 May 2027,
  Vermont in 2028. ([Wiley](https://www.wiley.law/alert-State-Privacy-Patchwork-Expands-Again-Preparing-for-2027) and trackers, secondary: open the state's text before relying on it.)
- **Low or no threshold**: Connecticut reaches anyone who processes sensitive data, according to trackers (not opened). Health data is sensitive.
- **Fingerprints or faces**: Illinois' biometric law, BIPA, 740 ILCS 14 (not opened), allows private lawsuits. Ask a lawyer first.

Work done for the GDPR covers much of this, but not opt-out signals, the «Do Not Sell» link, Washington's separate policy, or COPPA's parental
verification.

## 4. Not covered here

ADA accessibility, sales tax, liability waivers, arbitration clauses, the states' breach laws, money transmission. Name the gap and suggest an
American lawyer.
