// Náhrada @netlify/blobs na Cloudflare: stejné funkce, data leží v D1 (tabulka blobs, EU).
// Do wrangler.jsonc je zapojená přes "alias", takže netlify/functions/* zůstávají beze změny.
import { env } from "cloudflare:workers";

const MALE = 4096;
const bytes = (v) => (v == null ? null : new Uint8Array(v instanceof ArrayBuffer ? v : ArrayBuffer.isView(v) ? v.buffer.slice(v.byteOffset, v.byteOffset + v.byteLength) : v));
const ven = (v, type) => {
  if (type === "arrayBuffer") return v.buffer;
  const s = new TextDecoder().decode(v);
  return type === "json" ? JSON.parse(s) : s;
};

export function getStore(o) {
  const store = typeof o === "string" ? o : o.name, db = env.DATA, cache = new Map();
  const row = (key) => db.prepare("SELECT value, metadata, etag FROM blobs WHERE store = ? AND key = ?").bind(store, key).first();
  const api = {
    async get(key, { type = "text" } = {}) {
      if (cache.has(key)) return ven(cache.get(key), type);
      const r = await row(key);
      return r ? ven(bytes(r.value), type) : null;
    },
    async getWithMetadata(key, { type = "text" } = {}) {
      const r = await row(key);
      return r ? { data: ven(bytes(r.value), type), etag: r.etag, metadata: JSON.parse(r.metadata || "{}") } : null;
    },
    async getMetadata(key) {
      const r = await db.prepare("SELECT metadata, etag FROM blobs WHERE store = ? AND key = ?").bind(store, key).first();
      return r ? { etag: r.etag, metadata: JSON.parse(r.metadata || "{}") } : null;
    },
    async set(key, value, { metadata = {}, onlyIfNew = false } = {}) {
      const v = typeof value === "string" ? new TextEncoder().encode(value) : bytes(value), etag = crypto.randomUUID();
      const r = await db.prepare(onlyIfNew
        ? "INSERT OR IGNORE INTO blobs (store, key, value, metadata, etag, updated) VALUES (?,?,?,?,?,?)"
        : "INSERT OR REPLACE INTO blobs (store, key, value, metadata, etag, updated) VALUES (?,?,?,?,?,?)")
        .bind(store, key, v, JSON.stringify(metadata), etag, new Date().toISOString()).run();
      cache.delete(key);
      return { modified: r.meta.changes > 0, etag };
    },
    setJSON: (key, value, opts) => api.set(key, JSON.stringify(value), opts),
    async delete(key) { cache.delete(key); await db.prepare("DELETE FROM blobs WHERE store = ? AND key = ?").bind(store, key).run(); },
    // Malé záznamy se načtou rovnou s výpisem, následné get() už do databáze nechodí.
    async list({ prefix = "" } = {}) {
      const { results } = await db.prepare("SELECT key, etag, CASE WHEN length(value) <= ? THEN value END AS value FROM blobs WHERE store = ? AND key >= ? AND key < ? ORDER BY key")
        .bind(MALE, store, prefix, prefix + "\uffff").all();
      for (const r of results) if (r.value != null) cache.set(r.key, bytes(r.value));
      return { blobs: results.map((r) => ({ key: r.key, etag: r.etag })), directories: [] };
    },
  };
  return api;
}
