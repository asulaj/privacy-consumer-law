# What do I need?

Answer the questions in order. Each yes adds duties, and each answer has the rule behind it: open it with `scripts/rules.py`. National law can add more: read the page of each country or state where you have customers.

## 1. Does this law reach me?

- **Company in the EU, product offered to people in the EU, or their behaviour there followed**: the GDPR applies, also to a company outside. One without an office in the EU usually has to name a representative there. {{P|3(2)}} {{P|27(1)}} {{P|27(2)}} European consumer law protects whoever you direct your business to. {{C|593/2008|6(1)}}
- **Customers in the United States**: federal law for nearly everybody, and state laws one by one, many with thresholds of people or revenue. {{U|FTC Act|15 U.S.C. 45(a)(1)}} Read the thresholds of each state in [the comparison of the states](../compare-us/comprehensive-privacy.md).
- **I only sell to companies**: consumer law mostly stays out {{C|2(1)}}, data protection does not: the people who work there are people. If your platform links businesses with consumers, you have duties to the businesses. {{X|2019/1150|1(2)}}
- **I only run the software for a customer**: you are a processor. A contract, instructions, security, help, deletion at the end. {{P|28(3)}} You are a controller for what you decide yourself, statistics and marketing included. {{P|28(10)}}

## 2. Always, for everybody in Europe

| You need | Because |
|---|---|
| A reason in law for each use of data | {{P|6(1)}} |
| A privacy notice that is true | {{P|13(1)}} |
| A contract with every company that handles data for you | {{P|28(3)}} |
| A way to answer people within a month | {{P|12(3)}} |
| A period after which each thing is deleted | {{P|5(1)}} |
| Security that fits the risk, and a plan for the day it fails | {{P|32(1)}} {{P|33(1)}} |
| A yes before anything that is not strictly necessary on the device | {{P|2002/58|5(3)}} |
| Your name, address and contact on the site | {{C|2000/31|5(1)(a)-(c)}} |

## 3. Do I need a data protection officer?

You must have one when **one** of these is true:

1. you are a public body {{P|37(1)(a)}};
2. your main activity watches people regularly and systematically, on a large scale {{P|37(1)(b)}};
3. your main activity handles health or other special data, or criminal records, on a large scale {{P|37(1)(c)}};
4. your country asks for more {{P|37(4)}}: read [the comparison, topic dpo](../compare-europe/dpo.md).

- **Large scale** has no number. People, amount and variety of data, duration, area. {{P|Data Protection Officers|2.1.3}} A hospital or a city transport card: yes. One doctor or one lawyer: no. {{P|Data Protection Officers|2.1.3 examples}}
- **Main activity**: what you live on. Paying your own staff is not one. {{P|Data Protection Officers|2.1.2}} A fitness app that builds plans on injuries, with many members, has health data at its centre: this is our reading, no authority wrote it.
- **A processor** can need one also when its small customers do not. {{P|Data Protection Officers|2.2}}
- **Write the answer down, also when it is no**, and look at it again when the product changes: the authorities advise it. {{P|Data Protection Officers|2.1}}
- **Who can do it**: an employee or somebody outside, who knows this law and is free to say no. Not the person who decides how data is used. {{P|37(5)}} {{P|37(6)}} {{P|38(6)}}
- If you give somebody that title without having to, all the rules on the officer apply to them. {{P|Data Protection Officers|2.1#2}}

An assistant like this one is not an officer. The page [dpo-decision](../documents/dpo-decision.md) helps you to write the answer.

## 4. Do I need a risk assessment (DPIA)?

Yes, **before you start**, when the risk is likely to be high. {{P|35(1)}} Always for: serious decisions made by profiling, special data on a large scale, public places watched on a large scale. {{P|35(3)}} Each country has a list. {{P|35(4)}} The authorities' rule of thumb: two of the nine signs are usually enough: scoring, automated decisions, monitoring, sensitive data, large
scale, crossing of datasets, vulnerable people, new technology, blocking a service. {{P|WP248|III.B.a}}

## 5. How big am I? Fewer duties for small companies

| Size | What changes |
|---|---|
| **Micro**: under 10 people and up to 2 million euro {{X|2003/361|Annex Art. 2(2)-(3)}} | No accessibility duties for services {{C|2019/882|4(5)}}, no chapter of the Digital Services Act on platforms {{X|2022/2065|19(1)}}, and what the next row says |
| **Small**: under 50 people and up to 10 million euro (for both rows: of turnover or of balance sheet) | No chapter on platforms {{X|2022/2065|19(1)}}, no tracing of sellers {{X|2022/2065|29(1)}}, no internal complaint system and no mediators for business users {{X|2019/1150|11(5)}} {{X|2019/1150|12(7)}}, no duty to hand over the data of connected objects {{X|2023/2854|7(1)}} |
| **Medium and larger**, in the sectors listed | Security duties of NIS2 {{X|2022/2555|2(1)}} |
| **Under 250 people** | Until 17 January 2027 the exemption from the record of processing is almost empty: regular use of data is not «occasional» {{P|2016/679|30(5) (current text)}} |
| **Under 1,000 people**, from 18 January 2027 | A record only of the uses likely to be of high risk, and of the main activity that makes an officer compulsory {{P|2026/2835|art 1(2), new GDPR 30(5)}} |

Partner and linked companies count. {{X|2003/361|Annex Art. 2(2)-(3)}} **Small does not mean exempt**: reasons, notices, rights, contracts, consents, cookies and consumer rights have no size.

## 6. What do I do?

| If you are | Look at |
|---|---|
| **A shop, goods** | Withdrawal in 14 days {{C|9(1)}}, guarantee {{C|2019/771|10(1), (3)}}, discounts on the lowest price of 30 days {{C|98/6|6a(1)}}, product safety and names of the maker {{C|2023/988|19(a)-(b)}} |
| **A subscription, an app, a digital service** | Pay button {{C|8(2)#2}}, withdrawal function on the screen {{C|11a(1)}}, conformity and updates {{C|2019/770|8(1)(b)}} {{C|2019/770|8(2)}}, leaving and renewal: national law |
| **A gym, a studio, a club, a coach** | The rows above, plus injuries and certificates, which are health data {{P|9(1)}}, minors ([ages](ages.md)), topic `memberships` of the country or state, photos, fingerprints at the door ([boxes and signatures](consents.md)): some authorities say no even when the member says yes |
| **Health, wellness, sleep, cycle, mind** | Explicit consent {{P|9(2)(a)}}, risk assessment, and the question «is it a medical device?». The answer is in what you say it is for {{X|2017/745|2(1)}} {{X|2017/745|2(12)}}: fitness and well-being are not {{X|2017/745|Recital 19}}, software that suggests rehabilitation exercises from a patient's data is, says the guidance {{X|MDCG 2019-11|Section 3.2}} |
| **A pharmacy, a shop for sensitive things** | The order itself can be health data {{P|C-21/23|operative part 2}} |
| **A marketplace** | Who sells, checks on the sellers, ranking explained {{C|6a(1)(b)(d)}} {{X|2022/2065|30(1)}} {{C|2005/29/EC|7(4a)}} |
| **A place where people publish** | Rules in the terms, reports, reasons, contact points {{X|2022/2065|14(1)}} {{X|2022/2065|16(1)}} {{X|2022/2065|17(1)}} {{X|2022/2065|12(1)}}. Platforms that are not micro or small: complaints, outside bodies, number of users {{X|2022/2065|20(1)-(2)}} {{X|2022/2065|21(1)}} {{X|2022/2065|24(2)}} |
| **Payments, credit, pay later** | Not without a specialist. A deferred payment without interest can stay outside the credit rules only on strict conditions {{X|2023/2225|2(2)(h)}} |
| **Something with AI inside** | [Artificial intelligence](ai.md) |
| **Software people install, or a connected object, under your name** | Today: report in 24 hours a flaw that somebody is using {{X|2024/2847|14(1)-(2)}}. From 11 December 2027: secure by design, and updates for the whole support period {{X|2024/2847|13(1)}} {{X|2024/2847|13(8)}} |
| **A connected object, or the app that makes it work** | Its users can get the data it makes, free, and pass them to others {{X|2023/2854|3(1)}} {{X|2023/2854|4(1)}} {{X|2023/2854|5(1)}} |
| **Software in the cloud for companies** | Customers can change provider and take their data: it goes in the contract {{X|2023/2854|25(1)}} {{X|2023/2854|25(2)(a)}} |
| **A school product in the United States** | Student records {{U|Family Educational|34 CFR 99.31(a)(1)(i)(B)}} and children under 13 |
| **A health product in the United States** | HIPAA covers doctors and insurers, not every app {{U|HIPAA|45 CFR 160.102(a)}}. The others fall under the FTC and the health data laws of the states |
| **A place where people publish, in the United States** | Intimate images published without consent go within 48 hours of the request {{U|TAKE IT DOWN|sec. 3(a)(1)-(2)}} {{U|TAKE IT DOWN|sec. 3(a)(3)}} |
| **Video in the United States** | Never tell others who watched what without a separate written yes {{U|Video Privacy|18 U.S.C. 2710(b)(2)(B)}} |

Not covered here, and you need a specialist: insurance, investments, gambling, travel packages, medicines, food supplements, alcohol and tobacco, telecoms, work contracts, tax.

## 7. Then

1. [What the software must do](../software.md), part by part.
2. [The documents](../documents-list.md) you need, and [how to write them](../documents.md).
3. [The strict officer](../dpo.md) goes through all of it.
4. A lawyer reads it. Always.
