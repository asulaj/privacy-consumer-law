# What do I need?

Answer the questions in order. Each yes adds duties, and each answer has the rule behind it: open it with `scripts/rules.py`. National law can add more: read the page of each country or state where you have customers.

## 1. Does this law reach me?

- **Company in the EU, product offered to people in the EU, or their behaviour there followed**: the GDPR applies, also to a company outside. One without an office in the EU usually has to name a representative there. [GDPR 3(2)](../acts/eu-privacy.md#gdpr-3-2) [GDPR 27(1)](../acts/eu-privacy.md#gdpr-27-1) [GDPR 27(2)](../acts/eu-privacy.md#gdpr-27-2) European consumer law protects whoever you direct your business to. [RomeI 6(1)](../acts/eu-consumer.md#romei-6-1)
- **Customers in the United States**: federal law for nearly everybody, and state laws one by one, many with thresholds of people or revenue. [ftc-act 15 U.S.C. 45(a)(1)](../acts/us-federal.md#ftc-act-15-u-s-c-45-a-1) Read the thresholds of each state in [the comparison of the states](../compare-us/comprehensive-privacy.md).
- **I only sell to companies**: consumer law mostly stays out [CRD 2(1)](../acts/eu-consumer.md#crd-2-1), data protection does not: the people who work there are people. If your platform links businesses with consumers, you have duties to the businesses. [P2B 1(2)](../acts/eu-platforms-ai-health.md#p2b-1-2)
- **I only run the software for a customer**: you are a processor. A contract, instructions, security, help, deletion at the end. [GDPR 28(3)](../acts/eu-privacy.md#gdpr-28-3) You are a controller for what you decide yourself, statistics and marketing included. [GDPR 28(10)](../acts/eu-privacy.md#gdpr-28-10)

## 2. Always, for everybody in Europe

| You need | Because |
|---|---|
| A reason in law for each use of data | [GDPR 6(1)](../acts/eu-privacy.md#gdpr-6-1) |
| A privacy notice that is true | [GDPR 13(1)](../acts/eu-privacy.md#gdpr-13-1) |
| A contract with every company that handles data for you | [GDPR 28(3)](../acts/eu-privacy.md#gdpr-28-3) |
| A way to answer people within a month | [GDPR 12(3)](../acts/eu-privacy.md#gdpr-12-3) |
| A period after which each thing is deleted | [GDPR 5(1)](../acts/eu-privacy.md#gdpr-5-1) |
| Security that fits the risk, and a plan for the day it fails | [GDPR 32(1)](../acts/eu-privacy.md#gdpr-32-1) [GDPR 33(1)](../acts/eu-privacy.md#gdpr-33-1) |
| A yes before anything that is not strictly necessary on the device | [ePrivacy 5(3)](../acts/eu-privacy.md#eprivacy-5-3) |
| Your name, address and contact on the site | [ECD 5(1)(a)-(c)](../acts/eu-consumer.md#ecd-5-1-a-c) |

## 3. Do I need a data protection officer?

You must have one when **one** of these is true:

1. you are a public body [GDPR 37(1)(a)](../acts/eu-privacy.md#gdpr-37-1-a);
2. your main activity watches people regularly and systematically, on a large scale [GDPR 37(1)(b)](../acts/eu-privacy.md#gdpr-37-1-b);
3. your main activity handles health or other special data, or criminal records, on a large scale [GDPR 37(1)(c)](../acts/eu-privacy.md#gdpr-37-1-c);
4. your country asks for more [GDPR 37(4)](../acts/eu-privacy.md#gdpr-37-4): read [the comparison, topic dpo](../compare-europe/dpo.md).

- **Large scale** has no number. People, amount and variety of data, duration, area. [WP243 2.1.3](../acts/eu-privacy.md#wp243-2-1-3) A hospital or a city transport card: yes. One doctor or one lawyer: no. [WP243 2.1.3 examples](../acts/eu-privacy.md#wp243-2-1-3-examples)
- **Main activity**: what you live on. Paying your own staff is not one. [WP243 2.1.2](../acts/eu-privacy.md#wp243-2-1-2) A fitness app that builds plans on injuries, with many members, has health data at its centre: this is our reading, no authority wrote it.
- **A processor** can need one also when its small customers do not. [WP243 2.2](../acts/eu-privacy.md#wp243-2-2)
- **Write the answer down, also when it is no**, and look at it again when the product changes: the authorities advise it. [WP243 2.1](../acts/eu-privacy.md#wp243-2-1)
- **Who can do it**: an employee or somebody outside, who knows this law and is free to say no. Not the person who decides how data is used. [GDPR 37(5)](../acts/eu-privacy.md#gdpr-37-5) [GDPR 37(6)](../acts/eu-privacy.md#gdpr-37-6) [GDPR 38(6)](../acts/eu-privacy.md#gdpr-38-6)
- If you give somebody that title without having to, all the rules on the officer apply to them. [WP243 2.1#2](../acts/eu-privacy.md#wp243-2-1-2)

An assistant like this one is not an officer. The page [dpo-decision](../documents/dpo-decision.md) helps you to write the answer.

## 4. Do I need a risk assessment (DPIA)?

Yes, **before you start**, when the risk is likely to be high. [GDPR 35(1)](../acts/eu-privacy.md#gdpr-35-1) Always for: serious decisions made by profiling, special data on a large scale, public places watched on a large scale. [GDPR 35(3)](../acts/eu-privacy.md#gdpr-35-3) Each country has a list. [GDPR 35(4)](../acts/eu-privacy.md#gdpr-35-4) The authorities' rule of thumb: two of the nine signs are usually enough: scoring, automated decisions, monitoring, sensitive data, large
scale, crossing of datasets, vulnerable people, new technology, blocking a service. [WP248 III.B.a](../acts/eu-privacy.md#wp248-iii-b-a)

## 5. How big am I? Fewer duties for small companies

| Size | What changes |
|---|---|
| **Micro**: under 10 people and up to 2 million euro [Commission-2003-361 Annex Art. 2(2)-(3)](../acts/eu-platforms-ai-health.md#commission-2003-361-annex-art-2-2-3) | No accessibility duties for services [EAA 4(5)](../acts/eu-consumer.md#eaa-4-5), no chapter of the Digital Services Act on platforms [DSA 19(1)](../acts/eu-platforms-ai-health.md#dsa-19-1), and what the next row says |
| **Small**: under 50 people and up to 10 million euro (for both rows: of turnover or of balance sheet) | No chapter on platforms [DSA 19(1)](../acts/eu-platforms-ai-health.md#dsa-19-1), no tracing of sellers [DSA 29(1)](../acts/eu-platforms-ai-health.md#dsa-29-1), no internal complaint system and no mediators for business users [P2B 11(5)](../acts/eu-platforms-ai-health.md#p2b-11-5) [P2B 12(7)](../acts/eu-platforms-ai-health.md#p2b-12-7), no duty to hand over the data of connected objects [DataAct 7(1)](../acts/eu-platforms-ai-health.md#dataact-7-1) |
| **Medium and larger**, in the sectors listed | Security duties of NIS2 [NIS2 2(1)](../acts/eu-platforms-ai-health.md#nis2-2-1) |
| **Under 250 people** | Until 17 January 2027 the exemption from the record of processing is almost empty: regular use of data is not «occasional» [GDPR 30(5) (current text)](../acts/eu-privacy.md#gdpr-30-5-current-text) |
| **Under 1,000 people**, from 18 January 2027 | A record only of the uses likely to be of high risk, and of the main activity that makes an officer compulsory [GDPR-2026-2835 1(2), new GDPR 30(5)](../acts/eu-privacy.md#gdpr-2026-2835-1-2-new-gdpr-30-5) |

Partner and linked companies count. [Commission-2003-361 Annex Art. 2(2)-(3)](../acts/eu-platforms-ai-health.md#commission-2003-361-annex-art-2-2-3) **Small does not mean exempt**: reasons, notices, rights, contracts, consents, cookies and consumer rights have no size.

## 6. What do I do?

| If you are | Look at |
|---|---|
| **A shop, goods** | Withdrawal in 14 days [CRD 9(1)](../acts/eu-consumer.md#crd-9-1), guarantee [SGD 10(1), (3)](../acts/eu-consumer.md#sgd-10-1-3), discounts on the lowest price of 30 days [PID 6a(1)](../acts/eu-consumer.md#pid-6a-1), product safety and names of the maker [GPSR 19(a)-(b)](../acts/eu-consumer.md#gpsr-19-a-b) |
| **A subscription, an app, a digital service** | Pay button [CRD 8(2)#2](../acts/eu-consumer.md#crd-8-2-2), withdrawal function on the screen [CRD 11a(1)](../acts/eu-consumer.md#crd-11a-1), conformity and updates [DCD 8(1)(b)](../acts/eu-consumer.md#dcd-8-1-b) [DCD 8(2)](../acts/eu-consumer.md#dcd-8-2), leaving and renewal: national law |
| **A gym, a studio, a club, a coach** | The rows above, plus injuries and certificates, which are health data [GDPR 9(1)](../acts/eu-privacy.md#gdpr-9-1), minors ([ages](ages.md)), topic `memberships` of the country or state, photos, fingerprints at the door ([boxes and signatures](consents.md)): some authorities say no even when the member says yes |
| **Health, wellness, sleep, cycle, mind** | Explicit consent [GDPR 9(2)(a)](../acts/eu-privacy.md#gdpr-9-2-a), risk assessment, and the question «is it a medical device?». The answer is in what you say it is for [MDR 2(1)](../acts/eu-platforms-ai-health.md#mdr-2-1) [MDR 2(12)](../acts/eu-platforms-ai-health.md#mdr-2-12): fitness and well-being are not [MDR Recital 19](../acts/eu-platforms-ai-health.md#mdr-recital-19), software that suggests rehabilitation exercises from a patient's data is, says the guidance [MDCG-2019-11 Section 3.2](../acts/eu-platforms-ai-health.md#mdcg-2019-11-section-3-2) |
| **A pharmacy, a shop for sensitive things** | The order itself can be health data [C-21-23 operative part 2](../acts/eu-privacy.md#c-21-23-operative-part-2) |
| **A marketplace** | Who sells, checks on the sellers, ranking explained [CRD 6a(1)(b),(d)](../acts/eu-consumer.md#crd-6a-1-b-d) [DSA 30(1)](../acts/eu-platforms-ai-health.md#dsa-30-1) [UCPD 7(4a)](../acts/eu-consumer.md#ucpd-7-4a) |
| **A place where people publish** | Rules in the terms, reports, reasons, contact points [DSA 14(1)](../acts/eu-platforms-ai-health.md#dsa-14-1) [DSA 16(1)](../acts/eu-platforms-ai-health.md#dsa-16-1) [DSA 17(1)](../acts/eu-platforms-ai-health.md#dsa-17-1) [DSA 12(1)](../acts/eu-platforms-ai-health.md#dsa-12-1). Platforms that are not micro or small: complaints, outside bodies, number of users [DSA 20(1)-(2)](../acts/eu-platforms-ai-health.md#dsa-20-1-2) [DSA 21(1)](../acts/eu-platforms-ai-health.md#dsa-21-1) [DSA 24(2)](../acts/eu-platforms-ai-health.md#dsa-24-2) |
| **Payments, credit, pay later** | Not without a specialist. A deferred payment without interest can stay outside the credit rules only on strict conditions [CCD2 2(2)(h)](../acts/eu-platforms-ai-health.md#ccd2-2-2-h) |
| **Something with AI inside** | [Artificial intelligence](ai.md) |
| **Software people install, or a connected object, under your name** | Today: report in 24 hours a flaw that somebody is using [CRA 14(1)-(2)](../acts/eu-platforms-ai-health.md#cra-14-1-2). From 11 December 2027: secure by design, and updates for the whole support period [CRA 13(1)](../acts/eu-platforms-ai-health.md#cra-13-1) [CRA 13(8)](../acts/eu-platforms-ai-health.md#cra-13-8) |
| **A connected object, or the app that makes it work** | Its users can get the data it makes, free, and pass them to others [DataAct 3(1)](../acts/eu-platforms-ai-health.md#dataact-3-1) [DataAct 4(1)](../acts/eu-platforms-ai-health.md#dataact-4-1) [DataAct 5(1)](../acts/eu-platforms-ai-health.md#dataact-5-1) |
| **Software in the cloud for companies** | Customers can change provider and take their data: it goes in the contract [DataAct 25(1)](../acts/eu-platforms-ai-health.md#dataact-25-1) [DataAct 25(2)(a)](../acts/eu-platforms-ai-health.md#dataact-25-2-a) |
| **A school product in the United States** | Student records [FERPA 34 CFR 99.31(a)(1)(i)(B)](../acts/us-federal.md#ferpa-34-cfr-99-31-a-1-i-b) and children under 13 |
| **A health product in the United States** | HIPAA covers doctors and insurers, not every app [hipaa 45 CFR 160.102(a)](../acts/us-federal.md#hipaa-45-cfr-160-102-a). The others fall under the FTC and the health data laws of the states |
| **A place where people publish, in the United States** | Intimate images published without consent go within 48 hours of the request [TAKE-IT-DOWN sec. 3(a)(1)-(2)](../acts/us-federal.md#take-it-down-sec-3-a-1-2) [TAKE-IT-DOWN sec. 3(a)(3)](../acts/us-federal.md#take-it-down-sec-3-a-3) |
| **Video in the United States** | Never tell others who watched what without a separate written yes [VPPA 18 U.S.C. 2710(b)(2)(B)](../acts/us-federal.md#vppa-18-u-s-c-2710-b-2-b) |

Not covered here, and you need a specialist: insurance, investments, gambling, travel packages, medicines, food supplements, alcohol and tobacco, telecoms, work contracts, tax.

## 7. Then

1. [What the software must do](../software.md), part by part.
2. [The documents](../documents-list.md) you need, and [how to write them](../documents.md).
3. [The strict officer](../dpo.md) goes through all of it.
4. A lawyer reads it. Always.
