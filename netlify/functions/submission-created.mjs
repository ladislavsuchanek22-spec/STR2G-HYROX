// Netlify spustí sám po každém ověřeném odeslání formuláře (spam sem nedojde).
// Kopie každé přihlášky do společné databáze všech webů na Cloudflare (D1 „prihlasky-vsechny-weby“), odtud jde do CRM.
// Když to selže, přihláška zůstává v Netlify Forms a doplní ji denní úloha.
async function doSberu(site, payload) {
  try {
    const r = await fetch('https://sber-webu.noisy-water-4a96.workers.dev/netlify', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ site, payload: { id: payload.id, form_name: payload.form_name, created_at: payload.created_at, data: payload.data } }),
      signal: AbortSignal.timeout(6000),
    })
    if (!r.ok) console.error('sber-webu', r.status, await r.text())
  } catch (e) { console.error('sber-webu', e.message) }
}

export default async (req) => {
  const { payload } = await req.json()
  if (payload) await doSberu('str2g.com', payload)
  return new Response('ok')
}
