// /api/stripe-capi – Stripe webhook -> Meta Conversions API (server-side Purchase).
// Every paid Stripe Checkout on the Strong Coach account (storefront on str2g.com, vouchers on
// ladislavsuchanek.cz, payment links for 1:1 coaching) is sent to Meta straight from the server,
// so purchases are counted even when the browser pixel is blocked or cookies were refused.
//
// Environment variables (set in Netlify, never in code):
//   STRIPE_WEBHOOK_SECRET  – signing secret of the Stripe webhook endpoint (whsec_…)
//   META_CAPI_TOKEN        – Conversions API access token for pixel 1343098769871797
//   META_PIXEL_ID          – optional, defaults to 1343098769871797
//   META_TEST_EVENT_CODE   – optional, e.g. TEST12345 while testing in Events Manager
import { createHmac, createHash, timingSafeEqual } from "node:crypto";

const PIXEL = () => process.env.META_PIXEL_ID || "1343098769871797";
const GRAPH = "https://graph.facebook.com/v21.0";
const TOLERANCE_S = 300;

const sha = (v) => createHash("sha256").update(v).digest("hex");
const norm = (v) => String(v || "").trim().toLowerCase();

// Stripe-Signature: t=<ts>,v1=<hex>[,v1=<hex>]
function verify(raw, header, secret) {
  if (!header || !secret) return false;
  let t = null; const sigs = [];
  for (const part of header.split(",")) {
    const i = part.indexOf("="); const k = part.slice(0, i).trim(); const v = part.slice(i + 1).trim();
    if (k === "t") t = v; else if (k === "v1") sigs.push(v);
  }
  if (!t || !sigs.length) return false;
  if (Math.abs(Date.now() / 1000 - Number(t)) > TOLERANCE_S) return false;
  const expected = createHmac("sha256", secret).update(`${t}.${raw}`).digest();
  return sigs.some((s) => {
    const got = Buffer.from(s, "hex");
    return got.length === expected.length && timingSafeEqual(got, expected);
  });
}

function userData(session) {
  const c = session.customer_details || {};
  const ud = {};
  if (c.email) ud.em = [sha(norm(c.email))];
  const phone = String(c.phone || "").replace(/\D/g, "");
  if (phone) ud.ph = [sha(phone)];
  const name = String(c.name || "").trim().split(/\s+/).filter(Boolean);
  if (name.length) ud.fn = [sha(norm(name[0]))];
  if (name.length > 1) ud.ln = [sha(norm(name[name.length - 1]))];
  const a = c.address || {};
  if (a.country) ud.country = [sha(norm(a.country))];
  if (a.postal_code) ud.zp = [sha(norm(a.postal_code).replace(/\s/g, ""))];
  if (a.city) ud.ct = [sha(norm(a.city).replace(/\s/g, ""))];
  if (session.customer) ud.external_id = [sha(String(session.customer))];
  return ud;
}

// Where the purchase happened: vouchers on ladislavsuchanek.cz, the rest on str2g.com.
function sourceUrl(session) {
  const src = String(session.metadata?.source || "").toLowerCase();
  if (src.includes("voucher") || src.includes("poukaz")) return "https://www.ladislavsuchanek.cz/poukazy/";
  return "https://str2g.com/storefront/";
}

export default async (req) => {
  // Check: GET /api/stripe-capi?test=TEST12345 sends one TEST Purchase (shows only in Events Manager → Test events,
  // never in reports) and says whether both secrets are set. It never returns the secrets themselves.
  if (req.method === "GET") {
    const code = new URL(req.url).searchParams.get("test") || "";
    const status = { webhookSecret: !!process.env.STRIPE_WEBHOOK_SECRET, metaToken: !!process.env.META_CAPI_TOKEN };
    if (!/^TEST\d{3,10}$/.test(code) || !status.metaToken) return Response.json(status);
    const r = await fetch(`${GRAPH}/${PIXEL()}/events?access_token=${encodeURIComponent(process.env.META_CAPI_TOKEN)}`, {
      method: "POST", headers: { "content-type": "application/json" },
      body: JSON.stringify({ test_event_code: code, data: [{ event_name: "Purchase", event_time: Math.floor(Date.now() / 1000),
        event_id: `test-${Date.now()}`, action_source: "website", event_source_url: "https://str2g.com/storefront/",
        user_data: { em: [sha("test@str2g.com")], country: [sha("cz")] }, custom_data: { currency: "CZK", value: 1 } }] }),
    });
    return Response.json({ ...status, metaStatus: r.status, meta: (await r.text()).slice(0, 300) });
  }
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405 });
  const raw = await req.text();
  if (!verify(raw, req.headers.get("stripe-signature"), process.env.STRIPE_WEBHOOK_SECRET)) {
    return new Response("Bad signature", { status: 400 });
  }

  let event;
  try { event = JSON.parse(raw); } catch { return new Response("Bad JSON", { status: 400 }); }

  // Only completed and paid checkouts (one-off payments and the first payment of a subscription).
  if (event.type !== "checkout.session.completed" && event.type !== "checkout.session.async_payment_succeeded") {
    return new Response("ignored", { status: 200 });
  }
  const s = event.data?.object || {};
  if (s.payment_status !== "paid") return new Response("not paid", { status: 200 });
  if (!event.livemode && !process.env.META_TEST_EVENT_CODE) return new Response("test mode skipped", { status: 200 });

  const token = process.env.META_CAPI_TOKEN;
  if (!token) return new Response("META_CAPI_TOKEN missing", { status: 500 });

  const body = {
    data: [{
      event_name: "Purchase",
      event_time: s.created || Math.floor(Date.now() / 1000),
      event_id: s.id, // the same Checkout Session always gives the same id, so Meta drops repeats
      action_source: "website",
      event_source_url: sourceUrl(s),
      user_data: userData(s),
      custom_data: {
        currency: String(s.currency || "czk").toUpperCase(),
        value: (s.amount_total || 0) / 100,
        order_id: s.id,
        content_type: "product",
        content_name: s.metadata?.source || undefined,
      },
    }],
  };
  if (process.env.META_TEST_EVENT_CODE) body.test_event_code = process.env.META_TEST_EVENT_CODE;

  const r = await fetch(`${GRAPH}/${PIXEL()}/events?access_token=${encodeURIComponent(token)}`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body),
  });
  const txt = await r.text();
  if (!r.ok) {
    console.error("Meta CAPI error", r.status, txt.slice(0, 500));
    // 500 makes Stripe retry later.
    return new Response("Meta error", { status: 500 });
  }
  console.log("Meta CAPI ok", s.id, txt.slice(0, 200));
  return new Response("ok", { status: 200 });
};

export const config = { path: "/api/stripe-capi" };
