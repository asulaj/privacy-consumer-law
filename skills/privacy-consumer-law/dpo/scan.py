#!/usr/bin/env python3
"""Read a whole repository the way a hostile data protection officer would.

  python3 scan.py [folder]                 report on the screen
  python3 scan.py [folder] --json out.json also write every finding, for gate.py
  python3 scan.py [folder] --since main    only files changed since a git ref (for a pull request)
  python3 scan.py [folder] --fail-on red   exit 1 when something red is found (red | amber | never)

red    the code shows something the law forbids unless the team proves otherwise
amber  somebody must explain this line
fact   goes in the register, the notice or the processor list
A clean scan proves nothing: it only means that these patterns were not there. Nothing is sent anywhere, values that look
personal or secret are masked. Standard library only, Python 3.8+.
"""
import argparse
import collections
import concurrent.futures
import functools
import itertools
import json
import os
import pathlib
import re
import subprocess
import sys
import threading
import time

try:
    from re import _parser as regex_parser  # Python 3.11 and newer
except ImportError:
    import sre_parse as regex_parser

HERE = pathlib.Path(__file__).resolve().parent
VENDORS = json.loads((HERE / "vendors.json").read_text(encoding="utf-8"))
CONSENT_FIRST = set(VENDORS["consent_first"])

SKIP_DIRS = {".git", "node_modules", "Pods", "Carthage", "vendor", "dist", "build", ".next", ".nuxt", "out", "target", "DerivedData", ".gradle", ".venv",
             "venv", "__pycache__", ".dart_tool", "coverage", ".turbo", ".cache", ".build", "bower_components"}
CODE = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro", ".py", ".rb", ".php", ".java", ".kt", ".kts", ".swift", ".m", ".mm", ".go", ".rs",
        ".cs", ".dart", ".scala", ".ex", ".exs", ".erb", ".blade", ".twig", ".html", ".htm", ".hbs", ".ejs", ".pug", ".liquid", ".njk", ".mjml", ".prisma", ".sql", ".graphql"}
TEXT = CODE | {".json", ".yml", ".yaml", ".toml", ".xml", ".plist", ".xcprivacy", ".entitlements", ".gradle", ".properties", ".env", ".ini", ".cfg", ".conf", ".md",
               ".mdx", ".txt", ".csv", ".tsv", ".strings", ".xcstrings", ".arb", ".po", ".lock", ".resolved", ".podspec", ".tf", ".sh", ".rst"}
MARKUP = {".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".html", ".htm", ".hbs", ".ejs", ".erb", ".blade", ".twig", ".php", ".liquid", ".njk", ".mjml", ".pug"}
MANIFESTS = {"package.json", "podfile", "package.swift", "package.resolved", "build.gradle", "build.gradle.kts", "libs.versions.toml", "requirements.txt", "pyproject.toml",
             "pipfile", "composer.json", "gemfile", "pubspec.yaml", "go.mod", "cargo.toml", "project.pbxproj", "podfile.lock"}
MAX_BYTES = 1_500_000


def words_needed(pattern, flags):
    """What a text must contain, in lower case, before the pattern can match: a word, ("all", …) or ("any", …). None when it cannot be told."""
    def together(how, nodes):
        nodes = list(dict.fromkeys(nodes))
        return nodes[0] if len(nodes) == 1 else (how, *nodes)

    def read(parts):
        found, run = [], ""
        for kind, value in [*parts, ("END", None)]:
            kind = str(kind)
            if kind == "LITERAL":
                run += chr(value).lower()
                continue
            if len(run) > 1:
                found.append(run)
            run, inside = "", None
            if kind == "SUBPATTERN":
                inside = read(value[-1])
            elif kind == "BRANCH":
                branches = [read(one) for one in value[1]]
                inside = together("any", branches) if all(branches) else None
            elif kind in ("MAX_REPEAT", "MIN_REPEAT") and value[0] >= 1:
                inside = read(value[2])
            if inside:
                found.append(inside)
        return together("all", found) if found else None

    try:
        return read(regex_parser.parse(pattern, flags))
    except Exception:  # an unknown Python: every pattern is then simply tried
        return None


def contains(low, need):
    if isinstance(need, str):
        return need in low
    test = all if need[0] == "all" else any
    return test(contains(low, one) for one in need[1:])


LAST = ["", ""]


def lowered(text):
    if len(text) < 2000:
        return text.lower()
    if text is not LAST[0]:
        LAST[:] = [text, text.lower()]
    return LAST[1]


class Look:
    """A pattern that is tried only when one of the words it needs is in the text. Most files have none, and looking for a word is far cheaper than a pattern."""

    def __init__(self, pattern, flags=0):
        self.regex = re.compile(pattern, flags)
        self.words = words_needed(pattern, flags)

    def possible(self, text):
        return self.words is None or contains(lowered(text), self.words)

    def search(self, text, *place):
        return self.regex.search(text, *place) if self.possible(text) else None

    def match(self, text):
        return self.regex.match(text)

    def finditer(self, text):
        return self.regex.finditer(text) if self.possible(text) else iter(())


look = functools.lru_cache(maxsize=None)(Look)


TEST_PATH = Look(r"(^|/)(tests?|testing|androidTest|(?-i:\w+Tests)|__tests__|specs?|e2e|fixtures?|mocks?|__mocks__|testdata|examples?|cypress|playwright|src/debug)(/|$)|\.(test|spec|stories|fixture)\.|[_-]test\.|Tests?\.(swift|kt|java)$", re.I)
DOC_PATH = Look(r"\.(md|mdx|rst|txt)$", re.I)
DOC_FOLDER = Look(r"^(?:(?!src/)[^/]+/)*(?:docs?|documentation|mockups?|wireframes?|prototypes?|\.agents|\.claude|\.codex|\.cursor|\.github)/", re.I)
# a line that compares an address with a name, or a list of names: it recognises a link, nothing is loaded
ONLY_RECOGNISED = re.compile(r"\.(?:host(?:name)?|origin)\b|\bhost(?:name)?\.(?:includes|endsWith|startsWith|contains|hasSuffix)\(|^\s*[\"'](?:https?://)?[\w.-]+[\"'],?\s*$")
LEGAL_TEXT = Look(r"(?:privacy|legal|terms|informativa|notice)[^/]*\.(?:json|ya?ml|xml|strings|html?)$", re.I)
DATA_PATH = Look(r"\.(csv|tsv|sql|json|ya?ml|txt)$", re.I)

CONSENT_WORD = Look(r"consent|consens|newsletter|marketing|promo(?!te)|offer(?!ing)|offert|opt[_-]?in|partner|third[ _-]?part|terze parti|profil(?:ing|azione)|tracking|analytics|"
                          r"terms|privacy|informativa|datenschutz|einwillig|werbung|consentement|publicit|consentimiento|publicidad|zustimm|nieuwsbrief|zgod", re.I)
OPTIONAL_COST = Look(r"insurance|assicuraz|donat|donaz|add[_-]?on|extra|warranty|garanzia|protection|upgrade|versicherung|assurance|seguro", re.I)
CONSENT_FIELD = r"[A-Za-z_]*(?:marketing|newsletter|promo|consent|opt_?in|profiling|tracking|analytics|advertis|third_?party|partner_?share|share_?with|personali[sz]ed_?ads)[A-Za-z_]*"
CONSENT_FIELD_RE = Look(r"\b(?!(?:can|could|may|supports?)(?-i:[A-Z_]))" + CONSENT_FIELD + r"\b", re.I)
STARTS_ON_YES = Look(r"@default\(true\)|(?<![A-Za-z])default\s*[=:(]\s*true|default=True|\bDEFAULT\s+(?:TRUE|1|'1'|'t')\b|useState(?:<\w+>)?\(\s*true\s*\)|mutableStateOf\(\s*true\s*\)|\bvar\s+\w+\s*(?::\s*Bool\s*)?=\s*true|:\s*Boolean\s*=\s*true", re.I)
NOT_A_CONSENT = Look(r"required|need|has_?asked|show|visible|loading|enabled_?feature|pending|is_?open", re.I)
CHECKBOX = Look(r"<(input\b|(?:[A-Z]\w*)?(?:Checkbox|Switch|Toggle)\b|mat-checkbox\b|ion-(?:checkbox|toggle)\b)")
TICKED = Look(r"\bdefault(?:Checked|Value)\b(?!\s*=\s*\{?\s*(?:false|[a-z]\w*[.\w]*\s*\}))|(?::|\[)?\bchecked\]?\s*=\s*(?:[\"']?(?:true|checked)[\"']?|\{\s*true\s*\})")
TICKED_BARE = Look(r"(?<![:\w@\[.-])checked(?!\s*=)(?=[\s/>])")

PERSONAL = {
    "online": r"ip_?address|ip_?addr|user_?agent|device_?id|advertising_?id|idfa|push_?token|fcm_?token|session_?id|fingerprint_?id",
    "contact": r"e_?mail|phone|mobile_?number|telephone|telefono|cellulare|address|indirizzo|street|postal_?code|zip_?code|whatsapp",
    "identity": r"first_?name|last_?name|full_?name|surname|cognome|nickname|username|birth|dob|date_?of_?birth|data_?nascita|gender|sesso|nationality|avatar|photo|picture|selfie|signature",
    "official number": r"ssn|social_?security|tax_?code|fiscal_?code|codice_?fiscale|passport|id_?card|driver_?licen[cs]e|national_?id|vat_?number|partita_?iva",
    "money": r"iban|bic|card_?number|card_?last4|bank_?account|salary|stipendio|income",
    "position": r"latitude|longitude|geo_?location|gps|last_?location|geo_?point",
    "SPECIAL": r"health|medical|disease|diagnos|injur|infortun|allerg|medication|farmac|pregnan|gravidanz|disabilit|heart_?rate|blood|glucose|body_?fat|body_?weight|weight_?kg|peso_?corporeo|menstru|"
               r"cycle_?phase|sleep_?(?:hours|quality|minutes)|calorie|certificato_?medico|medical_?certificate|religio|ethnic|sexual|orientation_sex|political|trade_?union|biometr|face_?(?:id|print|embedding|template)|finger_?print_?(?:template|image|scan)|genetic|dna",
    "CHILD": r"guardian|parent_?(?:name|email|phone|id|consent)|genitore|tutore|minor_|is_?minor|child_?(?:name|age)|under_?age",
    "secret": r"password|passwd|pin_?code|secret|access_?token|refresh_?token|api_?key|otp",
}
PERSONAL_RE = {kind: Look(r"(?:^|_)(?:" + words + (r")[a-z]*(?:_|\d|$)" if kind == "SPECIAL" else r")s?(?:_|\d|$)")) for kind, words in PERSONAL.items()}
END_DATE = Look(r"delet|expir|retention|anonymi|purge|erased?|scaden|keep_?until|ttl", re.I)
ERASE_PATH = Look(r"delet|eras|anonym|purge|retention|forget|clean_?up|prune|gdpr|dsar|account.?clos|right.?to", re.I)
EXPORT_PATH = Look(r"export|takeout|portab|gdpr|dsar|data.?request|download.?(?:my|user).?data", re.I)

LOG_CALL = Look(r"(?:console\.(?:log|info|warn|error|debug|trace)|\blog(?:ger|ging)?\.(?:\w+)|\bLog\.[dewiv]|\bTimber\.\w+|\bNSLog|\bos_log|\bprint(?:ln|f)?|\bfmt\.Print\w*|System\.out\.print\w*|"
                      r"\bRails\.logger\.\w+|\berror_log|\bvar_dump|\bSentry\.capture\w+|(?<!fun )(?<!func )(?<!function )\btrack(?:Event)?|\blogEvent|\b(?:posthog|analytics|mixpanel|amplitude|umami|plausible)\w*\??\.(?:capture|identify|register))\s*\(")
ONLY_A_TEST = re.compile(r"!+[\w.]+|[\w.]+\s*\?(?![.?:])|\b(?:has|is|no|missing)(?=[A-Z_])\w+")
LOG_SECRET = Look(r"\b\w*(?:password|passwd|secret|access_?token|refresh_?token|api_?key|authorization|card_?number|cvv|iban|codice_?fiscale|fiscal_?code|ssn|diagnos\w*|medical\w*|health\w*|otp)\b", re.I)
LOG_PERSON = Look(r"\b(?:\w*\.)?(?:e_?mail|user_?email|phone\w*|address|birth\w*|dob|first_?name|last_?name|full_?name|surname|ip_?address|latitude|longitude|push_?token)\b", re.I)
LOG_WHOLE = Look(r"\b(?:req(?:uest)?\.(?:body|headers|user|cookies)\b(?!\s*\??\.)|ctx\.request|JSON\.stringify\((?:user|member|customer|patient|client|req)\b)", re.I)

URL_PERSON = Look(r"[?&](?:e?mail|email_?address|phone|tel|password|pwd|token|access_token|first_?name|last_?name|name|dob|birth\w*|ssn|cf|codice_?fiscale|iban|lat|lng)=(?:\$\{|\"\s*\+|'\s*\+|\\\(|%s|\{|<%|\$)", re.I)
ROUTE_PERSON = Look(r"(?:@(?:Get|Post|Put|Patch|Delete)\(|\.(?:get|post|put|patch|delete)\(|path\(|route\()\s*[\"'`][^\"'`]*[:{<](?:e?mail|phone|ssn|cf|codice_?fiscale|birth\w*)\b", re.I)

SECRETS = [("private key", Look(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY(?: BLOCK)?-----(?:\\n|\s)+[A-Za-z0-9+/=]{40,}")), ("Stripe live key", Look(r"\b[sr]k_live_[0-9A-Za-z]{16,}")),
           ("AWS access key", Look(r"\bAKIA[0-9A-Z]{16}\b")), ("GitHub token", Look(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")), ("Slack token", Look(r"\bxox[abprs]-[0-9A-Za-z-]{20,}")),
           ("Anthropic key", Look(r"\bsk-ant-[A-Za-z0-9_-]{30,}")), ("OpenAI key", Look(r"\bsk-(?:proj-)?[A-Za-z0-9]{40,}"))]

GOOGLE_KEY = Look(r"\bAIza[0-9A-Za-z_-]{35}\b")

PRIVACY_NAME = (r"privacy (?:policy|notice|statement)|privacy|informativa(?: sulla)?(?: privacy)?|datenschutz(?:erklärung|bestimmungen|hinweise)?|politique de confidentialité|política de privacidad|"
                r"política de privacidade|privacyverklaring|privacybeleid|polityk[aęi] prywatności")
YES = r"accept|agree|allow|accetta|consenti|akzeptier|zustimmen|accepter|autoriser|aceptar|permitir|aceitar|akkoord|accepteren|akceptuj"
NO = r"reject|refuse|decline|deny|only necessary|necessary only|rifiuta|solo necessari|ablehnen|nur notwendige|refuser|continuer sans|rechazar|recusar|rejeitar|weiger|odrzu"
BIG_YES = Look(rf"<button\b[^>]*>\s*(?:<[^>]+>\s*)*(?:{YES})", re.I)
SMALL_NO = Look(rf"<(?:a|Link|span)\b[^>]*>\s*(?:<[^>]+>\s*)*(?:{NO})", re.I)
COOKIE_WORD = Look(r"cookie|traceur|tracking", re.I)
ACCEPT = r"accept|agree|accetto|accetti|akzeptiere|stimme|einverstanden|accepte|acepto|aceito|akkoord|akceptuj"
TERMS_NAME = r"terms|conditions|t&c|termini|condizioni|\bAGB\b|nutzungsbedingungen|conditions générales|términos|termos|voorwaarden|regulamin"
PROMO_NAME = r"newsletter|marketing|promotion|offers|offerte|promozion|werbung|angebote|offres|publicit|ofertas|publicidad|aanbiedingen|marketingow"
ACCEPT_RE, TERMS_RE, PROMO_RE, PRIVACY_RE = (Look(r"(?<![\w-])(?:" + x + r")\w{0,5}(?![\w-])", re.I) for x in (ACCEPT, TERMS_NAME, PROMO_NAME, PRIVACY_NAME))
NOT_ACCEPTED = Look(r"\b(?:no|not|without|nothing to|senza|non|ohne|keine?|sans|pas|sin|sem|zonder|geen|bez|nie) (?:\w+ )?(?:accept|agree|accett|akzept|zustimm|einwillig|acept|aceit|akkoord|akcept|acceptance)|before you accept", re.I)
COMMENT = Look(r"\s*(?://|/?\*|#|<!--|--|import\b|from\b)")


def sentences(line):
    """The parts of a line that a person could read, without tags, names of variables or code."""
    plain = re.sub(r"</?[A-Za-z][^>]*>", " ", re.sub(r"[$#]?\{+[^{}]*\}+", " … ", line))
    plain = re.sub(r"[\"']?\b\w+[\"']?\s*:\s*(?=[\"'`])", " ", plain)
    return [part for part in re.split(r"[{}()=;]|\\n|\"\s*[:,]\s*\"", plain) if part.count(" ") >= 3 and not re.search(r"&&|\|\||\?[^?]*\w\.\w", part)]


IMPLIED = Look(r"\b(?:by (?:continuing|using|signing|registering|clicking|browsing|proceeding)|continuando|proseguendo|registrandoti|utilizzando|durch (?:die )?(?:nutzung|weitere)|en (?:continuant|poursuivant)|al (?:continuar|registrarte)|ao continuar)\b"
                     r"[^<\n]{0,160}\b(?:agree|consent|accept|accetti|acconsenti|stimm\w*|accept\w*|acept\w*|aceit\w*|consient\w*)", re.I)
SHAME = Look(r"\bno,? thanks?,? (?:i|we) (?:don'?t|hate|prefer|would rather|am not|'m not)|\bno,? grazie,? (?:non (?:mi|voglio|sono)|preferisco)|\bnein,? danke,? ich (?:will|möchte|bin)|\bnon merci,? je (?:ne|préfère)", re.I)
COUNT = r"(?:\d+|[$#]?\{+[^}\n]*\}+|%[ds@]|<[^>\n]*>[^<\n]*</\w+>)"
URGENCY = Look(r"\bonly " + COUNT + r" (?:\w+ )?(?:(?:left|remaining)(?! to (?:pay|go)| in (?:the|your|this) (?:package|plan|account|pack|bundle|subscription))|spots?|places?|seats?)|" + COUNT + r" people (?:are )?(?:viewing|looking|watching)|\boffer (?:ends|expires) in|\b(?:solo|ultimi) " + COUNT + r" (?:posti|pezzi)|"
                     r"\bpersone (?:stanno guardando|lo stanno)|\bl'?offerta (?:scade|termina) (?:tra|fra)|count_?down_?timer|\bnur noch " + COUNT + r" (?:\w+ )?(?:verfügbar|plätze|stück)|\bplus que " + COUNT + r" (?:places?|articles?|restant)", re.I)
CLOSED_ODR = Look(r"ec\.europa\.eu/consumers/odr", re.I)

CHECKOUT = Look(r"check_?out|pay_?wall|purchase|subscribe|subscription|payment|order_?(?:summary|review|confirm)|(?-i:[cC]art(?![a-z])|CART)|basket(?!b)|carrello|acquist|abbonament|pricing", re.I)
WEAK_LABEL = {"continue", "confirm", "next", "submit", "start", "start now", "start free trial", "start trial", "try for free", "try free", "get started", "sign up", "join", "join now", "subscribe",
              "register", "complete", "complete order", "place order", "order", "book", "book now", "go", "ok", "done", "activate", "continua", "conferma", "avanti", "invia", "inizia", "prova gratis",
              "inizia la prova gratuita", "iscriviti", "abbonati", "registrati", "completa", "ordina", "prenota", "attiva", "weiter", "bestätigen", "anmelden", "bestellen", "jetzt starten",
              "kostenlos testen", "abonnieren", "continuer", "confirmer", "valider", "s'abonner", "commander", "continuar", "confirmar", "suscribirse", "empezar"}
PAID_LABEL = Look(r"\bpay\b|\bbuy\b|purchase|obligation to pay|\bpaga|acquist|compra|ordine con obbligo|zahlungspflichtig|\bkaufen\b|\bzahlen\b|payer|acheter|obligation de paiement|\bpagar\b|betalen|kopen|zapłat|kup", re.I)
LABEL = Look(r"<(?:button|Button|[A-Z]\w*Button)\b[^>]*>\s*([^<>{}\n]{2,60}?)\s*</|(?:label|title|text|children|buttonText|cta)\s*[=:]\s*[\"'`]([^\"'`\n]{2,60})[\"'`]|\bButton\(\s*\"([^\"\n]{2,60})\"|\bText\(\s*(?:text\s*=\s*)?\"([^\"\n]{2,60})\"\s*\)")
WITHDRAW = Look(r"withdraw(?:al)? from (?:the |this |your )?contract|right of withdrawal|withdraw contract|recedi (?:dal|qui)|recesso|vertrag widerrufen|widerruf|rétractation|se rétracter|desistimiento|desistir del contrato|"
                      r"direito de livre resolução|ontbinden|herroeping|odstąpi", re.I)
CANCEL = Look(r"cancel_?(?:my_?|the_?|your_?)?(?:subscription|membership|plan|renewal)|subscription\.?cancel|cancelAtPeriodEnd|cancel_at_period_end|disdici|disdetta|kündig|résili|cancelar (?:la )?suscripción|unsubscribe_from_plan|manageSubscriptions", re.I)
RENEW_NOTICE = Look(r"renewal_?(?:reminder|notice|notification|email)|reminder_?(?:of_?)?renewal|upcoming_?(?:renewal|invoice)|invoice\.upcoming|avviso_?(?:di_?)?rinnovo|promemoria_?rinnovo|trial_?(?:ending|will_end|reminder)|trial_will_end", re.I)
RECURRING = Look(r"subscriptions?\.create|mode:\s*[\"']subscription|recurring|auto_?renew|autoRenew|\.autoRenewable|billing_?cycle|SubscriptionPlan|rinnovo automatico|automatic renewal", re.I)
OLD_PRICE = Look(r"compare_?at_?price|old_?price|original_?price|was_?price|previous_?price|list_?price|strike_?through|prezzo_?(?:pieno|originale|precedente)|line-through|(?:<s|<del|<strike)\b[^>]*>\s*(?:€|\$|\{)", re.I)
LOWEST = Look(r"lowest_?price|lowest.{0,20}30|30.{0,8}(?:days|giorni|tage|jours|días)|omnibus|price_?history", re.I)
ACCOUNT_DELETE = Look(r"delete_?(?:my_?|user_?|own_?)?account|account_?delet|deleteUser|delete_?user|remove_?account|elimina(?:re|zione)?_?(?:il_?|tuo_?)?(?:\s?)account|konto löschen|supprimer (?:mon|le) compte|close_?account", re.I)
DATA_EXPORT = Look(r"export_?(?:my_?|user_?|personal_?)data|data_?export|download_?(?:my_?|your_?)data|gdpr_?export|esporta_?(?:i_?)?(?:tuoi_?)?dati|dsar", re.I)
UNSUBSCRIBE = Look(r"unsubscribe|list-unsubscribe|disiscriv|annulla l'iscrizione|abmelden|désabonner|se désinscrire|darse de baja|opt[_-]?out", re.I)
AGE_WORD = Look(r"birth|(?<!max-)(?<!max_)\bage\b|date_?of_?birth|dob|data_?nascita|min_?age|is_?minor|under_?age|age_?gate|età", re.I)
MIN_AGE = Look(r"\b(?:min(?:imum)?|required|legal|consent)_?age\w*\b\s*[:=]\s*(\d{1,2})\b", re.I)
SIGNUP = Look(r"sign_?up|register|registration|registrazione|create_?account|onboarding", re.I)
CONFESSION = Look(r"\b(?:TODO|FIXME|HACK|XXX)\b[^\n]{0,80}(?i:gdpr|consent|privacy|cookie|legal|unsubscribe|retention|delete user|anonymi|parental|dpo|dpia)")
FINGERPRINT = Look(r"fingerprintjs|canvas\.?fingerprint|getInstalledPackages|getInstalledApplications|ANDROID_ID|getImei|getDeviceId\(|identifierForVendor|ASIdentifierManager|advertisingIdentifier|UIPasteboard\.general\.(?:string|items)(?!\s*=[^=])|navigator\.clipboard\.read|WifiInfo|getMacAddress|WebGLDebugRendererInfo", re.I)
MACHINE_LEARNING = Look(r"fine[_-]?tun|dataset|jsonl|embedding|epoch|\bllm\b|openai|torch|tensorflow|sklearn|model\.(?:fit|train)|train_?model", re.I)
TRAINING = Look(r"fine[_-]?tun|training_?(?:data|set|example)|train_?model|model\.fit\(", re.I)

WEAK_SECURITY = [
    ("red", "certificate checks are switched off", Look(r"rejectUnauthorized\s*:\s*false|verify\s*=\s*False|InsecureSkipVerify\s*:\s*true|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*[\"']?0|CURLOPT_SSL_VERIFYPEER\s*,\s*(?:false|0)|trustAllCerts|ALLOW_ALL_HOSTNAME", re.I)),
    ("red", "clear-text traffic is allowed", Look(r"usesCleartextTraffic\s*=\s*\"true\"|cleartextTrafficPermitted\s*=\s*\"true\"")),
    ("amber", "the app's data can end up in a device backup", Look(r"android:allowBackup\s*=\s*\"true\"")),
    ("red", "a password goes through a hash that is not made for passwords", Look(r"(?:md5|sha1|sha256)\s*\(\s*[^)\n]*passw|passw\w*[^\n]{0,30}(?:md5|sha1)\b", re.I)),
    ("red", "a storage bucket or file is public", Look(r"public-read(?:-write)?\b|\"Principal\"\s*:\s*\"\*\"|[\"']allUsers[\"']|\.makePublic\(\s*\)")),
    ("amber", "every site may call the API with the person's session", Look(r"origin\s*:\s*(?:true|[\"']\*[\"'])[^\n]{0,80}credentials\s*:\s*true|credentials\s*:\s*true[^\n]{0,80}origin\s*:\s*(?:true|[\"']\*[\"'])")),
    ("amber", "a session token sits where any script on the page can read it", Look(r"(?:localStorage|sessionStorage)[^\n]{0,60}(?:token|jwt|password|secret)", re.I)),
    ("amber", "a token or password is kept on the phone outside the protected storage of the system", Look(r"(?:AsyncStorage|UserDefaults\.standard|(?<!Encrypted)SharedPreferences)[^\n]{0,60}(?:token|jwt|password|secret)", re.I)),
]
HTTP_CALL = Look(r"[\"'`]http://(?!localhost|127\.|0\.0\.0\.0|10\.|192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.|\[?::1|www\.w3\.org|www\.sitemaps\.org|www\.google\.com/schemas|schemas\.|xmlns|ns\.adobe|xml\.|java\.sun|purl\.org|example\.|[a-z0-9-]+(?:[:/\"'`]|$)|[^\"'`/]*\.(?:local|test|internal|localhost|invalid|example)\b)([^\"'`\s/]+)", re.I)

IOS_USAGE = Look(r"<key>(NS\w+UsageDescription)</key>\s*<string>([^<]*)</string>")
ANDROID_PERMISSION = Look(r"uses-permission[^>]*android:name=\"(?:android\.permission|com\.google\.android\.gms\.permission)\.([A-Z_]+)\"([^>]*)")
HEAVY_PERMISSIONS = {"ACCESS_BACKGROUND_LOCATION", "READ_CONTACTS", "READ_SMS", "RECEIVE_SMS", "READ_CALL_LOG", "RECORD_AUDIO", "QUERY_ALL_PACKAGES", "READ_PHONE_STATE", "READ_CALENDAR", "ACCESS_FINE_LOCATION", "BODY_SENSORS",
                     "BODY_SENSORS_BACKGROUND", "AD_ID", "READ_MEDIA_IMAGES", "READ_EXTERNAL_STORAGE"}

DOCUMENTS = {
    "privacy notice": r"privacy[ _-]?(?:policy|notice|statement)|legal[ _-]?documents?|informativa|datenschutzerkl|politique-de-confid|/privacy(?:\.|/|$)",
    "terms": r"terms|termini|condizioni|\bagb\b|/tos(?:\.|/|$)|conditions-generales",
    "cookie notice": r"cookie",
    "register of processing": r"ropa\b|register[ _-]of[ _-]processing|processing[ _-](?:register|record|activities)|registro[ _-](?:dei[ _-])?trattament|verarbeitungsverzeichnis",
    "impact assessment": r"\bdpia\b|impact[ _-]assessment|valutazione[ _-](?:d[i'][ _-])?impatto|folgenabsch|\baipd\b",
    "processor list": r"sub[ _-]?processors?|processors?[ _-]list|responsabili[ _-]del[ _-]trattamento|vendor[ _-]list|data[ _-]processing[ _-]agreement|\bdpa\b",
    "breach plan": r"breach|incident[ _-]response|violazione[ _-]dei[ _-]dati|datenpanne",
    "retention schedule": r"retention|conservazione|aufbewahrung|data[ _-]lifecycle",
}


def mask(text):
    """Show enough to find the line, never the value itself."""
    text = re.sub(r"[\w.+-]+@([\w-]+)\.[\w.]+", lambda m: "•••@" + m.group(1)[0] + "•••", text)
    text = re.sub(r"\b[A-Z]{2}\d{2}(?:[ ]?[0-9A-Z]{4}){2,}[0-9A-Z ]*", lambda m: m.group(0)[:4] + "•••", text)
    text = re.sub(r"(?<![\w.])\d[\d -]{8,}\d", lambda m: m.group(0)[:2] + "•••", text)
    text = re.sub(r"\b((?:sk|rk|gh\w|xox\w|AKIA|AIza)[-_\w]{3})[-\w]{10,}", r"\1•••", text)
    text = re.sub(r"\b([A-Z]{3})[A-Z]{3}\d{2}[A-Z]\d{2}[A-Z]\d{3}[A-Z]\b", r"\1•••", text)
    return re.sub(r"\s+", " ", text).strip()[:180]


def line_of(text, position):
    return text.count("\n", 0, position) + 1


def files_of(root, since):
    names = []
    try:
        if since:
            command = ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=ACMR", "--relative", since, "--"]
        else:
            command = ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard"]
        done = subprocess.run(command, capture_output=True, text=True, timeout=60)
        if done.returncode == 0:
            names = done.stdout.splitlines()
        elif since:
            sys.exit(f"git could not compare with {since}: {done.stderr.strip()}")
    except (OSError, subprocess.TimeoutExpired):
        if since:
            sys.exit("--since needs git")
    if not names and not since:
        for folder, folders, found in os.walk(root):
            folders[:] = [one for one in folders if one not in SKIP_DIRS]
            names += [os.path.relpath(os.path.join(folder, one), root) for one in found]
    kept, skipped = [], []
    for name in sorted(set(names)):
        parts = pathlib.PurePosixPath(name.replace(os.sep, "/"))
        if SKIP_DIRS & set(parts.parts[:-1]) or re.search(r"\.min\.(js|css)$", name):
            continue
        base = parts.name.lower()
        if parts.suffix.lower() not in TEXT and base not in MANIFESTS and not base.startswith(".env") and base != "dockerfile":
            continue
        path = root / name
        try:
            if path.is_symlink() or not path.is_file():
                continue
            if path.stat().st_size > MAX_BYTES:
                skipped.append(str(parts))
                continue
        except OSError:
            continue
        kept.append(str(parts))
    return kept, skipped


# ---- numbers that identify a real person, with their check digits -------------------------------------------------------------------------------------------

def iban_ok(value):
    value = re.sub(r"\s", "", value)
    if not 15 <= len(value) <= 34:
        return False
    return int("".join(str(int(c, 36)) for c in value[4:] + value[:4])) % 97 == 1


def luhn_ok(value):
    digits = [int(c) for c in value if c.isdigit()]
    if not re.match(r"3[47]\d{13}$|(?:4\d{3}|5[1-5]\d\d|2[2-7]\d\d|6\d{3})\d{12}$", "".join(map(str, digits))) or re.match(r"20[0-3]\d[01]\d[0-3]\d", value) or len(set(digits)) < 4:
        return False
    return sum(d if i % 2 == 0 else (d * 2 - 9 if d > 4 else d * 2) for i, d in enumerate(reversed(digits))) % 10 == 0


ODD = dict(zip("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ", [1, 0, 5, 7, 9, 13, 15, 17, 19, 21, 1, 0, 5, 7, 9, 13, 15, 17, 19, 21, 2, 4, 18, 20, 11, 3, 6, 8, 12, 14, 16, 10, 22, 25, 24, 23]))


def fiscal_code_ok(value):
    total = sum(ODD[c] if i % 2 == 0 else (int(c) if c.isdigit() else ord(c) - 65) for i, c in enumerate(value[:15]))
    return chr(65 + total % 26) == value[15]


def dni_ok(value):
    return "TRWAGMYFPDXBNJZSQVHLCKE"[int(value[:8]) % 23] == value[8]


def nir_ok(value):
    digits = re.sub(r"\s", "", value)
    return len(digits) == 15 and digits.isdigit() and 97 - int(digits[:13]) % 97 == int(digits[13:])


KNOWN_TEST = Look(r"^(?:DE89370400440532013000|GB82WEST12345698765432|GB29NWBK60161331926819|IT60X0542811101000000123456|FR1420041010050500013M02606|ES9121000418450200051332|NL91ABNA0417164300|"
                        r"4242424242424242|4000\d{12}|4111111111111111|4012888888881881|5555555555554444|5105105105105100|5200828282828210|378282246310005|371449635398431|6011111111111117|3530111333300000|RSSMRA\w{10}|VRDGPP\w{10})$")
NUMBERS = [("IBAN", Look(r"\b[A-Z]{2}\d{2}(?:[ ]?[0-9A-Z]{4}){2,7}(?:[ ]?[0-9A-Z]{1,3})?\b"), iban_ok), ("payment card", Look(r"(?<![\w.-])(?:\d[ -]?){13,19}(?![\w.-])"), luhn_ok),
           ("Italian tax code", Look(r"\b[A-Z]{6}\d{2}[A-EHLMPRST]\d{2}[A-Z]\d{3}[A-Z]\b"), fiscal_code_ok), ("Spanish DNI", Look(r"\b\d{8}[A-HJ-NP-TV-Z]\b"), dni_ok),
           ("French social security number", Look(r"\b[12]\d{2}(?:0[1-9]|1[0-2])\d{10}\b"), nir_ok)]
EMAIL = Look(r"\b[\w.+-]{2,}@((?:[\w-]+\.)+[a-z]{2,})\b", re.I)
FAKE_MAIL = Look(r"(?:^|\.)(?:example|test|invalid|localhost|local)(?:\.|$)|^(?:example|test|email|domain|yourdomain|company|acme|foo|bar|mail)\.\w+$|noreply|users\.github|^(?:info|support|privacy|contact|hello|help|admin|sales|dpo|legal|press|team|office|mail|billing|security|abuse|postmaster|webmaster|protocollo|garante|urp)[\w.+-]*@", re.I)


# ---- one file at a time ------------------------------------------------------------------------------------------------------------------------------------

QUOTED = re.compile(r"\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*'|`(?:[^`\\]|\\.)*`")
INSERTED = re.compile(r"[$#]\{([^}]*)\}|\\\(([^)]*)\)|\$(\w[\w.]*)|\{(\w[\w.]*)\}")


def code_only(line):
    """Drop the fixed words inside quotes and keep what is inserted: a log that says «email» is fine, one that prints it is not."""
    return QUOTED.sub(lambda quoted: " ".join("".join(group for group in one.groups() if group) for one in INSERTED.finditer(quoted.group(0))), line)


def open_tag(text, start):
    """An opening tag, whole even when an arrow function inside it has a «>», and the same tag without what stands between braces."""
    depth, quote, outside = 0, "", []
    for place in range(start, min(len(text), start + 3000)):
        letter = text[place]
        if depth:
            depth += (letter == "{") - (letter == "}")
        elif quote:
            quote = "" if letter == quote else quote
        elif letter == "{":
            depth = 1
            outside.append("{}")
        else:
            outside.append(letter)
            if letter == ">":
                return text[start:place + 1], "".join(outside)
            quote = letter if letter in "\"'" else ""
    return text[start:start + 300], "".join(outside)[:300]


def read_file(job):
    root, name = job
    try:
        text = (pathlib.Path(root) / name).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return name, [], {}
    path = pathlib.PurePosixPath(name)
    suffix, base = path.suffix.lower(), path.name.lower()
    is_test, in_documents = bool(TEST_PATH.search(name)), bool(DOC_FOLDER.search(name))
    is_doc = in_documents or bool(DOC_PATH.search(name))
    is_code = suffix in CODE
    found, facts = [], collections.defaultdict(list)
    lines = text.split("\n")

    def add(level, check, what, line, evidence=None, detector=""):
        if is_test and level == "red" and detector not in ("real-person", "secret"):
            level = "amber"
        shown = evidence if evidence is not None else (lines[line - 1] if 0 < line <= len(lines) else "")
        found.append({"level": level, "check": check, "detector": detector, "what": what, "file": name, "line": line, "evidence": mask(shown)})

    # who receives data
    manifest = base in MANIFESTS
    hosts_count = not is_doc and not LEGAL_TEXT.search(name)
    for vendor in VENDORS["vendors"]:
        hit = None
        if manifest and vendor["packages"]:
            hit = re.search(r"(?<![\w@/.-])(?:" + "|".join(vendor["packages"]) + r")(?![\w-])(?!\.\w)", text)
        if not hit and hosts_count and base not in ("package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock"):
            for host in vendor["hosts"]:
                position = text.find(host)
                while position >= 0:
                    if position == 0 or text[position - 1] in "/.\"'`@ *(=:":
                        number = line_of(text, position)
                        if not ONLY_RECOGNISED.search(lines[number - 1]):
                            hit = re.compile(re.escape(host)).search(text, position)
                            break
                        facts["recognised_vendors"].append((vendor["name"], mask(lines[number - 1]), number))
                    position = text.find("\n", position)
                    position = text.find(host, position) if position >= 0 else -1
                if hit:
                    break
        if hit:
            number = line_of(text, hit.start())
            facts["vendors"].append((vendor["name"], mask(lines[number - 1]), number))
    if suffix in {".html", ".htm", ".hbs", ".ejs", ".erb", ".twig", ".liquid", ".njk", ".php", ".astro"} and not is_test:
        told = set()
        for tag in look(r"<(script|iframe|img|link)\b[^>]*?(?:src|href)\s*=\s*[\"']([^\"']+)[\"'][^>]*>", re.I).finditer(text):
            for vendor in VENDORS["vendors"]:
                if any(host in tag.group(2) for host in vendor["hosts"]):
                    held = re.search(r"type\s*=\s*[\"']text/plain|data-(?:consent|cookie|category|src)", tag.group(0), re.I)
                    if vendor["kind"] in CONSENT_FIRST and not held:
                        add("red", "CONS-8", f"{vendor['name']} ({vendor['kind']}) loads with the page, before anyone chose", line_of(text, tag.start()), tag.group(0), "tracker-tag")
                    elif vendor["kind"] in ("fonts", "video", "maps", "support chat") and in_documents:
                        facts["outside_documents"].append((vendor["name"], line_of(text, tag.start())))
                    elif vendor["kind"] in ("fonts", "video", "maps", "support chat") and vendor["name"] not in told:
                        told.add(vendor["name"])
                        add("amber", "CONS-8", f"{vendor['name']} receives the visitor's IP address as soon as the page opens", line_of(text, tag.start()), tag.group(0), "outside-content")
                    break
        for script in look(r"<script\b(?![^>]*text/plain)[^>]*>(.*?)</script>", re.I | re.S).finditer(text):
            for vendor in VENDORS["vendors"]:
                host = next((host for host in vendor["hosts"] if vendor["kind"] in CONSENT_FIRST and host in script.group(1)), None)
                if host:
                    start = text.find(host, script.start())
                    add("amber", "CONS-8", f"{vendor['name']} ({vendor['kind']}) is started by a script in the page: which click starts it, and does «reject» stop it?", line_of(text, start), detector="tracker-script")
    if is_code and not is_doc:
        for hit in look(r"gtag\(\s*[\"']consent[\"']\s*,\s*[\"']default[\"'][^)]*[\"']granted[\"']", re.S).finditer(text):
            add("red", "CONS-8", "Google consent mode starts as «granted»", line_of(text, hit.start()), hit.group(0), "consent-default")

        # consent controls and their stored defaults
        if suffix in MARKUP:
            for tag in CHECKBOX.finditer(text):
                whole_tag, outside = open_tag(text, tag.start())
                if tag.group(1) == "input" and not re.search(r"type\s*=\s*[\"'{]*checkbox", whole_tag):
                    continue
                if not TICKED.search(whole_tag) and not TICKED_BARE.search(outside):
                    continue
                start = line_of(text, tag.start())
                near = " ".join(lines[max(0, start - 4):start + 6])
                if CONSENT_WORD.search(near):
                    add("red", "CONS-1", "a consent box is already ticked", start, whole_tag + " … " + near[:120], "preticked")
                elif OPTIONAL_COST.search(near):
                    add("red", "SHOP-7", "an optional cost is already chosen", start, whole_tag + " … " + near[:120], "preticked")
        # one look at the whole file first: most files have none of these, and going line by line is what costs time
        live = {pattern for pattern in (CONSENT_FIELD_RE, CONFESSION, FINGERPRINT, TRAINING, LOG_CALL, URL_PERSON, ROUTE_PERSON, HTTP_CALL, *(one[2] for one in WEAK_SECURITY)) if pattern.search(text)}
        for number, line in enumerate(lines, 1) if live else ():
            if len(line) > 600:
                continue
            if CONSENT_FIELD_RE in live and any(CONSENT_FIELD_RE.search(part) and STARTS_ON_YES.search(part) for part in (line.split(",") if suffix == ".sql" else [line])) and not NOT_A_CONSENT.search(line):
                add("red", "CONS-1", "a consent is stored as «yes» before the person said it", number, detector="default-yes")
            if CONFESSION in live and CONFESSION.search(line):
                add("amber", "ROLE-3", "the code admits an open privacy or legal problem", number, detector="confession")
            if FINGERPRINT in live and FINGERPRINT.search(line):
                add("amber", "CONS-8", "reads an identifier or content of the device", number, detector="device-read")
            if TRAINING in live and TRAINING.search(line) and MACHINE_LEARNING.search(text) and not re.search(r"train(?:er|ing_?(?:plan|session|day|log|program))", line, re.I):
                add("amber", "ROLE-5", "looks like data used to train a model: whose data, on what ground?", number, detector="training")

            # personal data that leaks sideways
            call = LOG_CALL.search(line) if LOG_CALL in live and not is_test else None
            if call:
                shown = ONLY_A_TEST.sub(" ", QUOTED.sub(" ", code_only(line[call.end():])))
                if LOG_SECRET.search(shown):
                    add("red", "SAFE-3", "a secret or very sensitive value is written to a log or to analytics", number, detector="log")
                elif LOG_WHOLE.search(shown):
                    add("amber", "SAFE-3", "a whole request or person is written to a log", number, detector="log")
                elif LOG_PERSON.search(shown):
                    add("amber", "SAFE-3", "personal data is written to a log or to analytics", number, detector="log")
            if not is_test and ((URL_PERSON in live and URL_PERSON.search(line)) or (ROUTE_PERSON in live and ROUTE_PERSON.search(line))):
                add("red" if re.search(r"password|pwd|ssn|codice_?fiscale|iban", line, re.I) else "amber", "SAFE-3", "personal data travels in a URL, so it stays in every log on the way", number, detector="url")
            if not is_test and not COMMENT.match(line):
                for level, what, pattern in WEAK_SECURITY:
                    if pattern in live and pattern.search(line):
                        add(level, "SAFE-1", what, number, detector="security")
                clear = HTTP_CALL.search(line) if HTTP_CALL in live else None
                if clear and not re.search(r"xmlns[:\w]*\s*=\s*$", line[:clear.start()]) and not clear.group(1).startswith(("$", "{")):
                    add("amber", "SAFE-1", f"clear-text address: {clear.group(1)}", number, detector="security")

        # cookies and storage
        for hit in look(r"document\.cookie\s*=(?!=)|\b(?:res|response|reply)\.(?:cookie|setCookie)\(|\bcookies\(\)\.set\(|\bCookies\.set\(|Set-Cookie|\bsetcookie\(|(?:localStorage|sessionStorage)\.setItem\(", re.I).finditer(text):
            number = line_of(text, hit.start())
            chunk = " ".join(lines[number - 1:number + 6])
            facts["cookies"].append((mask(lines[number - 1]), number))
            if re.search(r"session|token|auth|jwt", chunk, re.I) and "storage" not in hit.group(0).lower():
                missing = [flag for flag in ("httpOnly", "secure", "sameSite") if not re.search(flag, chunk, re.I)]
                if missing and not is_test and not ("..." in chunk and re.search("httpOnly", text, re.I)):
                    add("amber", "SAFE-1", "a session cookie without " + ", ".join(missing), number, detector="cookie-flags")

    # words people read (code and translation files alike)
    if not is_doc and (is_code or suffix in {".json", ".strings", ".xcstrings", ".arb", ".po", ".xml", ".yml", ".yaml"}):
        yes, no = BIG_YES.search(text), SMALL_NO.search(text)
        if yes and no and not is_test and COOKIE_WORD.search(text):
            add("amber", "CONS-8", "«accept» is a button and «reject» is only a link: refusing must be as easy to see and to press", line_of(text, no.start()), detector="small-no")
        accepted = ACCEPT_RE.search(text) and (PRIVACY_RE.search(text) or TERMS_RE.search(text))
        live = {pattern for pattern in (IMPLIED, SHAME, URGENCY, CLOSED_ODR) if pattern.search(text)}
        for number, line in enumerate(lines, 1) if accepted or live else ():
            if len(line) > 1500:
                continue
            if COMMENT.match(line) or is_test:
                continue
            for said in sentences(line) if accepted and ACCEPT_RE.search(line) else ():
                if not ACCEPT_RE.search(said):
                    continue
                if NOT_ACCEPTED.search(said):
                    continue
                privacy, terms, promo = PRIVACY_RE.search(said), TERMS_RE.search(said), PROMO_RE.search(said)
                if promo and (privacy or terms):
                    add("red", "CONS-2", "one sentence takes acceptance and marketing together", number, detector="bundled")
                elif privacy and terms:
                    add("amber", "INFO-3", "terms and privacy are «accepted» in one sentence: the notice is information, not a contract", number, detector="bundled")
                elif privacy:
                    add("amber", "INFO-3", "the privacy notice is «accepted» as if that were consent", number, detector="accept-notice")
            if IMPLIED in live and IMPLIED.search(line):
                add("amber", "CONS-1", "«by continuing you agree»: silence or use is not consent", number, detector="implied")
            if SHAME in live and SHAME.search(line):
                add("red", "HOST-4", "the way to refuse shames the person", number, detector="shame")
            if URGENCY in live and URGENCY.search(line):
                add("amber", "SHOP-10", "pressure to hurry: which real number is behind it?", number, detector="urgency")
            if CLOSED_ODR in live and CLOSED_ODR.search(line):
                add("red", "SHOP-16", "links to the EU dispute platform, which no longer exists", number, detector="odr")
    if CLOSED_ODR.search(text) and is_doc:
        add("red", "SHOP-16", "links to the EU dispute platform, which no longer exists", line_of(text, CLOSED_ODR.search(text).start()), detector="odr")

    if is_code and not is_test and not is_doc:
        if CHECKOUT.search(name):
            for hit in LABEL.finditer(text):
                label = next(group for group in hit.groups() if group).strip()
                if label.lower().rstrip("!.› →") in WEAK_LABEL:
                    add("amber", "SHOP-2", f"button «{label}» in a purchase file: if it concludes the order, it does not say that it costs money", line_of(text, hit.start()), hit.group(0), "order-button")
                elif PAID_LABEL.search(label):
                    facts["paid_labels"].append((label, line_of(text, hit.start())))
            facts["checkout"].append((name, 1))
        if OLD_PRICE.search(text):
            facts["old_price"].append((name, line_of(text, OLD_PRICE.search(text).start())))
        for key, pattern in (("withdraw", WITHDRAW), ("cancel", CANCEL), ("renew_notice", RENEW_NOTICE), ("recurring", RECURRING), ("lowest", LOWEST), ("account_delete", ACCOUNT_DELETE), ("data_export", DATA_EXPORT),
                             ("unsubscribe", UNSUBSCRIBE), ("age", AGE_WORD)):
            hit = pattern.search(text)
            if hit:
                facts[key].append((mask(hit.group(0)), line_of(text, hit.start())))
        if SIGNUP.search(name):
            facts["signup"].append((name, 1))
        for hit in MIN_AGE.finditer(text) if not look(r"(^|/)ads?(/|\.|-)", re.I).search(name) else ():
            facts["min_age"].append((hit.group(1), line_of(text, hit.start())))
    elif not is_test and not is_doc and suffix in {".json", ".strings", ".xcstrings", ".arb", ".po", ".xml", ".yml", ".yaml"}:
        for key, pattern in (("withdraw", WITHDRAW), ("unsubscribe", UNSUBSCRIBE)):
            hit = pattern.search(text)
            if hit:
                facts[key].append((mask(hit.group(0)), line_of(text, hit.start())))

    # tables and models
    for table, start, fields, cascade in models(text, suffix, base):
        kinds, ended = collections.defaultdict(list), False
        for field in fields:
            ended = ended or bool(END_DATE.search(field))
            snake = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", field).lower()
            for kind, pattern in PERSONAL_RE.items():
                if pattern.search(snake):
                    kinds[kind].append(field)
                    break
        if kinds and not is_test:
            facts["tables"].append((table, start, {kind: names for kind, names in kinds.items()}, ended, cascade))
        if re.search(r"consent|consens", table, re.I) and not is_test:
            facts["consent_tables"].append((table, start, fields))

    # secrets and real people
    for what, pattern in SECRETS:
        hit = pattern.search(text)
        if hit and is_test and what == "private key":
            add("amber", "SAFE-1", "a private key in a test file: prove that it opens nothing real", line_of(text, hit.start()), detector="secret")
        elif hit:
            add("red", "SAFE-1", f"{what} in the repository: revoke it, removing the line is not enough", line_of(text, hit.start()), detector="secret")
    if GOOGLE_KEY.search(text):
        add("amber", "SAFE-1", "a Google key that travels with the app, where anyone can read it: limit it to this app and to the services it needs", line_of(text, GOOGLE_KEY.search(text).start()), detector="client-key")
    if base not in ("package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock", "podfile.lock", "cargo.lock", "composer.lock", "package.resolved") and suffix not in {".pbxproj", ".lock", ".svg"}:
        talks_of_cards = look(r"card|carta|pan\b|karte|carte|nir\b|securit", re.I).search(text)
        for what, pattern, check in NUMBERS:
            if what in ("payment card", "French social security number") and not talks_of_cards:
                continue
            hits = [hit for hit in pattern.finditer(text) if check(re.sub(r"[ -]", "", hit.group(0)) if what != "French social security number" else hit.group(0))
                    and not KNOWN_TEST.match(re.sub(r"[ -]", "", hit.group(0)))]
            if hits:
                add("amber" if is_test and len(hits) < 3 else "red", "SAFE-4", f"{len(hits)} valid {what} number(s): a real person until you prove that it is invented", line_of(text, hits[0].start()), detector="real-person")
        if DATA_PATH.search(name) or is_test:
            mails = {hit.group(0).lower(): hit.start() for hit in EMAIL.finditer(text) if not FAKE_MAIL.search(hit.group(1)) and not FAKE_MAIL.search(hit.group(0))}
            if len(mails) >= (3 if DATA_PATH.search(name) and not is_doc else 6) and base not in MANIFESTS:
                add("red" if len(mails) >= 10 else "amber", "SAFE-4", f"{len(mails)} different email addresses on real domains", line_of(text, min(mails.values())), detector="real-person")

    # phones
    for hit in IOS_USAGE.finditer(text):
        words = re.sub(r"^\$\(\w+\)\s*", "", hit.group(2).strip())
        facts["permissions"].append((hit.group(1), line_of(text, hit.start())))
        if len(words) < 25 or re.search(r"(?:this )?app (?:needs|requires|would like) (?:access|permission)", words, re.I):
            add("amber", "INFO-1", f"{hit.group(1)} does not say why: «{words}»", line_of(text, hit.start()), hit.group(0), "permission")
    if look(r"NSAllowsArbitraryLoads</key>\s*<true").search(text):
        add("red", "SAFE-1", "the iOS app may talk in clear text to any server", line_of(text, text.find("NSAllowsArbitraryLoads")), detector="security")
    for hit in ANDROID_PERMISSION.finditer(text):
        if "tools:node=\"remove\"" in hit.group(2):
            continue
        facts["permissions"].append((hit.group(1), line_of(text, hit.start())))
        if hit.group(1) in HEAVY_PERMISSIONS:
            add("amber", "ROLE-4", f"asks for {hit.group(1)}: which feature stops working without it?", line_of(text, hit.start()), hit.group(0), "permission")
    if base == "androidmanifest.xml" and not is_test:
        for hit in look(r"usesCleartextTraffic\s*=\s*[\"']true").finditer(text):
            add("red", "SAFE-1", "the app may send data without encryption", line_of(text, hit.start()), hit.group(0), "cleartext")
    if suffix == ".plist" and not is_test:
        for hit in look(r"NSAllowsArbitraryLoads</key>\s*<true").finditer(text):
            add("red", "SAFE-1", "the app may send data without encryption", line_of(text, hit.start()), hit.group(0), "cleartext")
    if suffix == ".plist" or base == "project.pbxproj":
        facts["ios"].append((name, 1))
    if suffix == ".xcprivacy":
        facts["privacy_manifest"].append((name, 1))
    if base == "androidmanifest.xml":
        facts["android"].append((name, 1))

    # documents
    if not is_test and (is_doc or suffix in MARKUP | {".pdf"} or LEGAL_TEXT.search(name)):
        for kind, pattern in DOCUMENTS.items():
            if re.search(pattern, name, re.I) or (is_doc and re.search(pattern, "\n".join(lines[:5]), re.I)):
                facts["documents"].append((kind, 1))
    if is_doc or re.search(DOCUMENTS["privacy notice"] + "|" + DOCUMENTS["processor list"], name, re.I):
        lowered = text.lower()
        if re.search(DOCUMENTS["privacy notice"] + "|" + DOCUMENTS["processor list"] + "|" + DOCUMENTS["register of processing"], name + "\n" + "\n".join(lines[:5]), re.I):
            facts["named_vendors"] += [(vendor["name"], 1) for vendor in VENDORS["vendors"] if any(re.search(r"\b" + re.escape(word) + r"\b", lowered) for word in vendor["words"])]
    if is_code and not is_test:
        if ERASE_PATH.search(name) or ACCOUNT_DELETE.search(text) or look(r"anonymi[sz]e|retention|purge", re.I).search(text):
            facts["erase_words"].append((set(re.findall(r"\w+", text)), 1))
        if EXPORT_PATH.search(name) or DATA_EXPORT.search(text):
            facts["export_words"].append((set(re.findall(r"\w+", text)), 1))
    return name, found, dict(facts)


def models(text, suffix, base):
    """Tables and models with their fields, for the common ways of writing them."""
    out = []

    def block(start, opening="{", closing="}"):
        depth, position = 0, text.find(opening, start)
        if position < 0:
            return ""
        for index in range(position, min(len(text), position + 60000)):
            depth += (text[index] == opening) - (text[index] == closing)
            if depth == 0:
                return text[position + 1:index]
        return ""

    def give(name, start, fields, body):
        out.append((name, line_of(text, start), [f for f in fields if f], bool(re.search(r"onDelete:\s*Cascade|ON DELETE CASCADE|dependent:\s*:destroy|on_delete=(?:models\.)?CASCADE|cascade\s*[:=]\s*(?:true|\[?[\"']?(?:all|remove|delete))", body, re.I))))

    if suffix == ".prisma":
        for hit in look(r"^model\s+(\w+)\s*\{", re.M).finditer(text):
            body = block(hit.start())
            give(hit.group(1), hit.start(), re.findall(r"^\s*(\w+)\s+\w", body, re.M), body)
    elif suffix == ".sql":
        for hit in look(r"CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?[\"`\[]?(?:\w+[\"`\]]?\.[\"`\[]?)?(\w+)", re.I).finditer(text):
            body = block(hit.end(), "(", ")")
            give(hit.group(1), hit.start(), re.findall(r"(?:^|,)\s*[\"`\[]?(\w+)[\"`\]]?\s+[A-Za-z]", body, re.M), body)
    elif suffix in {".ts", ".js", ".mjs", ".cjs", ".java", ".kt", ".swift", ".cs"}:
        for hit in look(r"@(?:Entity|Table|Model|ObjectType)\b[^{;]{0,300}?\bclass\s+(\w+)").finditer(text):
            body = block(hit.end())
            if suffix == ".kt":
                body = block(hit.end(), "(", ")") or body
            give(hit.group(1), hit.start(), re.findall(r"^\s*(?:@\w+(?:\([^)]*\))?\s*)*(?:(?:public|private|protected|internal|readonly|final|var|let|val|lateinit|static)\s+)*(?:[\w<>,.?\[\]]+\s+)?(\w+)\s*[!?]?\s*[:;=]", body, re.M), body)
        for hit in look(r"(?:const|let|var)\s+(\w+)\s*=\s*new\s+(?:mongoose\.)?Schema\s*\(|\b(?:pgTable|mysqlTable|sqliteTable)\(\s*[\"'](\w+)[\"']").finditer(text):
            body = block(hit.end())
            give(hit.group(1) or hit.group(2), hit.start(), re.findall(r"^\s*(\w+)\s*:", body, re.M), body)
    elif suffix == ".py":
        for hit in look(r"^class\s+(\w+)\((?:[^)]*\b(?:models\.Model|Base|db\.Model|SQLModel|DeclarativeBase|Document)\b[^)]*)\):", re.M).finditer(text):
            end = re.search(r"^\S", text[hit.end():], re.M)
            body = text[hit.end():hit.end() + end.start() if end else len(text)]
            give(hit.group(1), hit.start(), re.findall(r"^\s+(\w+)\s*(?::[^=\n]+)?=", body, re.M), body)
    elif base == "schema.rb" or (suffix == ".rb" and "create_table" in text):
        for hit in look(r"create_table\s+[\"':](\w+)").finditer(text):
            end = re.search(r"^\s*end\b", text[hit.end():], re.M)
            body = text[hit.end():hit.end() + end.start() if end else len(text)]
            give(hit.group(1), hit.start(), re.findall(r"\bt\.\w+\s+[\"':](\w+)", body), body)
    return out


# ---- the whole repository ----------------------------------------------------------------------------------------------------------------------------------

def spellings(table):
    snake = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", table).lower()
    camel = re.sub(r"_(\w)", lambda m: m.group(1).upper(), snake)
    roots = {table, snake, camel, camel[:1].upper() + camel[1:]}
    return {form for one in roots for form in (one, one + "s", one + "es", one[:-1] + "ies" if one.endswith("y") else one, one[:-1] if one.endswith("s") else one)}


def whole(results, partial):
    """What only shows when every file is read together. Skipped on a partial scan, where absence means nothing."""
    facts = collections.defaultdict(list)
    for name, _, one in results:
        for key, values in one.items():
            facts[key] += [(name, *value) for value in values]
    found = []

    def add(level, check, detector, what, where=None, evidence=""):
        file, line = (where[0], where[-1] if isinstance(where[-1], int) else 1) if where else ("(whole repository)", 0)
        found.append({"level": level, "check": check, "detector": detector, "what": what, "file": file, "line": line, "evidence": mask(evidence)})

    vendors = {}
    for file, vendor, shown, line in facts["vendors"]:
        if not TEST_PATH.search(file):
            vendors.setdefault(vendor, (file, shown, line))
    kinds = {vendor["name"]: vendor["kind"] for vendor in VENDORS["vendors"]}
    named = {vendor for _, vendor, _ in facts["named_vendors"]}
    has_document = any(kind in ("privacy notice", "processor list", "register of processing") for _, kind, _ in facts["documents"])
    for vendor, where in sorted(vendors.items()):
        add("fact", "INFO-4", "vendor", f"{vendor} ({kinds[vendor]}) is in the code", where, where[1])
        if partial:
            continue
        if has_document and vendor not in named:
            add("red", "INFO-4", "undeclared-vendor", f"{vendor} ({kinds[vendor]}) is in the code and in no privacy notice, processor list or register found here", where, where[1])
    pages = {}
    seen_links = {}
    for file, vendor, shown, line in facts["recognised_vendors"]:
        if vendor not in vendors and not TEST_PATH.search(file):
            seen_links.setdefault(vendor, (file, shown, line))
    for vendor, where in sorted(seen_links.items()):
        add("amber", "INFO-4", "vendor-link", f"the code recognises addresses of {vendor} ({kinds[vendor]}): does anything load from there, or is it only a link?", where, where[1])
    for file, vendor, line in facts["outside_documents"]:
        pages.setdefault(vendor, []).append((file, line))
    for vendor, places in sorted(pages.items()):
        add("amber", "CONS-8", "outside-content", f"{vendor} is loaded by {len({file for file, _ in places})} page(s) in folders of documents: it matters only if visitors can open them", places[0])
    if partial:
        return found, vendors, facts

    erase, export = (set().union(*(words for _, words, _ in facts[key])) for key in ("erase_words", "export_words"))
    schema = any(file.endswith((".prisma", "schema.rb")) for file, *_ in facts["tables"] + facts["consent_tables"])
    for key in ("tables", "consent_tables"):
        facts[key] = [one for one in facts[key] if not (schema and one[0].endswith(".sql"))]
    tables = {}
    for file, table, line, personal, ended, cascade in facts["tables"]:
        known = tables.setdefault(table.lower().rstrip("s"), {"table": table, "file": file, "line": line, "kinds": {}, "ended": False, "cascade": False})
        known["ended"], known["cascade"] = known["ended"] or ended, known["cascade"] or cascade
        for kind, fields in personal.items():
            known["kinds"].setdefault(kind, [])
            known["kinds"][kind] += [field for field in fields if field not in known["kinds"][kind]]
    for one in tables.values():
        what = "; ".join(f"{kind}: {', '.join(fields[:8])}" for kind, fields in one["kinds"].items())
        where = (one["file"], one["line"])
        add("fact", "ROLE-2", "table", f"{one['table']} holds personal data ({what})", where)
        forms = spellings(one["table"])
        reached = bool(forms & erase)
        if not reached and not one["cascade"]:
            add("red" if {"SPECIAL", "CHILD", "official number"} & set(one["kinds"]) else "amber", "RIGHT-1", "not-erased", f"{one['table']} is in no deletion, anonymisation or retention code found here", where, what)
        if not one["ended"] and not reached:
            add("amber", "KEEP-1", "no-end-date", f"{one['table']} has no end date and no job that ends it", where, what)
        if export and not forms & export:
            add("amber", "RIGHT-3", "not-exported", f"{one['table']} is missing from the export code", where, what)
        if "SPECIAL" in one["kinds"]:
            add("amber", "CONS-6", "special-data", f"{one['table']} holds special-category data: {', '.join(one['kinds']['SPECIAL'][:8])}", where)
        if "CHILD" in one["kinds"]:
            add("fact", "CONS-7", "child-data", f"{one['table']} holds data about minors or their parents", where)
    if tables and not facts["account_delete"]:
        add("red", "RIGHT-1", "no-deletion", "personal data is stored and no account deletion was found")
    if tables and not facts["data_export"]:
        add("amber", "RIGHT-3", "no-export", "personal data is stored and no export of a person's data was found")
    for file, table, line, fields in facts["consent_tables"]:
        joined = " ".join(fields)
        missing = [label for label, pattern in (("text version", r"version|text|hash|document|policy"), ("time given", r"given|granted|accepted|created|timestamp|_at\b|At\b"), ("time withdrawn", r"withdr|revok|ritir|ended|expired")) if not re.search(pattern, joined, re.I)]
        if missing:
            add("amber", "CONS-5", "consent-proof", f"{table} does not record: {', '.join(missing)}", (file, line))
    if any(kinds[vendor] in CONSENT_FIRST for vendor in vendors) and not facts["consent_tables"]:
        add("amber", "CONS-5", "consent-proof", "there are trackers or marketing tools and no table that records consent")

    if facts["checkout"]:
        first = facts["checkout"][0]
        if not facts["withdraw"]:
            add("red", "SHOP-4", "no-withdrawal", "there is a purchase and no trace of a withdrawal function or of its words", first)
        if facts["recurring"]:
            where = facts["recurring"][0]
            if not facts["cancel"]:
                add("red", "SUBS-1", "no-cancel", "payments renew and no way to cancel was found", where)
            if not facts["renew_notice"]:
                add("amber", "SUBS-3", "no-renewal-notice", "payments renew and no notice before renewal was found", where)
        if facts["old_price"] and not facts["lowest"]:
            add("red", "SHOP-9", "crossed-price", "a previous price is shown and nothing computes the lowest price of the last 30 days", facts["old_price"][0])
    if any(kinds[vendor] in ("email", "marketing automation") for vendor in vendors) and not facts["unsubscribe"]:
        add("red", "CONS-10", "no-unsubscribe", "emails are sent and no unsubscribe was found")
    if facts["signup"] and not facts["age"]:
        add("amber", "CONS-7", "no-age", "people can sign up and age is never asked or considered", facts["signup"][0])
    ages = {age for _, age, _ in facts["min_age"]}
    if ages:
        add("amber" if len(ages) == 1 else "fact", "CONS-7", "one-age", f"minimum age in the code: {', '.join(sorted(ages))}. The age of consent changes from country to country", facts["min_age"][0])
    if facts["ios"] and not facts["privacy_manifest"]:
        add("amber", "INFO-1", "privacy-manifest", "an iOS app without a PrivacyInfo.xcprivacy file (an App Store rule, not a law)", facts["ios"][0])
    if any(kinds[vendor] == "ai" for vendor in vendors):
        add("amber", "VEND-4", "ai", "an AI provider receives data: which data, whose, is it kept, is it used for training, are people told?", next(where for vendor, where in vendors.items() if kinds[vendor] == "ai"))
    present = {kind for _, kind, _ in facts["documents"]}
    for kind, check in (("privacy notice", "INFO-1"), ("register of processing", "ROLE-2"), ("processor list", "VEND-1"), ("impact assessment", "RISK-1"), ("breach plan", "SAFE-5"), ("retention schedule", "KEEP-1")):
        if (tables or vendors) and kind not in present:
            add("amber", check, "no-document", f"no {kind} in this repository: show where it is, or write it")
    if facts["checkout"] and "terms" not in present:
        add("amber", "SHOP-12", "no-document", "things are sold and no terms are in this repository: show where they are")
    return found, vendors, facts


def tags_of(findings, vendors, facts):
    """Which chapters of the checks this product cannot escape."""
    kinds = {vendor["name"]: vendor["kind"] for vendor in VENDORS["vendors"]}
    seen = {kind for _, _, _, personal, _, _ in facts["tables"] for kind in personal}
    tags = {"always"}
    tags |= {"personal-data"} if facts["tables"] or vendors else set()
    tags |= {"vendors"} if vendors else set()
    tags |= {"tracking"} if facts["cookies"] or any(kinds[v] in CONSENT_FIRST for v in vendors) else set()
    tags |= {"marketing"} if any(kinds[v] in ("marketing automation", "email") for v in vendors) else set()
    tags |= {"health"} if "SPECIAL" in seen or any(kinds[v] == "health data" for v in vendors) else set()
    tags |= {"minors"} if "CHILD" in seen or (facts["signup"] and not facts["age"]) else set()
    tags |= {"ai"} if any(kinds[v] == "ai" for v in vendors) else set()
    tags |= {"biometrics"} if any(re.search(r"biometr|face_?(?:id|print|embed|templ)|finger_?print_?(?:templ|image|scan)", field, re.I) for _, _, _, personal, _, _ in facts["tables"] for field in personal.get("SPECIAL", [])) else set()
    tags |= {"consent"} if facts["consent_tables"] or any(f["check"].startswith("CONS-1") for f in findings) else set()
    tags |= {"sells"} if facts["checkout"] else set()
    tags |= {"subscription"} if facts["recurring"] else set()
    tags |= {"device"} if facts["ios"] or facts["android"] else set()
    return sorted(tags)


def leave_with(parent):
    """A worker ends when the scan that started it is gone, also when it was stopped by force."""
    def watch():
        while os.getppid() == parent:
            time.sleep(2)
        os._exit(1)
    threading.Thread(target=watch, daemon=True).start()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", nargs="?", default=".")
    parser.add_argument("--json")
    parser.add_argument("--since")
    parser.add_argument("--fail-on", choices=("red", "amber", "never"), default="red")
    parser.add_argument("--all", action="store_true", help="print every line, not the first ten of each kind")
    options = parser.parse_args()
    root = pathlib.Path(options.folder).resolve()
    if not root.is_dir():
        sys.exit(f"{root} is not a folder")
    started = time.time()
    names, skipped = files_of(root, options.since)
    if not names:
        sys.exit("Nothing to read here. A scan of nothing is not a pass." if not options.since else 0)
    with concurrent.futures.ProcessPoolExecutor(initializer=leave_with, initargs=(os.getpid(),)) as pool:
        results = list(pool.map(read_file, [(str(root), name) for name in names], chunksize=16))
    findings = [one for _, found, _ in results for one in found]
    more, vendors, facts = whole(results, bool(options.since))
    findings += more
    order = {"red": 0, "amber": 1, "fact": 2}
    findings.sort(key=lambda one: (order[one["level"]], one["check"], one["detector"], one["file"], one["line"]))
    for number, one in enumerate(findings, 1):
        one["id"] = f"S{number}"
    count = collections.Counter(one["level"] for one in findings)
    report = {"folder": str(root), "made": started, "files_read": len(names), "files_too_big": skipped, "partial": options.since or "", "tags": tags_of(findings, vendors, facts),
              "count": {level: count[level] for level in order}, "findings": findings}
    if options.json:
        pathlib.Path(options.json).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    shown = None
    for (level, check, detector), group in itertools.groupby(findings, key=lambda one: (one["level"], one["check"], one["detector"])):
        group = list(group)
        if level != shown:
            print(f"\n{level.upper()} · {count[level]}")
            shown = level
        for one in group if options.all else group[:10]:
            place = f"{one['file']}:{one['line']}" if one["line"] else one["file"]
            print(f"  {one['id']} [{check}] {one['what']}\n      {place}" + (f"  {one['evidence']}" if one["evidence"] and level != "fact" else ""))
        if len(group) > 10 and not options.all:
            print(f"      … and {len(group) - 10} more of the same kind")
    print(f"\n{len(names)} files read, {len(skipped)} too big to read{': ' + ', '.join(skipped[:5]) if skipped else ''}. "
          f"{count['red']} red, {count['amber']} amber, {count['fact']} facts. This is where the work starts: no pattern can see what is missing from a contract or a notice.")
    sys.exit(1 if options.fail_on != "never" and (count["red"] or (options.fail_on == "amber" and count["amber"])) else 0)


if __name__ == "__main__":
    main()
