# What must change before these documents are published

Paths are inside [tests/bad-shop](../../tests/bad-shop). "none" means nothing was found in the 10 files of the shop. The shop has no AI coach, account, deletion or email code at all, so those rows cannot be tested.

## Fix first (unsafe or unlawful today, whatever the documents say)

| The document says | The software today | What to do |
|---|---|---|
| We keep only a scrambled form of your password | The password is written to the log (`src/auth/signup.ts:3`), the email too (`:5`) | Remove both, purge existing logs, consider it a possible incident |
| Your data is protected | Certificate checks off (`src/auth/signup.ts:9`), clear-text traffic allowed (`android/AndroidManifest.xml:4`), email in an http URL (`src/auth/signup.ts:7`, the `${}` is inside plain quotes, so it also sends the literal text), session cookie without flags (`:6`) | HTTPS only, checks on, nothing personal in URLs, httpOnly/secure/sameSite |
| Nothing is said about other people's data | `seed/members.csv:2-4` has emails on real-looking domains and an IBAN | Replace with invented data on example domains; if real, remove from history and assess a breach |

## Consent, cookies, marketing

| The document says | The software today | What to do |
|---|---|---|
| The marketing box is empty; default is «no» | `marketingConsent @default(true)` (`prisma/schema.prisma:5`), ticked boxes (`web/index.html:6`, `web/banner.html:2`) | Default false, unticked; do not email anyone whose yes came from the default |
| Each yes is apart; the notice is never «accepted» | One box for terms, privacy and offers (`web/index.html:7`); «By continuing you agree» (`:8`) | Separate terms box, plain link to the notice |
| Each yes is stored with text, version, time, screen | No consent table (`prisma/schema.prisma`) | Add consent records and withdrawal |
| Nothing loads before the answer; both answers look the same | gtag loads at once (`web/index.html:2`), analytics and localStorage too (`web/banner.html:5-6`); big green accept, small reject link (`web/banner.html:3`) | Block until yes, equal buttons, settings to change later, one banner for all pages |
| Meta pixel only if yes | Marked `data-consent="ads"` (`web/index.html:3`); no code that reads the mark | Build and test the loader |
| Unsubscribe in every email | SendGrid in `package.json:1`, no unsubscribe | Link and suppression list |
| Saying no is neutral | «No thanks, I don't want to be healthy» (`web/index.html:9`) | «No thanks» |
| Google Fonts is not a recipient | Loaded from Google (`web/index.html:4`) | Serve the fonts yourselves |

## Health, age, AI

| The document says | The software today | What to do |
|---|---|---|
| Explicit yes before health data reach the coach | `HealthEntry` with no consent (`prisma/schema.prisma:7-12`) | Ask at first use; without yes, send nothing; withdrawal deletes |
| Age asked; parent for under 16 (DE) and for buying under 18 | No age anywhere (`src/auth/signup.ts:2-8`, `schema.prisma:1-6`) | Age step, refuse under 14, parent flow |
| Notice before the first answer, answers marked, road to a person | No chat code | Build it; send no name or email to OpenAI; set retention and no training by contract |
| Impact assessment before health data (lawyer part) | none | Write it before the coach goes live |

## Account, rights, retention

| The document says | The software today | What to do |
|---|---|---|
| «Delete account», «Download my data» | none | Build both; reach `User`, `HealthEntry` and every vendor |
| Periods for each kind of data | No end date, no job (`schema.prisma:1,7`) | Owner decides periods, a job enforces them; keep invoices 10 years |
| We email changes, keep old versions | none | Version store for notice and terms |
| Privacy notice | `docs/privacy-policy.md:3` names only Stripe | Replace with the new notice |
| Only what is used | Contacts permission (`android/AndroidManifest.xml:2`); camera text «Camera» (`ios/Info.plist:2`); location (`:3`); no PrivacyInfo file | Remove unused permissions, write a real purpose |
| Sentry gets technical data only | `package.json:1`, no configuration | Turn off IP, request bodies and user data where not needed |

## Selling

| The document says | The software today | What to do |
|---|---|---|
| Button «Order with obligation to pay» (IT, DE words) | «Continue» (`src/checkout/Paywall.tsx:8`) | Exact words; summary of price, length, renewal and exit above it |
| 120 euro a year, 14 days free | `stripe.subscriptions.create({ customer })` with no price, trial or consent (`Paywall.tsx:11`) | Set yearly price and 14-day trial; authenticate the first card payment |
| Nothing is pre-selected, no other cost | Insurance ticked and fixed at yes (`Paywall.tsx:2,6`), gift box (`:7`) | Remove the insurance, or unticked with its own terms and a lawyer on insurance rules |
| No reduction or scarcity claimed | Struck-through price (`Paywall.tsx:4`), «Only {left} left!» (`:5`) | Remove both |
| Renewal notice 30 days before (IT) | none | Job and email, with proof of sending |
| Germany: open-ended after year one, one month, pro-rata refund | none | Billing that can stop mid-year and refund |
| «Cancel your contract here» / «Disdici il contratto qui» / «Verträge hier kündigen» | none | Public two-step page with confirmation email |
| Withdrawal button and receipt | none | «withdraw from contract here» / «recedere dal contratto qui» / «Vertrag widerrufen», then «conferma recesso» / «Widerruf bestätigen», email with date and time, refund job |
| Confirmation email with terms and form | none | Send before the service starts |
| Italy: separate approval of onerous clauses | none | A screen of its own that recalls renewal and suspension, approved with a code by SMS or email; keep the logs. The lawyer confirms |
| Company details always visible | none (`web/index.html`, `web/banner.html`) | Footer and imprint page with VAT on the home page |
| No EU dispute platform | Link to it (`web/index.html:10`) | Remove |
| Terms in Italian and German | Only English drafts; pages in English (`web/banner.html:1`) | Translate; Italian is required by law |
| Usable by everyone | Not checked | Check accessibility; 14 staff and turnover unknown, so the small-company exemption is unconfirmed |
