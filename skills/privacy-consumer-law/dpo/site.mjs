#!/usr/bin/env node
// Open a page in a clean browser and write down what it does to a visitor who has not agreed to anything.
//
//   node site.mjs https://example.com                 before any choice, then after refusing
//   node site.mjs https://example.com --accept        also after accepting, to compare
//   node site.mjs https://example.com --page /pricing --page /checkout     more pages, before any choice
//   node site.mjs https://example.com --json site.json --wait 6 --shot folder
//
// Needs Node 22+ and Chrome, Chromium or Edge on this machine (CHROME=/path to choose one). Nothing to install, nothing is sent to anyone but the site itself.
// It reads and it presses the cookie banner. It never fills or submits a form. Use it on your own site, or where you have permission.
import { spawn } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";

const { values: options, positionals } = parseArgs({
  allowPositionals: true,
  options: { accept: { type: "boolean" }, page: { type: "string", multiple: true }, json: { type: "string" }, wait: { type: "string", default: "5" }, shot: { type: "string" } },
});
const start = positionals[0];
if (!start || !URL.canParse(start) || !/^https?:$/.test(new URL(start).protocol)) {
  console.error("Give the full address: node site.mjs https://example.com");
  process.exit(2);
}
if (typeof WebSocket === "undefined") {
  console.error("Needs Node 22 or newer.");
  process.exit(2);
}
const wait = Math.max(1, Number(options.wait) || 5) * 1000;
const { vendors, consent_first: consentFirst } = JSON.parse(readFileSync(join(dirname(fileURLToPath(import.meta.url)), "vendors.json"), "utf8"));
const sleep = (ms) => new Promise((done) => setTimeout(done, ms));

const BROWSERS = [process.env.CHROME, "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge", "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable", "/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/microsoft-edge",
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe", "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe", "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe"];

const TWO_PART = /^(?:co|com|org|net|gov|ac|edu|or|ne|go)\.[a-z]{2}$/;
function owner(host) {
  if (/^[\d.]+$|:/.test(host)) return host;
  const parts = host.replace(/^\./, "").split(".");
  const last = parts.slice(-2).join(".");
  return TWO_PART.test(last) ? parts.slice(-3).join(".") : last;
}
function vendorOf(url) {
  const { hostname: host, pathname } = new URL(url);
  return vendors.find((one) => one.hosts.some((known) => {
    const [name, ...path] = known.split("/");
    return (host === name || host.endsWith("." + name)) && (!path.length || pathname.startsWith("/" + path.join("/")));
  }));
}

class Browser {
  static async open() {
    const binary = BROWSERS.find((path) => path && existsSync(path));
    if (!binary) throw new Error("No Chrome, Chromium or Edge found. Set CHROME=/path/to/browser.");
    const self = new Browser();
    self.profile = mkdtempSync(join(tmpdir(), "dpo-site-"));
    self.process = spawn(binary, ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${self.profile}`, "--no-first-run", "--no-default-browser-check", "--disable-extensions",
      "--disable-background-networking", "--disable-sync", "--disable-component-update", "--window-size=1280,900", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
    const address = await new Promise((done, fail) => {
      let text = "";
      const late = setTimeout(() => fail(new Error("The browser did not start in 20 seconds.")), 20000);
      self.process.stderr.on("data", (chunk) => {
        text += chunk;
        const hit = /DevTools listening on (ws:\S+)/.exec(text);
        if (hit) { clearTimeout(late); done(hit[1]); }
      });
      self.process.on("exit", () => fail(new Error("The browser closed at once: " + text.slice(-300))));
    });
    self.socket = new WebSocket(address);
    await new Promise((done, fail) => { self.socket.onopen = done; self.socket.onerror = () => fail(new Error("No connection to the browser.")); });
    self.next = 1; self.waiting = new Map(); self.listeners = [];
    self.socket.onmessage = ({ data }) => {
      const message = JSON.parse(data);
      if (message.id) {
        const { done, fail } = self.waiting.get(message.id) ?? {};
        self.waiting.delete(message.id);
        if (message.error) fail?.(new Error(message.error.message)); else done?.(message.result);
      } else for (const listen of self.listeners) listen(message);
    };
    return self;
  }
  send(method, params = {}, sessionId) {
    const id = this.next++;
    return new Promise((done, fail) => {
      const late = setTimeout(() => { this.waiting.delete(id); fail(new Error(method + " did not answer")); }, 30000);
      this.waiting.set(id, { done: (value) => { clearTimeout(late); done(value); }, fail: (error) => { clearTimeout(late); fail(error); } });
      this.socket.send(JSON.stringify({ id, method, params, sessionId }));
    });
  }
  async close() {
    const gone = new Promise((done) => this.process.once("exit", done));
    this.send("Browser.close").catch(() => {});
    await Promise.race([gone, sleep(5000).then(() => this.process.kill())]);
    this.socket.close();
    rmSync(this.profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
  }
}

// Runs inside the page. Finds the banner's buttons through shadow roots and same-origin frames, and reads what a visitor would see.
function look(press) {
  const words = {
    reject: /^(?:reject|refuse|decline|deny|disagree|only (?:necessary|essential)|necessary only|essential only|continue without|use necessary|rifiuta|nega|solo (?:necessari|tecnici)|continua senza|ablehnen|alle ablehnen|nur (?:notwendige|erforderliche|essenzielle)|(?:tout )?refuser|continuer sans|rechazar|solo necesarias|rejeitar|recusar|weiger|alleen noodzakelijk|odrzu)/i,
    accept: /^(?:accept|agree|allow|i agree|ok(?:ay)?$|got it|yes|accetta|accetto|consenti|acconsento|akzeptieren|alle akzeptieren|zustimmen|einverstanden|(?:tout )?accepter|j'accepte|autoriser|aceptar|aceitar|permitir|accepteren|akkoord|zgadzam|akceptuj)/i,
    settings: /^(?:settings|preferences|manage|customi[sz]e|options|more options|cookie settings|personalizza|preferenze|gestisci|impostazioni|einstellungen|personnaliser|paramétrer|configurar|personalizar|instellingen|ustawienia)/i,
  };
  const context = /cookie|consent|consens|privacy|track|gdpr|partner|datenschutz|einwillig|confidential|rgpd|privacidad|privacidade/i;
  const all = [];
  const walk = (root) => { for (const one of root.querySelectorAll("*")) { all.push(one); if (one.shadowRoot) walk(one.shadowRoot); if (one.tagName === "IFRAME") { try { if (one.contentDocument) walk(one.contentDocument); } catch { /* another site's frame */ } } } };
  walk(document);
  const seen = (one) => { const box = one.getBoundingClientRect(), style = getComputedStyle(one); return box.width > 3 && box.height > 3 && style.visibility !== "hidden" && style.display !== "none" && Number(style.opacity) > 0.05; };
  const about = (one) => { let up = one; for (let i = 0; i < 9 && up; i++) { if (context.test((up.id || "") + " " + (typeof up.className === "string" ? up.className : "") + " " + (up.innerText || "").slice(0, 1500)) && up !== document.body && up !== document.documentElement) return true; up = up.parentElement || up.getRootNode?.().host; } return false; };
  const buttons = {};
  for (const one of all) {
    if (!one.matches("button, a, [role=button], input[type=button], input[type=submit]") || !seen(one)) continue;
    const text = (one.innerText || one.value || one.getAttribute("aria-label") || "").trim().replace(/\s+/g, " ");
    if (!text || text.length > 60) continue;
    for (const [kind, pattern] of Object.entries(words)) {
      if (!buttons[kind] && pattern.test(text) && about(one)) {
        const box = one.getBoundingClientRect(), style = getComputedStyle(one);
        buttons[kind] = { text, width: Math.round(box.width), height: Math.round(box.height), background: style.backgroundColor, size: parseFloat(style.fontSize), weight: style.fontWeight, link: one.tagName === "A" && style.backgroundColor === "rgba(0, 0, 0, 0)" };
        if (press === kind) { one.click(); return { pressed: text }; }
      }
    }
  }
  if (press) return { pressed: null };
  const links = [...document.querySelectorAll("a[href]")].map((one) => ({ text: (one.innerText || "").trim().slice(0, 80), href: one.href }));
  const find = (pattern) => links.find((one) => pattern.test(one.text) || pattern.test(decodeURIComponent(new URL(one.href, location).pathname)))?.href ?? null;
  const label = (one) => (one.labels?.[0]?.innerText || one.closest("label")?.innerText || one.getAttribute("aria-label") || one.name || one.id || "").trim().replace(/\s+/g, " ").slice(0, 160);
  return {
    title: document.title, language: document.documentElement.lang || null, buttons,
    links: {
      privacy: find(/privacy|informativa|datenschutz|confidentialit|privacidad|privacidade/i), terms: find(/terms|termini|condizioni|\bagb\b|conditions|términos|termos|voorwaarden/i),
      cookies: find(/cookie/i), imprint: find(/imprint|impressum|mentions légales|legal notice|note legali|aviso legal|chi siamo|contatti|contact/i),
      withdraw: find(/withdraw|recesso|widerruf|rétract|desist|livre resolu|herroep/i), cancel: find(/cancel|disdi|kündig|résili|cancelar|opzeg/i),
    },
    ticked: all.filter((one) => one.matches("input[type=checkbox]:checked, [role=switch][aria-checked=true], [role=checkbox][aria-checked=true]") && !one.disabled).map((one) => ({ label: label(one), seen: seen(one) })).slice(0, 40),
    fields: [...document.querySelectorAll("form input, form select, form textarea")].filter((one) => !["hidden", "submit", "button"].includes(one.type)).map((one) => ({ type: one.type, name: one.name || one.id, required: one.required, label: label(one) })).slice(0, 60),
    buttonsText: [...document.querySelectorAll("form button, form input[type=submit]")].map((one) => (one.innerText || one.value || "").trim()).filter(Boolean).slice(0, 20),
    odr: links.some((one) => /ec\.europa\.eu\/consumers\/odr/i.test(one.href)),
    clearText: [...document.querySelectorAll("form[action^='http:']")].length > 0,
    storage: (() => { try { return [...Object.keys(localStorage).map((key) => "local: " + key), ...Object.keys(sessionStorage).map((key) => "session: " + key)]; } catch { return []; } })(),
  };
}

async function visit(browser, address, choice) {
  const { browserContextId } = await browser.send("Target.createBrowserContext");
  const { targetId } = await browser.send("Target.createTarget", { url: "about:blank", browserContextId });
  const { sessionId } = await browser.send("Target.attachToTarget", { targetId, flatten: true });
  const requests = [];
  let failed = null, main = null;
  const sessions = new Set([sessionId]);
  const listen = (message) => {
    if (message.method === "Target.attachedToTarget" && sessions.has(message.sessionId)) {
      sessions.add(message.params.sessionId);
      browser.send("Network.enable", {}, message.params.sessionId).catch(() => {});
    }
    if (!sessions.has(message.sessionId)) return;
    if (message.method === "Network.requestWillBeSent" && /^https?:/.test(message.params.request.url)) requests.push({ url: message.params.request.url, at: requests.phase });
    if (message.method === "Network.responseReceived" && message.params.type === "Document" && message.sessionId === sessionId) main ??= { status: message.params.response.status, url: message.params.response.url };
    if (message.method === "Network.loadingFailed" && message.params.type === "Document" && message.sessionId === sessionId && !main) failed = message.params.errorText;
  };
  browser.listeners.push(listen);
  const send = (method, params) => browser.send(method, params, sessionId);
  const run = async (press) => (await send("Runtime.evaluate", { expression: `(${look})(${JSON.stringify(press ?? null)})`, returnByValue: true, awaitPromise: true })).result?.value;
  try {
    await send("Network.enable");
    await send("Page.enable");
    await send("Target.setAutoAttach", { autoAttach: true, waitForDebuggerOnStart: false, flatten: true }).catch(() => {});
    requests.phase = "load";
    const { errorText } = await send("Page.navigate", { url: address });
    if (errorText) throw new Error(`${address}: ${errorText}`);
    await sleep(wait);
    if (failed) throw new Error(`${address}: ${failed}`);
    let pressed = null;
    if (choice) {
      pressed = (await run(choice))?.pressed ?? null;
      if (pressed) {
        await sleep(1500);
        requests.phase = "after";
        await send("Page.reload");
        await sleep(wait);
      }
    }
    const page = await run();
    if (options.shot) {
      mkdirSync(options.shot, { recursive: true });
      const { data } = await send("Page.captureScreenshot", { format: "png" });
      writeFileSync(join(options.shot, `${new URL(address).host}${new URL(address).pathname.replace(/\W+/g, "-")}-${choice ?? "before"}.png`), Buffer.from(data, "base64"));
    }
    const { cookies } = await browser.send("Storage.getCookies", { browserContextId });
    const home = owner(new URL(main?.url ?? address).hostname);
    const wanted = choice && pressed ? requests.filter((one) => one.at === "after") : requests;
    const outside = new Map();
    for (const { url } of wanted) {
      const host = new URL(url).hostname, vendor = vendorOf(url);
      if (owner(host) === home && !vendor) continue;
      const key = vendor?.name ?? owner(host);
      const known = outside.get(key) ?? { who: key, kind: vendor?.kind ?? "unknown company", hosts: new Set(), requests: 0, example: url.split("?")[0].slice(0, 160) };
      known.hosts.add(host); known.requests++; outside.set(key, known);
    }
    return {
      address, choice: choice ?? "none", pressed, status: main?.status ?? null, page,
      outside: [...outside.values()].map((one) => ({ ...one, hosts: [...one.hosts] })),
      cookies: cookies.map((one) => ({ name: one.name, domain: one.domain, days: one.session ? 0 : Math.round((one.expires * 1000 - Date.now()) / 864e5), thirdParty: owner(one.domain) !== home, httpOnly: one.httpOnly, secure: one.secure })),
    };
  } finally {
    browser.listeners.splice(browser.listeners.indexOf(listen), 1);
    await browser.send("Target.disposeBrowserContext", { browserContextId }).catch(() => {});
  }
}

const TRACKING_COOKIE = /^(?:_ga|_gid|_gat|_gcl|_fbp|_fbc|_hj|_clck|_clsk|_ttp|_tt_|_uet|_pin_|_scid|ajs_|amplitude|mp_|hubspotutk|__hs|li_|bcookie|IDE$|test_cookie|NID$|_ym|_pk_|ph_|optimizely|intercom|_vwo|__kla)/i;
const findings = [];
const add = (level, check, what, where, evidence = "") => findings.push({ id: `W${findings.length + 1}`, level, check, what, where, evidence });
const shorten = (list) => list.slice(0, 12).join(", ") + (list.length > 12 ? ` … (${list.length})` : "");

function judgeSilence(result, moment, check) {
  for (const one of result.outside) {
    if (consentFirst.includes(one.kind)) add("red", check, `${one.who} (${one.kind}) is called ${moment}`, result.address, `${one.requests} requests, for example ${one.example}`);
    else if (["fonts", "video", "maps", "support chat", "avatars", "unknown company"].includes(one.kind)) add("amber", check, `${one.who} (${one.kind}) receives the visitor's IP address ${moment}`, result.address, shorten(one.hosts));
    else add("fact", "INFO-4", `${one.who} (${one.kind}) is called ${moment}`, result.address, shorten(one.hosts));
  }
  for (const one of result.cookies) {
    if (TRACKING_COOKIE.test(one.name)) add("red", check, `tracking cookie «${one.name}» is set ${moment}`, result.address, `${one.domain}, ${one.days} days`);
    else add(one.thirdParty || one.days > 1 ? "amber" : "fact", check, `cookie «${one.name}» is set ${moment}: prove that the service cannot work without it`, result.address, `${one.domain}, ${one.days ? one.days + " days" : "until the browser closes"}${one.thirdParty ? ", another company's" : ""}`);
  }
  const stored = result.page.storage;
  if (stored.length) add(stored.some((key) => TRACKING_COOKIE.test(key.replace(/^\w+: /, ""))) ? "red" : "amber", check, `the browser's storage is written ${moment}: same rule as cookies`, result.address, shorten(stored));
}

function judgePage(result) {
  const { page, address } = result, { accept, reject, settings } = page.buttons;
  if (result.status >= 400) add("amber", "INFO-1", `the page answers ${result.status}: this is not the page people see`, address);
  if (accept && !reject) add("red", "CONS-9", `the banner offers «${accept.text}» and no way to refuse on the same screen`, address, settings ? `only «${settings.text}»` : "");
  if (accept && reject) {
    const bigger = (accept.width * accept.height) / Math.max(1, reject.width * reject.height);
    if (reject.link && !accept.link) add("red", "CONS-9", `«${accept.text}» is a button, «${reject.text}» is only a line of text`, address);
    else if (bigger > 1.6 || accept.size > reject.size * 1.2) add("amber", "CONS-9", `«${accept.text}» is ${bigger.toFixed(1)} times as big as «${reject.text}»`, address);
    else if (accept.background !== reject.background) add("amber", "CONS-9", `«${accept.text}» and «${reject.text}» have different colours: look at the picture and judge which one is pushed`, address, `${accept.background} against ${reject.background}`);
  }
  for (const one of page.ticked) add("red", "CONS-1", `already ticked: «${one.label || "no label"}»`, address, one.seen ? "visible" : "hidden or styled");
  if (!page.links.privacy) add("red", "INFO-1", "no link to a privacy notice on this page", address);
  if (!page.links.imprint) add("amber", "SHOP-13", "no page that says who the company is was found from here", address);
  if (!page.links.terms) add("amber", "SHOP-12", "no link to the terms on this page", address);
  if (!page.links.withdraw) add("amber", "SHOP-4", "no link to withdraw from a contract on this page: if consumers buy here, show where it is", address);
  if (page.odr) add("red", "SHOP-16", "links to the EU dispute platform, which no longer exists", address);
  if (page.clearText || address.startsWith("http:")) add("red", "SAFE-1", "data can be sent in clear text from this page", address);
  if (page.fields.length) add("fact", "ROLE-4", `the forms here ask for: ${shorten(page.fields.map((one) => (one.label || one.name || one.type) + (one.required ? "*" : "")))}`, address, "* required");
}

let browser;
const visits = [];
try {
  browser = await Browser.open();
  const jobs = [visit(browser, start), visit(browser, start, "reject"), ...(options.accept ? [visit(browser, start, "accept")] : []), ...(options.page ?? []).map((path) => visit(browser, new URL(path, start).href))];
  visits.push(...await Promise.all(jobs));
} catch (error) {
  console.error(`NOT READ: ${error.message}. Nothing was proven about this site.`);
  process.exitCode = 2;
} finally {
  await browser?.close();
}

if (visits.length) {
  for (const result of visits) {
    if (result.choice === "none") { judgeSilence(result, "before any choice", "CONS-8"); judgePage(result); }
    if (result.choice === "reject") {
      if (result.pressed) judgeSilence(result, `after «${result.pressed}»`, "CONS-9");
      else add(visits[0].page.buttons.accept ? "amber" : "fact", "CONS-9", "no button to refuse was found, so nothing was tried: do it by hand", result.address);
    }
    if (result.choice === "accept") for (const one of result.outside) add("fact", "INFO-4", `${one.who} (${one.kind}) is called after accepting`, result.address, shorten(one.hosts));
  }
  const order = { red: 0, amber: 1, fact: 2 };
  findings.sort((a, b) => order[a.level] - order[b.level]);
  findings.forEach((one, index) => { one.id = `W${index + 1}`; });
  const count = Object.fromEntries(Object.keys(order).map((level) => [level, findings.filter((one) => one.level === level).length]));
  if (options.json) writeFileSync(options.json, JSON.stringify({ address: start, date: new Date().toISOString(), waited: wait / 1000, count, findings, visits }, null, 1));
  let shown = "";
  for (const one of findings) {
    if (one.level !== shown) console.log(`\n${one.level.toUpperCase()} · ${count[one.level]}`);
    shown = one.level;
    console.log(`  ${one.id} [${one.check}] ${one.what}\n      ${one.where}${one.evidence ? "  " + one.evidence : ""}`);
  }
  console.log(`\n${count.red} red, ${count.amber} amber, ${count.fact} facts. One visit, from this place, with this browser: another country or a slower tag can behave differently.`);
  process.exitCode = count.red ? 1 : 0;
}
