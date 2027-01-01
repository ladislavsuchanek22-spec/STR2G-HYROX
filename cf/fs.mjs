// Náhrada node:fs/promises: funkce si čtou jen přibalené soubory. Build je dává do dist/__fn/, zvenku jsou nedostupné.
import { env } from "cloudflare:workers";
export async function readFile(p) {
  const r = await env.ASSETS.fetch("https://assets.local/__fn/" + encodeURIComponent(String(p).split("/").pop()));
  if (!r.ok) throw new Error("ENOENT: " + p);
  return Buffer.from(await r.arrayBuffer());
}
export default { readFile };
