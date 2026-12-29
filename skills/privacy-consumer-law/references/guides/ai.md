# Artificial intelligence

What the AI Act asks of an ordinary company that uses or sells something with AI, today and later. **Law** cites a rule you can open with `scripts/rules.py`. **Practice** is our advice, not law. For the United States read `ai` in the page of the state.

## In one minute

- Most AI features are **not high-risk**: chatbots, recommendations, summaries, workout or diet advice.
- What almost everybody must do **today**: respect the bans, help staff understand the tools, say «this is AI», mark what the AI generates, label deep fakes.
- What was postponed: the duties on high-risk systems. **2 December 2027** for the uses of Annex III, **2 August 2028** for AI inside regulated products. [AIAct 113(c)](../acts/eu-ai-act.md#aiact-113-c)
- **The GDPR applies on top.** The AI Act gives no permission to use personal data. [AIAct 2(7) and 2(9)](../acts/eu-ai-act.md#aiact-2-7-and-2-9)
- Your own words count: if your marketing or instructions present the product as fit for hiring, grading or credit, it can become high-risk. [AIAct 3(12)](../acts/eu-ai-act.md#aiact-3-12) [AIAct 6(2)](../acts/eu-ai-act.md#aiact-6-2)

## 1. Is it AI?

It is an AI system when it infers from what it receives how to produce predictions, content, recommendations or decisions. [AIAct 3(1)](../acts/eu-ai-act.md#aiact-3-1) Fixed rules written by people, sorting a table, a calculation: no. [AIAct-recitals recital 12](../acts/eu-ai-act.md#aiact-recitals-recital-12) [Guidelines-definition section 5.2, paragraphs 46 to 49](../acts/eu-ai-act.md#guidelines-definition-section-5-2-paragraphs-46-to-49)

## 2. Who are you?

| You… | You are | Why |
|---|---|---|
| sell or offer a product with AI under your name, also free, also when somebody else built it for you | **provider** of the system | [AIAct 3(3)](../acts/eu-ai-act.md#aiact-3-3) |
| call the model of another company inside your product | **provider** of your system, **not** of the model | [AIAct 3(68)](../acts/eu-ai-act.md#aiact-3-68) |
| build a chatbot, or have it built, and run it under your own brand | its **provider** too | [Guidelines-Art50 section 2, paragraph 11](../acts/eu-ai-act.md#guidelines-art50-section-2-paragraph-11) |
| use somebody else's tool for your work | **deployer**: the company, not the employee | [AIAct 3(4)](../acts/eu-ai-act.md#aiact-3-4) [Guidelines-Art50 section 2, paragraph 14](../acts/eu-ai-act.md#guidelines-art50-section-2-paragraph-14) |
| build a tool that only your company uses | both | [AIAct 3(11)](../acts/eu-ai-act.md#aiact-3-11-read-with-art-3-3-and-3-4) |
| put your name on a high-risk system, change it deeply, or give a normal one a high-risk purpose | its **provider**, with all the duties (from 2 December 2027) | [AIAct 25(1)(a)](../acts/eu-ai-act.md#aiact-25-1-a) [AIAct 25(1)(b)](../acts/eu-ai-act.md#aiact-25-1-b) [AIAct 25(1)(c)](../acts/eu-ai-act.md#aiact-25-1-c) |
| retrain a general model with more than a third of its original computing power | provider of the **model**, for your change | [Guidelines-models section 3.2, paragraph 60](../acts/eu-ai-act.md#guidelines-models-section-3-2-paragraph-60) |

Outside the EU? The act applies if you sell there, or if the result is used there. [AIAct 2(1)(a)](../acts/eu-ai-act.md#aiact-2-1-a) [AIAct 2(1)(b) and (c)](../acts/eu-ai-act.md#aiact-2-1-b-and-c)

## 3. Never

These are banned now. The fine goes up to 35 million euros or 7 % of worldwide turnover. [AIAct 99(3)](../acts/eu-ai-act.md#aiact-99-3)

| Banned | In a product, it looks like |
|---|---|
| Manipulating or deceiving people into a decision they would not have taken, with significant harm [AIAct 5(1)(a)](../acts/eu-ai-act.md#aiact-5-1-a) | Not ordinary persuasion: clear recommendations based on choices the user controls are fine [Guidelines-bans paragraph 128](../acts/eu-ai-act.md#guidelines-bans-5-1-a-and-50-guidelines-on-prohibited-practices-paragraph-128) |
| Exploiting age, disability or poverty, with significant harm [AIAct 5(1)(b)](../acts/eu-ai-act.md#aiact-5-1-b) | A game that studies each child and builds addictive rewards [Guidelines-bans section 3, paragraph 105](../acts/eu-ai-act.md#guidelines-bans-section-3-paragraph-105) |
| Reading the emotions of workers or students from face, voice, heartbeat, except for medical or safety reasons [AIAct 5(1)(f)](../acts/eu-ai-act.md#aiact-5-1-f) | Voice analysis of the staff in a call centre [Guidelines-bans section 7, paragraph 254](../acts/eu-ai-act.md#guidelines-bans-section-7-paragraph-254); «stress monitoring» sold as wellbeing [Guidelines-bans section 7, paragraph 256 and following](../acts/eu-ai-act.md#guidelines-bans-section-7-paragraph-256-and-following) |
| Scoring people for their behaviour, and then treating them badly in another field, or out of proportion [AIAct 5(1)(c)](../acts/eu-ai-act.md#aiact-5-1-c) | A «reliability» score taken from one service to another |
| Guessing religion, politics, union, sex life or origin from the body [AIAct 5(1)(g)](../acts/eu-ai-act.md#aiact-5-1-g) | A camera that sorts visitors |
| Predicting who will commit a crime from a profile alone [AIAct 5(1)(d)](../acts/eu-ai-act.md#aiact-5-1-d) | A «thief score» for customers, with no fact behind it |
| Collecting faces from the internet or cameras to build a database [AIAct 5(1)(e)](../acts/eu-ai-act.md#aiact-5-1-e) | «Find this person» trained on scraped photos |
| Naked or sexual images of a real person without consent, and any of children [AIAct 5(1)(ba)](../acts/eu-ai-act.md#aiact-5-1-ba) [AIAct 5(1)(bb)](../acts/eu-ai-act.md#aiact-5-1-bb) | An image generator without filters: you answer for what it foreseeably produces [AIAct 5(1a)](../acts/eu-ai-act.md#aiact-5-1a) |

One more ban concerns the police: live face recognition in public places, with narrow exceptions. [AIAct 5(1)(h)](../acts/eu-ai-act.md#aiact-5-1-h)

## 4. High-risk: is your feature on the list?

| Feature | High-risk? | Law |
|---|---|---|
| Screening CVs, ranking candidates, targeted job ads | **Yes** | [AIAct Annex III, point 4(a)](../acts/eu-ai-act.md#aiact-annex-iii-point-4-a) |
| Shifts or tasks given from behaviour or performance; watching and rating workers | **Yes**. Not when it uses only declared availability (draft guidelines) | [AIAct Annex III, point 4(b)](../acts/eu-ai-act.md#aiact-annex-iii-point-4-b) [DRAFT-high-risk paragraph 272](../acts/eu-ai-act.md#draft-high-risk-annex-iii-point-4-b-draft-guidelines-paragraph-272) |
| Marks, admissions, watching exams | **Yes**. Not a tutor that students choose and that only gives feedback (draft guidelines) | [AIAct Annex III, points 3(a) and 3(c)](../acts/eu-ai-act.md#aiact-annex-iii-points-3-a-and-3-c) [AIAct Annex III, point 3(b)](../acts/eu-ai-act.md#aiact-annex-iii-point-3-b) [AIAct Annex III, point 3(d)](../acts/eu-ai-act.md#aiact-annex-iii-point-3-d) [DRAFT-high-risk paragraphs 224 and 225](../acts/eu-ai-act.md#draft-high-risk-annex-iii-point-3-b-draft-guidelines-paragraphs-224-and-225) |
| Credit score, price of a life or health insurance | **Yes**. Not the search for financial fraud | [AIAct Annex III, point 5(b)](../acts/eu-ai-act.md#aiact-annex-iii-point-5-b) [AIAct Annex III, point 5(c)](../acts/eu-ai-act.md#aiact-annex-iii-point-5-c) |
| Reading emotions, anywhere | **Yes** where it is not banned; draft guidelines include a watch that follows the mood of its owner | [AIAct Annex III, point 1(c)](../acts/eu-ai-act.md#aiact-annex-iii-point-1-c) [AI-Service-Desk 5(1)(f), 50(3) and Annex III, point 1(c)](../acts/eu-ai-act.md#ai-service-desk-5-1-f-50-3-and-annex-iii-point-1-c) |
| A face that opens the door | Only when it identifies people at a distance. Somebody who steps up to a reader is different. The GDPR is strict in both cases | [AIAct 3(41)](../acts/eu-ai-act.md#aiact-3-41-read-with-annex-iii-point-1-a) |
| Age estimated from a face | No (draft guidelines), but you must tell people | [DRAFT-high-risk paragraph 170#2](../acts/eu-ai-act.md#draft-high-risk-annex-iii-point-1-b-draft-guidelines-paragraph-170-2) |
| Medical device with AI | Often yes, by class | [MDCG-2025-6 6(1); MDCG table 1](../acts/eu-ai-act.md#mdcg-2025-6-6-1-mdcg-table-1) |
| Customer chatbot | No | [Guidelines-Art50 paragraph 30](../acts/eu-ai-act.md#guidelines-art50-50-1-guidelines-section-on-article-50-1-paragraph-30) |
| Workout, diet or wellbeing adviser | Not on the list. Health data stay under the GDPR | [MDCG-2019-11 medical device guidance, section 3.1](../acts/eu-ai-act.md#mdcg-2019-11-medical-device-guidance-section-3-1-read-with-annex-iii-and-art-50-1) |
| Recommending products or content | No | [Guidelines-bans paragraph 128](../acts/eu-ai-act.md#guidelines-bans-5-1-a-and-50-guidelines-on-prohibited-practices-paragraph-128) |

There is a way out for a system on the list that only does a small preparatory task. [AIAct 6(3)(a) to (d)](../acts/eu-ai-act.md#aiact-6-3-a-to-d) It never works when the system **profiles** people. [AIAct 6(3), last subparagraph](../acts/eu-ai-act.md#aiact-6-3-last-subparagraph) A provider who takes it writes down why before the release, and registers. [AIAct 6(4)](../acts/eu-ai-act.md#aiact-6-4) All this starts on 2 December 2027. [AIAct 113(c)](../acts/eu-ai-act.md#aiact-113-c) A person who presses «OK» at the end does not
change the class: see the opinions under `role` in [the AI Act](../acts/eu-ai-act.md).

## 5. What to do today

| Do | When it is done | Law |
|---|---|---|
| **Say that it is AI** | A clear sentence at the first message or before the first word of a voice agent. Not in the terms, not only the word «assistant» | [AIAct 50(1)](../acts/eu-ai-act.md#aiact-50-1) [Guidelines-Art50 paragraph 38](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-1-paragraph-38) |
| Say it again | For children, health advice, AI companions | [Guidelines-Art50 paragraph 40](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-1-paragraph-40) |
| **An agent that writes, books or buys for a user** | It says that it is an AI and for whom it acts | [Guidelines-Art50 paragraph 31](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-1-paragraph-31) |
| **Mark what you generate** (image, sound, video, text) | The file carries a mark that a machine reads, and there is a way to check it. You can rely on the mark of the model maker if you can show that it works | [AIAct 50(2)](../acts/eu-ai-act.md#aiact-50-2) [Guidelines-Art50 paragraph 70](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-2-paragraph-70) [Guidelines-Art50 paragraph 74](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-2-paragraph-74) |
| No mark needed | Spelling, translation, transcription; code; labels and alt text; ranking what already exists | [Guidelines-Art50 paragraphs 90 to 92](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-2-paragraphs-90-to-92) [Guidelines-Art50 paragraphs 65 to 68](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-2-paragraphs-65-to-68) |
| **Label a deep fake** you publish | People see or hear it. The invisible mark is not enough. It covers invented people, places and a product shown better than it is | [AIAct 50(4), first subparagraph](../acts/eu-ai-act.md#aiact-50-4-first-subparagraph) [Guidelines-Art50 paragraph 117](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-4-paragraph-117) [Guidelines-Art50 3(60) and 50(4); guidelines, section 6.1.1](../acts/eu-ai-act.md#guidelines-art50-3-60-and-50-4-guidelines-section-6-1-1) |
| **Label AI text on matters of public interest** (health, politics, consumer safety) | Not needed when a competent person really checked it and somebody answers for it | [AIAct 50(4), second subparagraph](../acts/eu-ai-act.md#aiact-50-4-second-subparagraph) [Guidelines-Art50 paragraph 134](../acts/eu-ai-act.md#guidelines-art50-section-on-article-50-4-paragraph-134) |
| Tell people that emotions or age are being read | A notice before it starts | [AIAct 50(3)](../acts/eu-ai-act.md#aiact-50-3) |
| **Help staff understand** the tools they use | They know the risks, such as invented answers. No certificate needed; keep a short record | [AIAct 4(1)](../acts/eu-ai-act.md#aiact-4-1) [FAQ-literacy question on documentation and certificates](../acts/eu-ai-act.md#faq-literacy-question-on-documentation-and-certificates) |

For the notices, the mark and the labels the fine goes up to 15 million euros or 3 % of worldwide turnover. [AIAct 99(4) and 99(5)](../acts/eu-ai-act.md#aiact-99-4-and-99-5)

## 6. Personal data in the prompt

The AI Act does not decide this: the GDPR does.

1. **A reason for each use.** Answering the user, improving your product and training a model are three purposes. [GDPR 5(1)](../acts/eu-privacy.md#gdpr-5-1) [GDPR 6(1)](../acts/eu-privacy.md#gdpr-6-1)
2. **Health data need an exception**, usually explicit consent, also inside a chat. [GDPR 9(1) and 9(2)](../acts/eu-ai-act.md#gdpr-9-1-and-9-2)
3. **The model supplier that works on your instructions is your processor**: you need the agreement, and you need to know whether it trains on your data and where it keeps them. [GDPR 28(3)](../acts/eu-privacy.md#gdpr-28-3) If it uses them for itself, it decides on its own and needs its own reason. [GDPR 28(10)](../acts/eu-privacy.md#gdpr-28-10) *Practice: choose the option «no training», and write down where you read it.*
4. **Tell people** in the notice who receives their text, in which country and for how long. [GDPR 13(1)](../acts/eu-privacy.md#gdpr-13-1) [GDPR 13(2)](../acts/eu-privacy.md#gdpr-13-2)
5. **Send less.** *Practice: remove names, emails and ids before the prompt; never put a whole profile «to be safe»; give prompts and answers an expiry date.* [GDPR 5(1)](../acts/eu-privacy.md#gdpr-5-1)
6. **Decisions with serious effects** are not left to the machine alone: contract, law or explicit consent, and a real person to talk to. [GDPR 22(1) to (3)](../acts/eu-ai-act.md#gdpr-22-1-to-3)
7. **A score counts as a decision** when whoever receives it relies strongly on it. [C-634-21 operative part](../acts/eu-privacy.md#c-634-21-operative-part)
8. **A model trained on personal data is not anonymous by default.** [EDPB-28-2024 executive summary and paragraph 34](../acts/eu-ai-act.md#edpb-28-2024-executive-summary-and-paragraph-34) If you take a model from others, expect to be asked what you checked. [EDPB-28-2024 executive summary and paragraph 129](../acts/eu-ai-act.md#edpb-28-2024-executive-summary-and-paragraph-129)

## 7. Who can use it at work

- A page that says which tools are allowed, which data never enter, who checks the results, who puts the label. *Practice.* No law asks for a document with this name: it shows that you did something. [FAQ-literacy question on an AI officer and governance board](../acts/eu-ai-act.md#faq-literacy-question-on-an-ai-officer-and-governance-board)
- From 2 December 2027, before a high-risk system enters the workplace, tell the workers and their representatives. [AIAct 26(7)](../acts/eu-ai-act.md#aiact-26-7) National labour law can ask for it now, and for more. [AIAct 2(11)](../acts/eu-ai-act.md#aiact-2-11)

## 8. If you are high-risk

From 2 December 2027. Provider, before the sale: risk management [AIAct 9](../acts/eu-ai-act.md#aiact-9), data checked for bias [AIAct 10(1)](../acts/eu-ai-act.md#aiact-10-1), technical file and logs [AIAct 11(1), 12(1) and 18(1)](../acts/eu-ai-act.md#aiact-11-1-12-1-and-18-1), instructions and human control [AIAct 13(1) and 14(1)](../acts/eu-ai-act.md#aiact-13-1-and-14-1), accuracy and security [AIAct 15(1)](../acts/eu-ai-act.md#aiact-15-1), quality system [AIAct 17(1)](../acts/eu-ai-act.md#aiact-17-1), conformity check, EU declaration, CE mark and registration [AIAct 16(f) to (i)](../acts/eu-ai-act.md#aiact-16-f-to-i).
Deployer: follow the instructions and give the control to a competent person [AIAct 26(1) and 26(2)](../acts/eu-ai-act.md#aiact-26-1-and-26-2), keep the logs six months [AIAct 26(6)](../acts/eu-ai-act.md#aiact-26-6), tell the people it decides about [AIAct 26(11)](../acts/eu-ai-act.md#aiact-26-11), and for credit, insurance and public services assess the impact on rights first [AIAct 27(1) and 27(3)](../acts/eu-ai-act.md#aiact-27-1-and-27-3).

**Not clear yet**: the articles on incident reports and on the right to an explanation, and the details of registration and conformity papers, are not among the postponed ones. The duty of the provider to do the last two starts on 2 December 2027. We found no official answer for the rest. [AI-Service-Desk 113(c)](../acts/eu-ai-act.md#ai-service-desk-113-c-read-with-art-6-49-73-and-86) That is a question for a lawyer.

## 9. Small companies

For small and medium companies and start-ups the highest fine is the **lower** of the two figures, not the higher. [AIAct 99(6) and 99(6a)](../acts/eu-ai-act.md#aiact-99-6-and-99-6a) Papers can be simpler. [AIAct 11(1), second subparagraph; art 62(2) and 63(1)](../acts/eu-ai-act.md#aiact-11-1-second-subparagraph-art-62-2-and-63-1) The bans and the transparency duties are the same for everybody. [AIAct 63(2)](../acts/eu-ai-act.md#aiact-63-2)

## Ask a lawyer

- when the feature touches hiring, workers, school, credit, insurance, health, faces, emotions or children;
- when you want to use the way out of article 6(3);
- when you want to train or retrain a model on data of your users.
