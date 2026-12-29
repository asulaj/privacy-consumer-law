# What do I need?

Answer the questions in order. Each yes adds duties, and each answer has the rule behind it: open it with `scripts/rules.py`. National law can add more: read the page of each country or state where you have customers.

## 1. Does this law reach me?

- **Company in the EU, or product offered to people in the EU**: the European rules apply, also to a company outside. One without an office in the EU usually has to name a representative there. `acts/eu-privacy/GDPR/3(2)` `acts/eu-privacy/GDPR/27(1)` `acts/eu-privacy/GDPR/27(2)`
- **Customers in the United States**: federal law for everybody, and state laws one by one, many with thresholds of people or revenue. `acts/us-federal/ftc-act/15-U.S.C.-45(a)(1)` Read `scope` in [the comparison of the states](../compare-us/scope.md).
- **I only sell to companies**: consumer law mostly stays out `acts/eu-consumer/CRD/2(1)`, data protection does not: the people who work there are people. If your platform links businesses with consumers, you have duties to the businesses. `acts/eu-platforms-ai-health/P2B/1(2)`
- **I only run the software for a customer**: you are a processor. A contract, instructions, security, help, deletion at the end. `acts/eu-privacy/GDPR/28(3)` You are a controller for what you decide yourself, statistics and marketing included. `acts/eu-privacy/GDPR/28(10)`

## 2. Always, for everybody in Europe

| You need | Because |
|---|---|
| A reason in law for each use of data | `acts/eu-privacy/GDPR/6(1)` |
| A privacy notice that is true | `acts/eu-privacy/GDPR/13(1)` |
| A contract with every company that handles data for you | `acts/eu-privacy/GDPR/28(3)` |
| A way to answer people within a month | `acts/eu-privacy/GDPR/12(3)` |
| A period after which each thing is deleted | `acts/eu-privacy/GDPR/5(1)` |
| Security that fits the risk, and a plan for the day it fails | `acts/eu-privacy/GDPR/32(1)` `acts/eu-privacy/GDPR/33(1)` |
| A yes before anything that is not strictly necessary on the device | `acts/eu-privacy/ePrivacy/5(3)` |
| Your name, address and contact on the site | `acts/eu-consumer/ECD/5(1)(a)-(c)` |

## 3. Do I need a data protection officer?

You must have one when **one** of these is true:

1. you are a public body `acts/eu-privacy/GDPR/37(1)(a)`;
2. your main activity watches people regularly and systematically, on a large scale `acts/eu-privacy/GDPR/37(1)(b)`;
3. your main activity handles health or other special data, or criminal records, on a large scale `acts/eu-privacy/GDPR/37(1)(c)`;
4. your country asks for more `acts/eu-privacy/GDPR/37(4)`: read [the comparison, topic dpo](../compare-europe/dpo.md).

- **Large scale** has no number. People, amount and variety of data, duration, area. `acts/eu-privacy/WP243/2.1.3` A hospital or a city transport card: yes. One doctor or one lawyer: no. `acts/eu-privacy/WP243/2.1.3-examples`
- **Main activity**: what you live on. Paying your own staff is not one. `acts/eu-privacy/WP243/2.1.2` A fitness app that builds plans on injuries, with many members, has health data at its centre.
- **A processor** can need one also when its small customers do not. `acts/eu-privacy/WP243/2.2`
- **Write the answer down, also when it is no**, and look at it again when the product changes. `acts/eu-privacy/WP243/2.1`
- **Who can do it**: an employee or somebody outside, who knows this law and is free to say no. Not the person who decides how data is used. `acts/eu-privacy/GDPR/37(5)` `acts/eu-privacy/GDPR/37(6)` `acts/eu-privacy/GDPR/38(6)`
- If you give somebody that title without having to, all the rules on the officer apply to them.

An assistant like this one is not an officer. The page [dpo-decision](../documents/dpo-decision.md) helps you to write the answer.

## 4. Do I need a risk assessment (DPIA)?

Yes, **before you start**, when the risk is likely to be high. `acts/eu-privacy/GDPR/35(1)` Always for: serious decisions made by profiling, special data on a large scale, public places watched on a large scale. `acts/eu-privacy/GDPR/35(3)` Each country has a list. `acts/eu-privacy/GDPR/35(4)` As a rule of thumb two of the nine signs are enough: scoring, automated decisions, monitoring, sensitive data, large
scale, crossing of datasets, vulnerable people, new technology, blocking a service. `acts/eu-privacy/WP248/III.B.a`

## 5. How big am I? Fewer duties for small companies

| Size | What changes |
|---|---|
| **Micro**: under 10 people and up to 2 million euro `acts/eu-platforms-ai-health/Commission-2003-361/Annex-Art.-2(2)-(3)` | No accessibility duties for services `acts/eu-consumer/EAA/4(5)`, no chapter of the Digital Services Act on platforms `acts/eu-platforms-ai-health/DSA/19(1)` |
| **Small**: under 50 people and up to 10 million euro | No chapter on platforms `acts/eu-platforms-ai-health/DSA/19(1)`, no tracing of sellers `acts/eu-platforms-ai-health/DSA/29(1)`, no internal complaint system for business users `acts/eu-platforms-ai-health/P2B/11(5)` |
| **Medium and larger**, in the sectors listed | Security duties of NIS2 `acts/eu-platforms-ai-health/NIS2/2(1)` |
| **Under 250 people** | Until 17 January 2027 the exemption from the record of processing is almost empty: regular use of data is not «occasional» `acts/eu-privacy/GDPR/30(5)-(current-text)` |
| **Under 1,000 people**, from 18 January 2027 | A record only of the risky uses `acts/eu-privacy/regulation-eu-2026-2835-amending/1(2)-new-GDPR-30(5)` |

Partner and linked companies count. **Small does not mean exempt**: reasons, notices, rights, contracts, consents, cookies and consumer rights have no size.

## 6. What do I do?

| If you are | Look at |
|---|---|
| **A shop, goods** | Withdrawal in 14 days `acts/eu-consumer/CRD/9(1)`, guarantee `acts/eu-consumer/SGD/10(1)-(3)`, discounts on the lowest price of 30 days `acts/eu-consumer/PID/6a(1)`, product safety and names of the maker `acts/eu-consumer/regulation-eu-2023-988-on/19(a)-(b)` |
| **A subscription, an app, a digital service** | Pay button `acts/eu-consumer/CRD/8(2)`, withdrawal function on the screen `acts/eu-consumer/CRD/11a(1)`, conformity and updates `acts/eu-consumer/DCD/8(1)(b)` `acts/eu-consumer/DCD/8(2)`, leaving and renewal: national law |
| **A gym, a studio, a club, a coach** | The rows above, plus injuries and certificates, which are health data `acts/eu-privacy/GDPR/9(1)`, minors ([ages](ages.md)), topic `memberships` of the country or state, photos, fingerprints at the door ([boxes and signatures](consents.md)) |
| **Health, wellness, sleep, cycle, mind** | Explicit consent `acts/eu-privacy/GDPR/9(2)(a)`, risk assessment, and the question «is it a medical device?». The answer is in what you say it is for `acts/eu-platforms-ai-health/MDR/2(1)` `acts/eu-platforms-ai-health/MDR/2(12)`: fitness and well-being are not `acts/eu-platforms-ai-health/MDR/Recital-19`, software that suggests rehabilitation exercises from a patient's data is, says the guidance `acts/eu-platforms-ai-health/MDCG-2019-11/Section-3.2` |
| **A pharmacy, a shop for sensitive things** | The order itself can be health data `acts/eu-privacy/C-21-23/operative-part-2` |
| **A marketplace** | Who sells, checks on the sellers, ranking explained `acts/eu-consumer/CRD/6a(1)(b)(d)` `acts/eu-platforms-ai-health/DSA/30(1)` `acts/eu-consumer/UCPD/7(4a)` |
| **A place where people publish** | Reports, reasons, contact points `acts/eu-platforms-ai-health/DSA/16(1)` `acts/eu-platforms-ai-health/DSA/17(1)` `acts/eu-platforms-ai-health/DSA/12(1)` |
| **Payments, credit, pay later** | Not without a specialist. A deferred payment without interest can stay outside the credit rules only on strict conditions `acts/eu-platforms-ai-health/directive-eu-2023-2225-consumer/2(2)(h)` |
| **Something with AI inside** | [Artificial intelligence](ai.md) |
| **Software or a connected object under your name** | Security for the whole life of the product `acts/eu-platforms-ai-health/CRA/13(1)` `acts/eu-platforms-ai-health/CRA/13(8)` |
| **A school product in the United States** | Student records `acts/us-federal/family-educational-rights-and/34-CFR-99.31(a)(1)(i)(B)` and children under 13 |
| **A health product in the United States** | HIPAA covers doctors and insurers, not every app `acts/us-federal/hipaa/45-CFR-160.102(a)`. The others fall under the FTC and the health data laws of the states |
| **Video in the United States** | Never tell others who watched what without a separate written yes `acts/us-federal/video-privacy-protection-act/18-U.S.C.-2710(b)(2)(B)` |

Not covered here, and you need a specialist: insurance, investments, gambling, travel packages, medicines, food supplements, alcohol and tobacco, telecoms, work contracts, tax.

## 7. Then

1. [What the software must do](../software.md), part by part.
2. [The documents](../documents-list.md) you need, and [how to write them](../documents.md).
3. [The strict officer](../dpo.md) goes through all of it.
4. A lawyer reads it. Always.
