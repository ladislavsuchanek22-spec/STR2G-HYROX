// str2g.com na Cloudflare. Stránky jdou přímo ze souborů, tenhle kód obsluhuje jen /api/*, kalendář a zakázané cesty.
import { env } from "cloudflare:workers";
import { smerovac, formular, jeTest, json } from "./runtime.mjs";
import * as count from "../netlify/functions/athletes-count.mjs";
import * as login from "../netlify/functions/athletes-login.mjs";
import * as logout from "../netlify/functions/athletes-logout.mjs";
import * as me from "../netlify/functions/athletes-me.mjs";
import * as photo from "../netlify/functions/athletes-photo.mjs";
import * as portal from "../netlify/functions/athletes-portal.mjs";
import * as profile from "../netlify/functions/athletes-profile.mjs";
import * as verify from "../netlify/functions/athletes-verify.mjs";
import * as click from "../netlify/functions/checkout-click.mjs";
import * as week from "../netlify/functions/free-week.mjs";
import * as capi from "../netlify/functions/stripe-capi.mjs";
import submission from "../netlify/functions/submission-created.mjs";

const api = smerovac([count, login, logout, me, photo, portal, profile, verify, click, week, capi]);
const FORMY = ["free-week", "newsletter", "station-guide", "program-finder", "hyrox-1na1-12w"];
const KALENDAR = "https://str2g-calendar.netlify.app";

export default {
  async fetch(req) {
    const url = new URL(req.url), p = url.pathname;
    if (p === "/api/formular") return formular(req, url, submission, FORMY);
    // Sdílený kalendář zůstává samostatná appka, tady se jen promítá
    if (p === "/calendar" || p.startsWith("/calendar/") || p === "/api/notify" || p === "/api/ical-sync") {
      if (jeTest(url) && (req.method !== "GET" || p.startsWith("/api/"))) return json({ error: "zkušební kopie" }, 503);
      const r = new Request(KALENDAR + (p === "/calendar" ? "/calendar/" : p) + url.search, req);
      r.headers.delete("host");
      return fetch(r, { redirect: "manual" });
    }
    if (p.startsWith("/api/")) return (await api(req, url)) || json({ error: "not found" }, 404);
    // /__fn/* a všechno, co není soubor
    return new Response((await env.ASSETS.fetch(new URL("/404", url))).body, { status: 404, headers: { "content-type": "text/html; charset=utf-8", "x-robots-tag": "noindex" } });
  },
};
