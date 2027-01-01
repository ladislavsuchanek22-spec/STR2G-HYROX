// Společné prostředí: napodobí, co funkcím dává Netlify (Netlify.env, context.cookies, context.ip, limity).
import { env } from "cloudflare:workers";
globalThis.Netlify = { env: { get: (k) => (typeof env[k] === "string" ? env[k] : undefined), has: (k) => typeof env[k] === "string" } };

export const jeTest = (url) => url.hostname.endsWith(".workers.dev") || url.hostname === "localhost";
export const json = (b, status = 200) => Response.json(b, { status, headers: { "cache-control": "no-store", "x-robots-tag": "noindex" } });

function kontext(req, ven) {
  const jar = Object.fromEntries((req.headers.get("cookie") || "").split(/;\s*/).filter(Boolean).map((c) => { const i = c.indexOf("="); return [c.slice(0, i), c.slice(i + 1)]; }));
  return {
    ip: req.headers.get("cf-connecting-ip") || "",
    deploy: { context: "production" },
    cookies: {
      get: (n) => { try { return jar[n] === undefined ? undefined : decodeURIComponent(jar[n]); } catch { return jar[n]; } },
      set: (c) => ven.push(`${c.name}=${encodeURIComponent(c.value)}; Path=${c.path || "/"}${c.expires ? "; Expires=" + c.expires.toUTCString() : ""}${c.httpOnly ? "; HttpOnly" : ""}${c.secure ? "; Secure" : ""}${c.sameSite ? "; SameSite=" + c.sameSite : ""}`),
      delete: (c) => ven.push(`${c.name}=; Path=${c.path || "/"}; Max-Age=0; HttpOnly; Secure; SameSite=Lax`),
    },
  };
}

// moduly = [{ default: funkce, config: { path, method, rateLimit } }]
export function smerovac(moduly) {
  const podle = new Map(moduly.map((m) => [m.config.path, m]));
  return async (req, url) => {
    const m = podle.get(url.pathname.replace(/(.)\/$/, "$1"));
    if (!m) return null;
    const met = m.config.method ? [].concat(m.config.method) : null;
    if (met && !met.includes(req.method)) return json({ error: "method" }, 405);
    if (m.config.rateLimit) {
      const lim = m.config.rateLimit.windowLimit <= 5 ? env.LIMIT_PRIHLASENI : env.LIMIT_API;
      if (lim && !(await lim.limit({ key: m.config.path + "|" + (req.headers.get("cf-connecting-ip") || "") })).success) return json({ error: "rate" }, 429);
    }
    const cookies = [];
    let r;
    try { r = await m.default(req, kontext(req, cookies)); }
    catch (e) { console.error(JSON.stringify({ kde: url.pathname, chyba: String(e && e.message) })); return json({ error: "server" }, 500); }
    r = new Response(r.body, r);
    for (const c of cookies) r.headers.append("set-cookie", c);
    return r;
  };
}

// Náhrada Netlify Forms: POST /api/formular. Předá přihlášku stejné funkci submission-created jako Netlify.
// Na zkušební adrese nic neukládá a nic neposílá.
export async function formular(req, url, submission, povolene) {
  if (req.method !== "POST") return json({ ok: false, error: "method" }, 405);
  if (Number(req.headers.get("content-length") || 0) > 20000) return json({ ok: false, error: "size" }, 413);
  const d = Object.fromEntries(new URLSearchParams((await req.text()).slice(0, 20000)));
  const jm = String(d["form-name"] || "");
  if (d["bot-field"] || d.company) return json({ ok: true });
  if (!povolene.includes(jm)) return json({ ok: false, error: "form" }, 400);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(String(d.email || "").trim())) return json({ ok: false, error: "email" }, 422);
  if (jeTest(url)) return json({ ok: true, test: "zkušební kopie: nic se neuložilo ani neposlalo", form: jm });
  if (env.LIMIT_API && !(await env.LIMIT_API.limit({ key: "formular|" + (req.headers.get("cf-connecting-ip") || "") })).success) return json({ ok: false, error: "rate" }, 429);
  const id = [...crypto.getRandomValues(new Uint8Array(12))].map((b) => b.toString(16).padStart(2, "0")).join("");
  delete d["form-name"]; delete d["bot-field"];
  const payload = { id, form_name: jm, created_at: new Date().toISOString(), data: { ...d, user_agent: req.headers.get("user-agent") || "", referrer: req.headers.get("referer") || "" } };
  const r = await submission(new Request(url, { method: "POST", body: JSON.stringify({ payload }) }));
  return json({ ok: r.ok }, r.ok ? 200 : 500);
}
