// /api/free-week – ukázkový týden zdarma: nejvýš 2 různé programy na jeden e-mail.
//   POST { email, program }  -> { ok: true, url, isNew }  nebo  { ok: false, limit: true, have: [id, …] }
//   GET  ?t=<token>          -> PDF (odkaz platí 24 hodin)
//   GET  ?ad=raceprep|pro|run2w -> PDF rovnou, pro děkovací obrazovku formuláře v Meta reklamě
// PDF nejsou veřejné soubory: leží v netlify/free-week/ (web je vrací jako 404) a vydává je jen tahle funkce.
// E-mail se neukládá čitelně, jen jeho otisk (SHA-256) a seznam programů, které si k němu člověk vzal.
import { getStore } from "@netlify/blobs";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const REGION = "eu-central-1";
const LIMIT = 2;
const TOKEN_HOURS = 24;

// id karty na webu -> soubor PDF (stejná id jako v i18n/freeweek.html)
const PROGRAMS = {
  basic: "hyrox-basic.pdf",
  competitor: "hyrox-competitor.pdf",
  pro: "str2g-athlete.pdf",
  advanced: "12-week-hyrox-advanced.pdf",
  raceprep: "12-week-hyrox-race-prep.pdf",
  singles: "8-week-hyrox-singles.pdf",
  doubles: "8-week-hyrox-doubles.pdf",
  running: "running-for-hyrox.pdf",
  taper: "hyrox-taper.pdf",
};

// Programy, které jdou stáhnout přímo odkazem z formuláře v Meta reklamě (?ad=<id>)
const AD_PROGRAMS = ["raceprep", "pro", "run2w"];

// PDF jen pro odkaz z reklamy, na webu mezi ukázkovými týdny nejsou
const AD_ONLY = {
  // Dvoutýdenní testovací blok k běhu (MAF test + 5 km, výpočet temp, ukázkový týden) pro lidi z HYROX lekcí
  run2w: "running-for-hyrox-2-week-test-block.pdf",
};

// Náhledy a větve mají vlastní úložiště, testování nesahá na ostrá data.
function fwStore(context) {
  const live = context?.deploy?.context === "production";
  return getStore({ name: live ? "free-week" : "free-week-preview", region: REGION, consistency: "strong" });
}

const json = (body, status = 200) =>
  Response.json(body, { status, headers: { "cache-control": "no-store", "x-robots-tag": "noindex" } });

// Stejný člověk = stejný klíč: malá písmena, bez „+něco“, u Gmailu bez teček.
function normEmail(raw) {
  const email = String(raw || "").trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 200) return null;
  let [local, domain] = email.split("@");
  local = local.split("+")[0];
  if (domain === "googlemail.com") domain = "gmail.com";
  if (domain === "gmail.com") local = local.replace(/\./g, "");
  return local ? `${local}@${domain}` : null;
}

async function sha256(text) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

async function readPdf(file) {
  const here = path.dirname(fileURLToPath(import.meta.url));
  const tries = [
    path.resolve(process.cwd(), "netlify/free-week", file),
    path.resolve(here, "../free-week", file),
    path.resolve(here, "netlify/free-week", file),
    path.resolve(here, "../../netlify/free-week", file),
  ];
  for (const p of tries) {
    try { return await readFile(p); } catch { /* zkus další umístění */ }
  }
  throw new Error("PDF not bundled: " + file);
}

const pdfResponse = (pdf, file) =>
  new Response(pdf, {
    headers: {
      "content-type": "application/pdf",
      "content-disposition": `attachment; filename="STR2G-${file.replace(/^str2g-/i, "")}"`,
      "cache-control": "private, no-store",
      "x-robots-tag": "noindex, nofollow",
    },
  });

export default async (req, context) => {
  const store = fwStore(context);

  if (req.method === "GET") {
    // Odkaz z děkovací obrazovky formuláře v Meta reklamě: kontakt už člověk nechal ve formuláři,
    // PDF dostane hned. Jen pro programy z AD_PROGRAMS.
    const ad = new URL(req.url).searchParams.get("ad") || "";
    if (ad) {
      if (!AD_PROGRAMS.includes(ad)) return json({ error: "bad link" }, 400);
      const file = AD_ONLY[ad] || PROGRAMS[ad];
      try { return pdfResponse(await readPdf(file), file); }
      catch (err) { console.error(err); return json({ error: "unavailable" }, 503); }
    }
    const token = new URL(req.url).searchParams.get("t") || "";
    if (!/^[0-9a-f-]{36}$/.test(token)) return json({ error: "bad link" }, 400);
    const rec = await store.get(`t/${token}`, { type: "json" });
    if (!rec || !PROGRAMS[rec.p] || rec.exp < Date.now()) return json({ error: "link expired" }, 410);
    try {
      return pdfResponse(await readPdf(PROGRAMS[rec.p]), PROGRAMS[rec.p]);
    } catch (err) {
      console.error(err);
      return json({ error: "unavailable" }, 503);
    }
  }

  let d = {};
  try { d = JSON.parse((await req.text()) || "{}"); } catch { /* ignore junk */ }
  const program = String(d.program || "");
  const email = normEmail(d.email);
  if (!PROGRAMS[program] || !email) return json({ ok: false, error: "bad request" }, 400);

  try {
    const key = `e/${await sha256(email)}`;
    const rec = (await store.get(key, { type: "json" })) || { p: [], at: {} };
    const isNew = !rec.p.includes(program);
    if (isNew) {
      if (rec.p.length >= LIMIT) return json({ ok: false, limit: true, have: rec.p });
      rec.p.push(program);
      rec.at[program] = new Date().toISOString();
      await store.setJSON(key, rec);
    }
    const token = crypto.randomUUID();
    await store.setJSON(`t/${token}`, { p: program, exp: Date.now() + TOKEN_HOURS * 3600e3 });
    return json({ ok: true, url: `/api/free-week?t=${token}`, isNew, have: rec.p });
  } catch (err) {
    console.error(err);
    return json({ ok: false, error: "unavailable" }, 503);
  }
};

export const config = { path: "/api/free-week", method: ["GET", "POST"] };
