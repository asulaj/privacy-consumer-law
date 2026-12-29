# Artificial intelligence: what the software must do

Generated from tools/software.json: do not edit.

## Say that it is a machine

`ai-notice`

**Must**

- People who talk to a machine know it from the first moment, unless it is obvious. [AIAct 50(1)](../acts/eu-ai-act.md#aiact-50-1), [AIAct 50(5)](../acts/eu-ai-act.md#aiact-50-5)
- Whoever provides a system that generates text, images, sound or video marks the result so that a machine can recognise it. [AIAct 50(2)](../acts/eu-ai-act.md#aiact-50-2)
- A made or altered image, voice or video that looks real is labelled by the company that publishes it. [AIAct 50(4), first subparagraph](../acts/eu-ai-act.md#aiact-50-4-first-subparagraph), [AIAct 3(60)](../acts/eu-ai-act.md#aiact-3-60)
- Text made by AI that informs the public on matters of public interest says so, unless a person checked it and somebody answers for it. [AIAct 50(4), second subparagraph](../acts/eu-ai-act.md#aiact-50-4-second-subparagraph)
- Whoever is exposed to a system that reads emotions or sorts people by face or body is told. [AIAct 50(3)](../acts/eu-ai-act.md#aiact-50-3)

**How we would build it**

- The notice is in the first message, in the interface, readable by a screen reader. Not in the terms, not in a tooltip.
- Give the bot a name that does not sound like a colleague, and a road to a person.
- Keep a field «made by AI» with each content, from creation to publication, so that the label cannot get lost.

**Done when**

- Give the chat to somebody who knows nothing. Ask after one minute who was writing.

**Seen too often**

- «Anna from support is typing…»

The DPO asks: AI-3. National law: ai.

## What the model receives

`ai-data`

**Must**

- The provider of the model is a vendor like the others: contract, instructions, transfers, notice. If it uses your data to train its own models, for that it is not only your processor. [GDPR 28(3)](../acts/eu-privacy.md#gdpr-28-3), [GDPR 28(3)(a)](../acts/eu-privacy.md#gdpr-28-3-a), [GDPR 28(10)](../acts/eu-privacy.md#gdpr-28-10)
- Only the data that the request needs. [GDPR 5(1)](../acts/eu-privacy.md#gdpr-5-1), [GDPR 25(1)](../acts/eu-privacy.md#gdpr-25-1)
- Health data in a prompt is health data: explicit consent or another exception. [GDPR 9(1)](../acts/eu-privacy.md#gdpr-9-1), [GDPR 9(2)(a)](../acts/eu-privacy.md#gdpr-9-2-a)
- Take measures so that the people who use AI for you know enough about it. The law fixes no level. [AIAct 4(1)](../acts/eu-ai-act.md#aiact-4-1)

**How we would build it**

- One service of yours between the product and the model. It removes names and contacts, puts back what is needed in the answer, and records what kind of data left, never the text.
- Training on your data off, by contract and by setting. Shortest retention the provider offers.
- Text from users can contain orders for the model. It must never gain rights the user does not have.
- Try with invented people.

**Done when**

- Print the real prompt of each feature and read it aloud to the person it is about.
- Write an injury in a note: is it in the prompt?

**Seen too often**

- The whole user object, «so the answers are better».

The DPO asks: AI-5, VEND-4, AI-4. National law: ai.

## Know which AI you are using, and for what

`ai-risk`

**Must**

- Some uses are forbidden: harmful manipulation, exploiting weakness, social scoring, predicting crimes from a profile, faces collected in bulk from the web, reading emotions at work and at school (except for medical or safety reasons), sorting people by race, faith or orientation from their body, intimate images without consent, images of child abuse. [AIAct 5(1)(a)](../acts/eu-ai-act.md#aiact-5-1-a), [AIAct 5(1)(b)](../acts/eu-ai-act.md#aiact-5-1-b), [AIAct 5(1)(c)](../acts/eu-ai-act.md#aiact-5-1-c), [AIAct 5(1)(d)](../acts/eu-ai-act.md#aiact-5-1-d), [AIAct 5(1)(e)](../acts/eu-ai-act.md#aiact-5-1-e), [AIAct 5(1)(f)](../acts/eu-ai-act.md#aiact-5-1-f), [AIAct 5(1)(g)](../acts/eu-ai-act.md#aiact-5-1-g), [AIAct 5(1)(ba)](../acts/eu-ai-act.md#aiact-5-1-ba), [AIAct 5(1)(bb)](../acts/eu-ai-act.md#aiact-5-1-bb)
- Some are high-risk: hiring and managing workers, credit, education, biometrics and others. They bring heavy duties for who makes them and for who uses them, from 2 December 2027 for this list. [AIAct 113(c)](../acts/eu-ai-act.md#aiact-113-c), [AIAct 6(2)](../acts/eu-ai-act.md#aiact-6-2), [AIAct Annex III, point 4(a)](../acts/eu-ai-act.md#aiact-annex-iii-point-4-a), [AIAct Annex III, point 5(b)](../acts/eu-ai-act.md#aiact-annex-iii-point-5-b), [AIAct Annex III, point 3(b)](../acts/eu-ai-act.md#aiact-annex-iii-point-3-b)
- From the same day: put your name on somebody else's high-risk system, or turn an ordinary one to a high-risk use, and you become its provider. [AIAct 25(1)(a)](../acts/eu-ai-act.md#aiact-25-1-a), [AIAct 25(1)(c)](../acts/eu-ai-act.md#aiact-25-1-c)

**How we would build it**

- A register: feature, purpose in one sentence, model, who provides it, whom it affects, the point of the act read, the answer, date and name.
- The purpose is also limited in the instructions, in the interface and in the terms. What you write there decides the category.
- Keep inputs, version, output and human decision for what matters to a person.

**Done when**

- For each AI feature somebody can say in one minute why it is not forbidden and not high-risk.

**Seen too often**

- «We only call an API»: true for the model, false for what you do with the answer.

The DPO asks: AI-1, AI-2. National law: ai.
