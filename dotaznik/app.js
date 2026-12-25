// STR2G vstupní dotazník. Bez knihoven a bez měření: na stránce se zdravotními údaji nic cizího neběží.
// Otázky a texty: texts.js · kresby: draw.js · ukládání a výpočty: funkce `intake` v Supabase (repo str2g-coach-app).
import { UI, SECTIONS, AREAS, MOVES, MOVE_OPTS } from './texts.js'
import { body as bodySvg, pose, spot } from './draw.js'

const REF = 'nqivuuwnlckgvnohcrlv'
const API = window.__INTAKE_API ?? `https://${REF}.supabase.co`
const TUS = window.__INTAKE_TUS ?? `https://${REF}.storage.supabase.co/storage/v1/upload/resumable/sign`
const KEY = 'sb_publishable_XTnwDJvGx75s3ctFO6m-fA_8JFPm7P6' // veřejný klíč
const APP = 'https://app.str2g.com'
const MB = 1024 * 1024
const MAX_VIDEO = 200 * MB, MAX_STORED = 50 * MB, MAX_PDF = 10 * MB, MAX_S = 60
const PATHS = { cs: '/dotaznik', en: '/questionnaire' }

// ------------------------------------------------------------------ malé pomůcky
const $ = (id) => document.getElementById(id)
const store = {
  get(k) { try { return JSON.parse(localStorage.getItem(k)) } catch { return null } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)) } catch { /* bez úložiště to jede dál, jen bez zálohy v telefonu */ } },
  del(k) { try { localStorage.removeItem(k) } catch { /* nic */ } },
}
let lang = document.documentElement.lang === 'en' ? 'en' : 'cs'
const L = (p) => (Array.isArray(p) ? p[lang === 'en' ? 1 : 0] : p ?? '')
const t = (k, ...a) => L(UI[k]).replace(/\{(\d)\}/g, (_, i) => a[i] ?? '')
function h(tag, props, ...kids) {
  const e = document.createElement(tag)
  for (const [k, v] of Object.entries(props ?? {})) {
    if (v === undefined || v === null || v === false) continue
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v)
    else if (k === 'html') e.innerHTML = v
    else if (k in e && !['list', 'form', 'type', 'role'].includes(k) && typeof v !== 'string') e[k] = v
    else if (k === 'value') e.value = v
    else e.setAttribute(k, v === true ? '' : v)
  }
  e.append(...kids.flat(9).filter((x) => x !== null && x !== undefined && x !== false))
  return e
}
let uid = 0
const nid = () => 'i' + ++uid
const today = () => new Date().toLocaleDateString('sv-SE')
const empty = (v) => v === undefined || v === null || v === '' || (Array.isArray(v) && !v.length)
const fmtDate = (d) => { const [y, m, x] = d.slice(0, 10).split('-').map(Number); return lang === 'en' ? new Date(y, m - 1, x).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }) : `${x}. ${m}. ${y}` }
const fmtTime = (s) => { const H = Math.floor(s / 3600), M = Math.floor((s % 3600) / 60), S = Math.round(s % 60), p = (n) => String(n).padStart(2, '0'); return H ? `${H}:${p(M)}:${p(S)}` : `${M}:${p(S)}` }
const fmtNum = (n) => String(n).replace('.', lang === 'en' ? '.' : ',')
const hex12 = () => [...crypto.getRandomValues(new Uint8Array(6))].map((b) => b.toString(16).padStart(2, '0')).join('')
function ageNow(b) {
  if (!b) return null
  const [y, m, d] = b.split('-').map(Number), n = new Date()
  return n.getFullYear() - y - (n.getMonth() + 1 < m || (n.getMonth() + 1 === m && n.getDate() < d) ? 1 : 0)
}

// ------------------------------------------------------------------ stav
let rec = null // { token, status, name }
let A = {} // odpovědi po sekcích
let parent = null
let step = 0 // 0 úvod, 1–8 sekce, 9 rekapitulace
let screen = 'load'
const pending = new Map() // 'basics.phone' -> pořadí změny
let seq = 0, parentDirty = 0, metaDirty = 0
const LISTS = { movement_videos: 'movement', medical_docs: 'health', watch_screenshots: 'history' }
const cacheKey = () => 'str2g-intake:' + rec.token

async function api(action, data = {}, jwt) {
  const r = await fetch(API + '/functions/v1/intake', {
    method: 'POST', headers: { 'Content-Type': 'application/json', apikey: KEY, ...(jwt ? { Authorization: 'Bearer ' + jwt } : {}) },
    body: JSON.stringify({ action, ...(rec ? { token: rec.token } : {}), ...data }),
  })
  const j = await r.json().catch(() => ({}))
  if (!r.ok) throw Object.assign(new Error(j.error ?? 'http ' + r.status), { status: r.status, code: j.error, data: j })
  return j
}

function remember() {
  if (!rec || rec.status !== 'draft') return
  store.set(cacheKey(), { A, parent, step, lang, name: rec.name, pending: [...pending.keys()], parentDirty: !!parentDirty, at: Date.now() })
}
function put(sec, key, val) {
  const s = (A[sec] ??= {})
  if (val === undefined) delete s[key]
  else s[key] = val
  pending.set(sec + '.' + key, ++seq)
  remember(); schedule(); refresh()
}
function putParent(p) { parent = p; parentDirty = ++seq; remember(); schedule() }

let timer = 0, busy = false, wait = 5000, saveState = ''
function status(k) { saveState = k; const e = $('save'); if (e) e.textContent = k ? t(k) : '' }
function schedule(ms = 1000) { if (!rec || rec.status !== 'draft') return; clearTimeout(timer); timer = setTimeout(flush, ms); if (navigator.onLine) status('saving') }
const dirty = () => pending.size || parentDirty || metaDirty
async function flush() {
  clearTimeout(timer)
  if (!rec || rec.status !== 'draft' || !dirty()) return true
  if (busy) { timer = setTimeout(flush, 300); return false }
  if (!navigator.onLine) { status('offline'); return false }
  busy = true
  const sent = new Map(pending), pd = parentDirty, md = metaDirty, set = {}, unset = []
  for (const p of sent.keys()) {
    const [s, k] = p.split('.')
    if (A[s] && k in A[s]) (set[s] ??= {})[k] = A[s][k]
    else unset.push(p)
  }
  let ok = false
  try {
    await api('save', { set, unset, step, language: lang, ...(pd ? { parent_consent: parent } : {}) })
    for (const [p, n] of sent) if (pending.get(p) === n) pending.delete(p)
    if (parentDirty === pd) parentDirty = 0
    if (metaDirty === md) metaDirty = 0
    ok = true; wait = 5000
    remember()
    status(dirty() ? 'saving' : 'saved')
  } catch (e) {
    if (e.code === 'submitted') { busy = false; store.del(cacheKey()); rec.status = 'submitted'; go('done'); return false }
    if (e.code === 'expired' || e.code === 'bad_link') { busy = false; loginScreen(e.code === 'expired' ? 'eExpired' : 'eLink'); return false }
    status(navigator.onLine ? 'saveErr' : 'offline')
    timer = setTimeout(flush, wait); wait = Math.min(wait * 2, 60000)
  }
  busy = false
  if (ok && dirty()) schedule(300)
  return ok
}
addEventListener('online', () => { wait = 5000; if (dirty()) flush(); for (const u of ups.values()) if (u.state === 'error' && u.net) retryUp(u) })
addEventListener('offline', () => { if (rec?.status === 'draft') status('offline') })
addEventListener('visibilitychange', () => { if (document.hidden) flush() })
addEventListener('beforeunload', (e) => { if (activeUps().length) e.preventDefault() })

// ------------------------------------------------------------------ pole
const conds = []
const refresh = () => { for (const f of conds) f() }
function cond(node, test) {
  const w = h('div', { class: 'cond' }, h('div', { class: 'ci' }, node))
  const upd = () => { const on = !!test(); w.classList.toggle('off', !on); w.inert = !on }
  upd(); conds.push(upd)
  return w
}
// ctx: get(k), set(k, v), many hodnot naráz přes multi({k: v})
const secCtx = (sec) => ({ id: sec, get: (k) => A[sec]?.[k], set: (k, v) => put(sec, k, v), multi: (o) => { for (const [k, v] of Object.entries(o)) put(sec, k, v) } })
function objCtx(id, read, write) {
  const multi = (o) => { const n = { ...(read() ?? {}) }; for (const [k, v] of Object.entries(o)) if (v === undefined) delete n[k]; else n[k] = v; write(n) }
  return { id, get: (k) => read()?.[k], set: (k, v) => multi({ [k]: v }), multi }
}

function label(q, forId, legend) {
  const lb = [L(q.l), q.req ? h('span', { class: 'rq', 'aria-hidden': 'true' }, ' *') : null, q.req ? h('span', { class: 'sr' }, ` (${t('required')})`) : null]
  return h(legend ? 'legend' : 'label', { class: 'lb', ...(legend ? {} : { for: forId }) }, lb)
}
function wrap(q, ctx, fid, inner, group) {
  const err = h('p', { class: 'err', id: fid + '-e', 'aria-live': 'polite' })
  const f = h(group ? 'fieldset' : 'div', { class: 'field', id: `f-${ctx.id}-${q.k}`, tabindex: '-1' }, label(q, fid, group), q.h ? h('p', { class: 'hint', id: fid + '-h' }, L(q.h)) : null, inner, err)
  f.fail = (m) => { err.textContent = m ?? ''; f.classList.toggle('bad', !!m); f.querySelectorAll('.inp,textarea,select').forEach((i) => (m ? i.setAttribute('aria-invalid', 'true') : i.removeAttribute('aria-invalid'))) }
  return f
}

// kontrola jedné hodnoty; vrací text chyby nebo ''
function check(q, v) {
  if (empty(v)) return ''
  if (q.t === 'email') return /^\S+@\S+\.\S{2,}$/.test(v) ? '' : t('eEmail')
  if (q.t === 'num') return v < q.min || v > q.max ? t('eNum', q.min, q.max) : !q.dec && !Number.isInteger(v) ? t('eInt', q.min, q.max) : ''
  if (q.t === 'date') {
    const y = Number(v.slice(0, 4))
    if (q.birth) { const a = ageNow(v); return a === null || a < 8 || a > 100 ? t('eBirth') : '' }
    if (q.future) return v < today() ? t('eFuture') : y > 2100 ? t('eDate') : ''
    return y < 1940 || y > 2100 || (q.past && v > today()) ? t('eDate') : ''
  }
  return ''
}

function unkBtn(ctx, q, onToggle) {
  const b = h('button', { type: 'button', class: 'unk', 'aria-pressed': String(ctx.get(q.k + '_unknown') === true), 'aria-label': `${t('unknown')}: ${L(q.l)}` }, t('unknown'))
  b.addEventListener('click', () => { const on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', String(on)); onToggle(on) })
  return b
}

const T = {}
T.text = T.email = T.tel = T.area = (q, ctx) => {
  const id = nid(), area = q.t === 'area'
  const i = h(area ? 'textarea' : 'input', { id, class: 'inp', 'aria-describedby': `${id}-e`, placeholder: q.ph ? L(q.ph) : null, maxlength: area ? '3000' : '300', autocomplete: q.ac ?? 'off', ...(area ? { rows: '4' } : { type: q.t === 'text' ? (q.url ? 'url' : 'text') : q.t }), ...(q.t === 'email' ? { autocapitalize: 'none', spellcheck: 'false' } : {}) })
  i.value = ctx.get(q.k) ?? ''
  const f = wrap(q, ctx, id, i)
  i.addEventListener('input', () => { ctx.set(q.k, i.value.trim() === '' ? undefined : i.value); if (f.classList.contains('bad')) f.fail(check(q, i.value.trim())) })
  i.addEventListener('blur', () => { if (q.t === 'email' && i.value !== i.value.trim()) { i.value = i.value.trim(); ctx.set(q.k, i.value || undefined) } f.fail(check(q, i.value)) })
  return f
}
T.date = (q, ctx) => {
  const id = nid()
  const i = h('input', { id, class: 'inp', type: 'date', autocomplete: q.ac ?? 'off', 'aria-describedby': `${id}-e`, min: q.future ? today() : '1920-01-01', max: q.birth || q.past ? today() : '2100-12-31' })
  i.value = ctx.get(q.k) ?? ''
  const f = wrap(q, ctx, id, i)
  i.addEventListener('change', () => ctx.set(q.k, i.value || undefined))
  i.addEventListener('blur', () => f.fail(i.validity.badInput ? t('eDate') : check(q, i.value)))
  return f
}
T.num = (q, ctx) => {
  const id = nid(), uk = q.k + '_unit'
  const i = h('input', { id, class: 'inp', type: 'text', inputmode: q.dec ? 'decimal' : 'numeric', autocomplete: 'off', maxlength: '7', 'aria-describedby': `${id}-e` })
  const v0 = ctx.get(q.k); i.value = typeof v0 === 'number' ? fmtNum(v0) : ''
  const unit = h('span', { 'aria-hidden': 'true' }, q.unit ? L(q.unit) : L(q.units.find((u) => u.v === ctx.get(uk))?.l ?? q.units[0].l))
  const row = h('div', { class: 'numrow' }, h('div', { class: 'numbox' }, i, unit))
  const inner = [row]
  if (q.units) inner.push(h('div', { class: 'below' }, radios(q.units, ctx.get(uk) ?? q.units[0].v, (v) => { ctx.set(uk, v); unit.textContent = L(q.units.find((u) => u.v === v).l) }, 'opts two', L(q.l))))
  const f = wrap(q, ctx, id, inner)
  const parse = () => { const s = i.value.trim().replace(',', '.'); return s === '' ? undefined : /^\d+(\.\d+)?$/.test(s) ? Number(s) : NaN }
  const isUnk = (on) => { row.classList.toggle('isunk', on) }
  const b = unkBtn(ctx, q, (on) => { isUnk(on); if (on) i.value = ''; f.fail(''); ctx.multi({ [q.k]: on ? null : undefined, [q.k + '_unknown']: on || undefined, ...(on && q.units ? { [uk]: undefined } : {}) }) })
  row.append(b); isUnk(ctx.get(q.k + '_unknown') === true)
  const bad = () => { const v = parse(); return Number.isNaN(v) ? t('eNum', q.min, q.max) : check(q, v) }
  i.addEventListener('input', () => {
    const v = parse()
    b.setAttribute('aria-pressed', 'false'); isUnk(false)
    // nesmysl se neuloží, zůstane jen v poli s chybou
    const ok = v !== undefined && !Number.isNaN(v) && !check(q, v)
    ctx.multi({ [q.k]: ok ? v : undefined, [q.k + '_unknown']: undefined, ...(q.units ? { [uk]: ok ? ctx.get(uk) ?? q.units[0].v : ctx.get(uk) } : {}) })
    if (f.classList.contains('bad')) f.fail(bad())
  })
  i.addEventListener('blur', () => f.fail(bad()))
  return f
}
T.time = (q, ctx) => {
  const id = nid(), s0 = ctx.get(q.k)
  const mk = (u, max, v, name) => { const i = h('input', { class: 'inp', type: 'text', inputmode: 'numeric', autocomplete: 'off', maxlength: '2', 'aria-label': `${L(q.l)}, ${name}`, 'aria-describedby': `${id}-e`, placeholder: '0' }); i.value = v; return i }
  const has = typeof s0 === 'number'
  const names = lang === 'en' ? ['hours', 'minutes', 'seconds'] : ['hodiny', 'minuty', 'sekundy']
  const ins = [mk('h', 99, has && s0 >= 3600 ? Math.floor(s0 / 3600) : '', names[0]), mk('m', 59, has ? Math.floor((s0 % 3600) / 60) : '', names[1]), mk('s', 59, has ? String(s0 % 60).padStart(2, '0') : '', names[2])]
  ins[0].id = id
  const box = (i, u) => h('div', { class: 'numbox' }, i, h('span', { 'aria-hidden': 'true' }, t(u)))
  const row = h('div', { class: 'numrow' }, h('div', { class: 'times' }, box(ins[0], 'h'), ':', box(ins[1], 'm'), ':', box(ins[2], 's')))
  const inner = [row]
  if (q.date) {
    const d = h('input', { class: 'inp', type: 'date', max: today(), min: '1950-01-01', 'aria-label': `${L(q.l)}, ${lang === 'en' ? 'date' : 'datum'}` })
    d.value = ctx.get(q.k + '_date') ?? ''
    d.addEventListener('change', () => ctx.set(q.k + '_date', d.value || undefined))
    inner.push(h('div', { class: 'below' }, d))
  }
  const f = wrap(q, ctx, id, inner)
  const b = unkBtn(ctx, q, (on) => { row.classList.toggle('isunk', on); if (on) ins.forEach((i) => (i.value = '')); f.fail(''); ctx.multi({ [q.k]: on ? null : undefined, [q.k + '_text']: undefined, [q.k + '_unknown']: on || undefined }) })
  row.append(b); row.classList.toggle('isunk', ctx.get(q.k + '_unknown') === true)
  const bad = () => (ins.some((i) => i.value && !/^\d+$/.test(i.value)) || Number(ins[1].value) > 59 || Number(ins[2].value) > 59 ? t('eTime') : '')
  ins.forEach((i, n) => {
    i.addEventListener('focus', () => i.select())
    i.addEventListener('input', () => {
      b.setAttribute('aria-pressed', 'false'); row.classList.remove('isunk')
      const [H, M, S] = ins.map((x) => Number(x.value || 0)), any = ins.some((x) => x.value !== '')
      const sec = H * 3600 + M * 60 + S, ok = any && !bad() && sec > 0
      ctx.multi({ [q.k]: ok ? sec : undefined, [q.k + '_text']: ok ? [H, M, S].map((x) => String(x).padStart(2, '0')).join(':') : undefined, [q.k + '_unknown']: undefined })
      if (f.classList.contains('bad')) f.fail(bad())
      if (i.value.length === 2 && n < 2 && document.activeElement === i) ins[n + 1].focus()
    })
    i.addEventListener('blur', () => f.fail(bad()))
  })
  return f
}
function radios(opts, val, on, cls, name) {
  const n = nid()
  return h('div', { class: cls, role: 'radiogroup', 'aria-label': name }, opts.map((o) => {
    const i = h('input', { type: 'radio', name: n, value: String(o.v) }); i.checked = o.v === val
    i.addEventListener('change', () => on(o.v))
    return h('label', { class: 'tile' }, h('span', null, L(o.l)), i)
  }))
}
T.one = (q, ctx) => { const f = wrap(q, ctx, nid(), radios(q.opts, ctx.get(q.k), (v) => { ctx.set(q.k, v); f.fail('') }, q.row ? 'opts two' : 'opts', L(q.l)), true); return f }
T.many = (q, ctx) => {
  if (q.single) { const f = wrap(q, ctx, nid(), radios(q.opts, ctx.get(q.k), (v) => ctx.set(q.k, v), 'opts two', L(q.l)), true); return f }
  const f = wrap(q, ctx, nid(), h('div', { class: 'opts two' }, q.opts.map((o) => {
    const i = h('input', { type: 'checkbox' }); i.checked = (ctx.get(q.k) ?? []).includes(o.v)
    i.addEventListener('change', () => {
      const now = new Set(ctx.get(q.k) ?? []); if (i.checked) now.add(o.v); else now.delete(o.v)
      ctx.set(q.k, now.size ? q.opts.map((x) => x.v).filter((x) => now.has(x)) : undefined); f.fail('')
    })
    return h('label', { class: 'tile' }, h('span', null, L(o.l)), i)
  })), true)
  return f
}
T.select = (q, ctx) => {
  const id = nid()
  const s = h('select', { id }, h('option', { value: '' }, t('pick')), q.opts.map((o) => h('option', { value: o.v }, L(o.l))))
  s.value = ctx.get(q.k) ?? ''
  s.addEventListener('change', () => ctx.set(q.k, s.value || undefined))
  return wrap(q, ctx, id, s)
}
T.yesno = (q, ctx) => {
  const f = wrap(q, ctx, nid(), radios([{ v: true, l: UI.yes }, { v: false, l: UI.no }], ctx.get(q.k), (v) => { ctx.set(q.k, v); f.fail(''); red?.() }, 'opts two', L(q.l)), true)
  let red
  if (q.red) {
    const box = h('div', { 'aria-live': 'polite' }); f.append(box)
    red = () => { box.replaceChildren(...(ctx.get(q.k) === true ? [h('p', { class: 'redbox' }, t('redNote'))] : [])) }
    red()
  }
  return f
}
// bolest: 0 šedá → 10 červená; číslo je vždycky vidět, takže barva není jediná informace
const painColor = (n) => { const m = (a, b) => Math.round(a + ((b - a) * n) / 10); return `rgb(${m(90, 229)},${m(90, 72)},${m(90, 77)})` }
T.scale = (q, ctx) => {
  const n = nid(), cnt = q.max - q.min + 1
  const seg = h('div', { class: `seg${q.pain ? ' pain' : ''}${cnt >= 10 ? ' wrap' + cnt : ''}`, role: 'radiogroup', 'aria-label': L(q.l) }, Array.from({ length: cnt }, (_, j) => {
    const v = q.min + j, i = h('input', { type: 'radio', name: n, value: String(v) }); i.checked = ctx.get(q.k) === v
    if (q.ends && (j === 0 || j === cnt - 1)) i.setAttribute('aria-label', `${v}, ${L(q.ends[j ? 1 : 0])}`)
    i.addEventListener('change', () => { ctx.set(q.k, v); f.fail('') })
    return h('label', q.pain ? { style: `--pc:${painColor(v)};--pt:${v >= 7 ? '#0E0E0E' : '#fff'}` } : null, i, String(v))
  }))
  const mid = q.pain ? h('span', null, lang === 'en' ? '5 = limits you' : '5 = omezuje') : null
  const f = wrap(q, ctx, n, [seg, q.ends ? h('p', { class: 'ends', 'aria-hidden': 'true' }, h('span', null, `${q.min} = ${L(q.ends[0])}`), mid, h('span', null, `${q.max} = ${L(q.ends[1])}`)) : null], true)
  return f
}
T.group = (q, ctx) => {
  const c = objCtx(`${ctx.id}-${q.k}`, () => ctx.get(q.k), (o) => ctx.set(q.k, Object.keys(o).length ? o : undefined))
  return h('div', { id: `f-${ctx.id}-${q.k}`, tabindex: '-1', class: 'grp' }, h('div', { class: 'subhead' }, h('h2', null, L(q.l), q.req ? h('span', { style: 'color:var(--goldt)' }, ' *') : null), q.h ? h('p', null, L(q.h)) : null), q.f.map((x) => question(x, c)))
}
T.repeat = (q, ctx) => {
  const list = h('div'), box = h('div')
  const all = () => ctx.get(q.k) ?? []
  const write = (a) => ctx.set(q.k, a.length ? a : undefined)
  const draw = (focus) => {
    list.replaceChildren(...all().map((_, n) => {
      const c = objCtx(`${ctx.id}-${q.k}-${n}`, () => all()[n], (o) => write(all().map((x, m) => (m === n ? o : x))))
      return h('div', { class: 'item', role: 'group', 'aria-label': `${L(q.item)} ${n + 1}` }, h('div', { class: 'ihead' }, h('h3', null, `${L(q.item)} ${n + 1}`),
        h('button', { type: 'button', class: 'txtbtn', 'aria-label': `${t('remove')}: ${L(q.item)} ${n + 1}`, onclick: () => { const sh = all()[n]?.screenshot; if (sh) api('remove', { path: sh.path }).catch(() => {}); write(all().filter((_, m) => m !== n)); draw(); add.focus() } }, t('remove'))),
        q.f.map((x) => question(x, c)))
    }))
    if (focus) list.lastElementChild?.querySelector('input,textarea,select')?.focus({ preventScroll: false })
  }
  const add = h('button', { type: 'button', class: 'btn full', onclick: () => { write([...all(), {}]); draw(true) } }, `+ ${t('addMore')}`)
  draw(); box.append(list, add)
  const f = wrap(q, ctx, nid(), box, true)
  return f
}
T.head = (q) => h('div', { class: 'subhead' }, h('h2', null, L(q.l)), h('p', null, L(q.h)))

// souhlas rodiče: jen pod 18 let
T.parent = () => {
  const g = (k, v) => { const p = { name: '', email: '', consent: false, ...(parent ?? {}), [k]: v }; putParent(p) }
  const ctx = { id: 'parent', get: (k) => parent?.[k], set: (k, v) => g(k, v ?? '') }
  const c = h('input', { type: 'checkbox' }); c.checked = parent?.consent === true
  c.addEventListener('change', () => g('consent', c.checked))
  return cond(h('div', { class: 'box', id: 'f-basics-parent_consent', tabindex: '-1', style: 'margin-bottom:28px' }, h('h2', { style: 'margin-bottom:18px' }, t('pTitle')),
    T.text({ k: 'name', t: 'text', l: UI.pName, req: 1 }, ctx), T.email({ k: 'email', t: 'email', l: UI.pEmail, req: 1 }, ctx),
    h('label', { class: 'check' }, c, h('i'), h('span', null, t('pOk')))), () => { const a = ageNow(A.basics?.birth_date); return a !== null && a >= 8 && a < 18 })
}
T.consent = () => {
  const c = h('input', { type: 'checkbox' }); c.checked = A.health?.consent_health === true
  const lock = h('p', { class: 'fine', style: 'margin-top:4px' }, t('consentLock')); lock.hidden = c.checked
  c.addEventListener('change', () => {
    if (!c.checked && Object.keys(A.health ?? {}).length > 1 && !confirm(t('consentOff'))) { c.checked = true; return }
    if (!c.checked) { for (const k of Object.keys(A.health ?? {})) put('health', k, undefined); for (const u of [...ups.values()]) if (u.list === 'medical_docs') dropUp(u); render(true) } else { put('health', 'consent_health', true); lock.hidden = true }
  })
  return h('div', { class: 'box', id: 'f-health-consent_health', tabindex: '-1', style: 'margin-bottom:28px' }, h('h2', null, t('consentTitle'), h('span', { style: 'color:var(--goldt)' }, ' *')), h('p', null, t('consentText')),
    h('p', null, h('a', { href: lang === 'en' ? '/privacy/#intake' : '/cs/ochrana-osobnich-udaju/#dotaznik', target: '_blank', rel: 'noopener' }, t('consentLink'))),
    h('label', { class: 'check' }, c, h('i'), h('span', null, t('consentOk'))), lock)
}

// mapa těla
let bodyView = 'front'
T.body = (q, ctx) => {
  const all = () => ctx.get(q.k) ?? [], write = (a) => ctx.set(q.k, a.length ? a : undefined)
  const name = (v) => L(AREAS.find((a) => a.v === v)?.l ?? v)
  const map = h('div', { class: 'bodymap' }), list = h('div'), id = nid()
  const pickArea = (v, scroll = true) => {
    if (!all().some((x) => x.area === v)) write([...all(), { area: v }])
    draw()
    const el = $(`inj-${v}`)
    if (el && scroll) { el.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth', block: 'start' }); el.querySelector('input')?.focus({ preventScroll: true }) }
  }
  const drawMap = () => {
    const on = new Set(all().map((x) => x.area))
    const sw = h('div', { class: 'sw' }, [['front', 'front'], ['back', 'backSide']].map(([v, k]) => h('button', { type: 'button', 'aria-pressed': String(bodyView === v), onclick: () => { bodyView = v; drawMap() } }, t(k))))
    const lr = lang === 'en' ? ['L', 'R'] : ['L', 'P'], [a, b] = bodyView === 'front' ? [lr[1], lr[0]] : lr
    const spots = AREAS.filter((x) => x[bodyView]).map((x) => { const [cx, cy] = spot(x.v, bodyView); return `<g class="spot" role="button" tabindex="0" aria-pressed="${on.has(x.v)}" aria-label="${L(x.l)}" data-v="${x.v}"><circle class="hit" cx="${cx}" cy="${cy}" r="17"/><circle class="dot" cx="${cx}" cy="${cy}" r="8"/><path class="x" d="M${cx - 3} ${cy - 3}l6 6m0-6l-6 6"/></g>` }).join('')
    const svg = h('div', { style: 'width:100%;text-align:center', html: `<svg viewBox="0 0 200 420" role="group" aria-label="${t('bodyHint')}">${bodySvg(bodyView)}<text x="14" y="24">${a}</text><text x="178" y="24">${b}</text>${spots}</svg>` })
    svg.querySelectorAll('.spot').forEach((s) => { const go = () => pickArea(s.dataset.v); s.addEventListener('click', go); s.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go() } }) })
    const sel = h('select', { id }, h('option', { value: '' }, t('pick')), AREAS.filter((x) => !on.has(x.v)).map((x) => h('option', { value: x.v }, L(x.l))))
    sel.addEventListener('change', () => sel.value && pickArea(sel.value))
    map.replaceChildren(h('p', { class: 'fine', style: 'width:100%;margin-bottom:12px' }, t('bodyHint')), sw, svg, h('div', { style: 'width:100%;margin:8px 0 20px' }, h('label', { class: 'lb', for: id }, t('bodyList')), sel))
  }
  const draw = () => {
    drawMap()
    list.replaceChildren(h('h3', { style: 'margin-bottom:10px' }, t('bodyPicked')), ...(all().length ? all().map((x) => {
      const c = objCtx(`${ctx.id}-${q.k}-${x.area}`, () => all().find((y) => y.area === x.area), (o) => write(all().map((y) => (y.area === x.area ? o : y))))
      return h('div', { class: 'item', id: `inj-${x.area}`, role: 'group', 'aria-label': name(x.area) }, h('div', { class: 'ihead' }, h('h3', null, name(x.area)),
        h('button', { type: 'button', class: 'txtbtn', 'aria-label': `${t('remove')}: ${name(x.area)}`, onclick: () => { write(all().filter((y) => y.area !== x.area)); draw() } }, t('remove'))), q.f.map((y) => question(y, c)))
    }) : [h('p', { class: 'fine' }, t('bodyNone'))]))
  }
  draw()
  return wrap(q, ctx, nid(), [map, list], true)
}

// ------------------------------------------------------------------ nahrávání souborů
const ups = new Map() // id -> { list, key, file, state: wait|shrink|up|done|error, pct, err, net, local, dur, item, onDone }
const slots = new Map() // id -> překreslit
const paint = (id) => { slots.get(id)?.(); if (screen === 'recap') paintPending() }
const activeUps = () => [...ups.values()].filter((u) => ['wait', 'shrink', 'up'].includes(u.state))
let running = false

const EXT = { mp4: 'video/mp4', m4v: 'video/x-m4v', mov: 'video/quicktime', webm: 'video/webm', jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp', heic: 'image/heic', heif: 'image/heif', pdf: 'application/pdf' }
const mimeOf = (f) => (Object.values(EXT).includes(f.type) ? f.type : EXT[f.name?.split('.').pop()?.toLowerCase()] ?? f.type)
function mediaSeconds(file) {
  return new Promise((ok) => {
    const v = document.createElement('video'), u = URL.createObjectURL(file), end = (x) => { clearTimeout(tm); URL.revokeObjectURL(u); ok(x) }
    const tm = setTimeout(() => end(null), 8000)
    v.preload = 'metadata'; v.muted = true
    v.onloadedmetadata = () => end(Number.isFinite(v.duration) && v.duration > 0 ? v.duration : null)
    v.onerror = () => end(null); v.src = u
  })
}
async function addFile(id, list, key, file, onDone) {
  const old = ups.get(id); if (old) dropUp(old)
  const mime = mimeOf(file), u = { id, list, key, file, mime, name: file.name, pct: 0, state: 'wait', onDone }
  ups.set(id, u)
  const no = (k) => { u.state = 'error'; u.err = k; u.final = true; paint(id) }
  const video = list === 'movement_videos'
  if (!Object.values(EXT).includes(mime) || video !== mime.startsWith('video/') || (mime === 'application/pdf' && list !== 'medical_docs')) return no('fType')
  if (video && file.size > MAX_VIDEO) return no('fBig')
  if (mime === 'application/pdf' && file.size > MAX_PDF) return no('fPdf')
  if (video) { u.dur = await mediaSeconds(file); if (u.dur && u.dur > MAX_S + 0.9) return no('fLong') }
  if (!u.final && mime !== 'application/pdf') u.local = URL.createObjectURL(file)
  paint(id); pump()
}
function dropUp(u) { u.dead = true; try { u.tus?.abort() } catch { /* nic */ } u.stop?.(); if (u.local) URL.revokeObjectURL(u.local); ups.delete(u.id) }
function retryUp(u) { if (u.final) return; u.state = 'wait'; u.err = null; u.pct = 0; paint(u.id); pump() }
async function pump() { // jeden soubor po druhém, ať to mobilní data unesou
  if (running) return
  running = true
  let u
  while ((u = [...ups.values()].find((x) => x.state === 'wait' && !x.err))) {
    try { await work(u) } catch (e) {
      if (!u.dead) { u.state = 'error'; u.err = e.key ?? 'fFail'; u.final = !!e.key; u.net = !e.key; paint(u.id) }
    }
  }
  running = false
}
const fail = (key) => Object.assign(new Error(key), { key })

async function shrinkVideo(u) {
  const M = await import('./vendor/video.js')
  const input = new M.Input({ source: new M.BlobSource(u.file), formats: M.ALL_FORMATS })
  const tr = await input.getPrimaryVideoTrack()
  if (!tr) throw new Error('no track')
  const w = await tr.getDisplayWidth(), hh = await tr.getDisplayHeight(), short = Math.min(w, hh)
  u.dur ??= await input.computeDuration()
  if (u.dur > MAX_S + 0.9) throw fail('fLong')
  if (short <= 720 && u.file.size < 12 * MB) return null
  const out = new M.Output({ format: new M.Mp4OutputFormat({ fastStart: 'in-memory' }), target: new M.BufferTarget() })
  const k = Math.min(1, 720 / short), even = (n) => Math.round((n * k) / 2) * 2
  const conv = await M.Conversion.init({ input, output: out, showWarnings: false, video: { width: even(w), height: even(hh), fit: 'fill', frameRate: 30, bitrate: 2_500_000, forceTranscode: true }, audio: { discard: true } })
  if (!conv.isValid) throw new Error('codec')
  let last = Date.now(), stuck
  u.stop = () => conv.cancel().catch(() => {})
  conv.onProgress = (p) => { last = Date.now(); u.pct = p; paint(u.id) }
  try {
    await Promise.race([conv.execute(), new Promise((_, no) => { stuck = setInterval(() => { if (Date.now() - last > 25000 && !document.hidden) { conv.cancel().catch(() => {}); no(new Error('stuck')) } }, 2000) })])
  } finally { clearInterval(stuck); u.stop = null }
  return new Blob([out.target.buffer], { type: 'video/mp4' })
}
async function shrinkImage(file) {
  const b = await createImageBitmap(file, { imageOrientation: 'from-image' }), k = Math.min(1, 2200 / Math.max(b.width, b.height))
  const c = h('canvas'); c.width = Math.round(b.width * k); c.height = Math.round(b.height * k)
  c.getContext('2d').drawImage(b, 0, 0, c.width, c.height)
  return new Promise((ok, no) => c.toBlob((x) => (x ? ok(x) : no(new Error('canvas'))), 'image/jpeg', 0.86))
}

async function work(u) {
  if (!u.blob) {
    const video = u.mime.startsWith('video/')
    if (video) {
      u.state = 'shrink'; paint(u.id)
      let small = null
      if (u.file.size > 4 * MB || u.dur === null) { try { small = await shrinkVideo(u) } catch (e) { if (e.key) throw e; console.warn('Zmenšení videa nešlo, nahrávám originál', e) } }
      if (u.dead) return
      u.blob = small && small.size > 0 && small.size < u.file.size ? small : u.file
      u.up = u.blob === small ? 'video/mp4' : u.mime
      if (u.blob.size > MAX_STORED) { u.blob = null; throw fail('fShrink') }
    } else if (u.mime.startsWith('image/')) {
      try { u.blob = await shrinkImage(u.file); u.up = 'image/jpeg' } catch { u.blob = u.file; u.up = u.mime }
      if (u.blob.size > MAX_STORED) { u.blob = null; throw fail('fType') }
    } else { u.blob = u.file; u.up = u.mime }
  }
  if (u.dead) return
  u.state = 'up'; u.pct = 0; paint(u.id)
  const sig = await api('upload', { list: u.list, key: u.key, mime: u.up, size: u.blob.size }).catch((e) => { throw e.code === 'type' ? fail('fType') : e })
  if (!window.tus) await new Promise((ok, no) => document.head.append(h('script', { src: '/dotaznik/vendor/tus.min.js', onload: ok, onerror: () => no(new Error('tus')) })))
  await new Promise((ok, no) => {
    u.tus = new window.tus.Upload(u.blob, {
      endpoint: TUS, uploadUrl: u.url ?? null, retryDelays: [0, 2000, 5000, 10000, 20000, 30000], chunkSize: 6 * MB, uploadDataDuringCreation: true, storeFingerprintForResuming: false,
      headers: { 'x-signature': sig.signature, 'x-upsert': 'true', apikey: KEY },
      metadata: { bucketName: sig.bucket, objectName: sig.path, contentType: u.up, cacheControl: '3600' },
      onProgress: (a, b) => { u.pct = b ? a / b : 0; u.url = u.tus.url; paint(u.id) },
      onError: (e) => { const st = e.originalResponse?.getStatus?.(); if (st >= 400 && st < 500) u.url = null; no(e) },
      onSuccess: ok,
    })
    u.tus.start()
  })
  if (u.dead) return
  const r = await api('uploaded', { list: u.list, key: u.key, path: sig.path, duration_s: u.dur, name: u.name })
  if (u.dead) return
  if (r.list) (A[LISTS[u.list]] ??= {})[u.list] = r.list
  u.state = 'done'; u.item = r.item; u.blob = null
  remember(); u.onDone?.(r.item); paint(u.id)
}

function fileBtn(text, accept, on, { gold, capture } = {}) {
  const i = h('input', { type: 'file', accept, 'aria-label': text, ...(capture ? { capture: 'environment' } : {}) })
  i.addEventListener('change', () => { const f = i.files[0]; i.value = ''; if (f) on(f) })
  return h('span', { class: 'btn file' + (gold ? ' gold' : '') }, text, i)
}
const phone = () => matchMedia('(pointer:coarse)').matches
function progress(u) {
  const lab = u.state === 'shrink' ? 'shrinking' : u.state === 'up' ? 'uploading' : 'queued', p = Math.round(u.pct * 100)
  return [h('div', { class: 'upline' }, h('span', null, t(lab)), h('span', null, u.state === 'wait' ? '' : p + ' %')),
    h('div', { class: 'meter', role: 'progressbar', 'aria-label': t(lab), 'aria-valuenow': String(p), 'aria-valuemin': '0', 'aria-valuemax': '100' }, h('i', { style: `width:${p}%` })), h('p', { class: 'fine', style: 'margin-bottom:10px' }, t('goOn'))]
}
async function openFile(path, holder) {
  try {
    const { url } = await api('url', { path })
    if (!holder) { location.href = url; return }
    const v = h('video', { src: url, controls: true, playsinline: true }); holder.replaceChildren(v); v.play().catch(() => {})
  } catch { alert(t('eNet')) }
}

// jedno video u pohybu
function videoSlot(m) {
  const id = 'mv-' + m.k, el = h('div', { class: 'up', 'aria-live': 'off' })
  const start = (f) => addFile(id, 'movement_videos', m.k, f)
  const pickers = (first) => (phone() ? [fileBtn(t('film'), 'video/*', start, { gold: first, capture: true }), fileBtn(t('gallery'), 'video/*', start)] : [fileBtn(first ? t('upVideo') : t('replace'), 'video/*', start, { gold: first })])
  let mode = ''
  const draw = (force) => {
    const u = ups.get(id), saved = (A.movement?.movement_videos ?? []).find((x) => x.key === m.k)
    if (u && ['wait', 'shrink', 'up'].includes(u.state)) {
      if (mode === u.state && !force) { const p = Math.round(u.pct * 100); el.querySelector('.meter i').style.width = p + '%'; el.querySelector('.meter').setAttribute('aria-valuenow', p); el.querySelector('.upline').lastChild.textContent = u.state === 'wait' ? '' : p + ' %'; return }
      mode = u.state
      el.replaceChildren(...progress(u), h('button', { type: 'button', class: 'btn full', onclick: () => { dropUp(u); draw(true) } }, t('cancel')))
      return
    }
    mode = u?.state ?? (saved ? 'saved' : 'none')
    if (u?.state === 'error') {
      el.replaceChildren(h('p', { class: 'err', role: 'alert', style: 'margin:0 0 10px' }, t(u.err)), h('div', { class: 'row' }, u.final ? pickers(true) : [h('button', { type: 'button', class: 'btn gold', onclick: () => retryUp(u) }, t('retry')), h('button', { type: 'button', class: 'btn', onclick: () => { dropUp(u); draw(true) } }, t('cancel'))]))
      return
    }
    if (saved) {
      const hold = h('div')
      if (u?.local) hold.append(h('video', { src: u.local + '#t=0.1', preload: 'metadata', muted: true, playsinline: true, 'aria-label': L(m.l) }))
      else api('url', { path: saved.path }).then(({ url }) => { if (hold.isConnected && !hold.firstChild) hold.append(h('video', { src: url + '#t=0.1', preload: 'metadata', muted: true, playsinline: true, 'aria-label': L(m.l) })) }).catch(() => {})
      const playNow = () => { if (u?.local) { const v = h('video', { src: u.local, controls: true, playsinline: true }); hold.replaceChildren(v); v.play().catch(() => {}) } else openFile(saved.path, hold) }
      el.replaceChildren(hold, h('div', { class: 'upline' }, h('span', null, saved.duration_s ? `${fmtTime(saved.duration_s)} · ${fmtNum(Math.max(0.1, Math.round(saved.size / MB * 10) / 10))} MB` : ''), h('span', null, '✓ ' + t('saved'))),
        h('div', { class: 'row' }, h('button', { type: 'button', class: 'btn', onclick: playNow }, t('play')), fileBtn(t('replace'), 'video/*', start),
          h('button', { type: 'button', class: 'btn', onclick: async (e) => { e.target.disabled = true; try { const r = await api('remove', { path: saved.path }); A.movement.movement_videos = r.list ?? []; if (u) dropUp(u); remember() } catch { alert(t('eNet')) } draw(true) } }, t('remove'))))
      return
    }
    el.replaceChildren(h('div', { class: 'row' }, pickers(true)))
  }
  draw(); slots.set(id, draw)
  return el
}
function moveCard(m, onlyVideo) {
  const ctx = { get: () => A.movement?.movement_checks?.[m.k] }
  return h('section', { class: 'move', id: 'f-movement-' + m.k, 'aria-label': L(m.l) }, h('div', { class: 'mhead' }, h('div', { html: pose(m.k) }), h('div', null, h('h3', null, L(m.l)), h('p', null, L(m.h)), h('p', { class: 'meta' }, `${L(m.angle)} · ${t('max', m.s)}`))),
    onlyVideo ? null : radios(MOVE_OPTS, ctx.get(), (v) => put('movement', 'movement_checks', { ...(A.movement?.movement_checks ?? {}), [m.k]: v }), 'opts', L(m.l)), videoSlot(m))
}
const filmTip = () => h('div', { class: 'box', style: 'margin-bottom:16px' }, h('h3', null, t('filmTitle')), h('p', { style: 'margin-top:8px' }, t('filmTip')), h('p', { class: 'fine' }, t('mute')))
T.moves = () => h('div', null, filmTip(), MOVES.map((m) => moveCard(m)))

// víc fotek nebo PDF
T.files = (q, ctx) => {
  const box = h('div'), sec = ctx.id
  const draw = () => {
    const mine = [...ups.values()].filter((u) => u.list === q.k && u.state !== 'done'), saved = A[sec]?.[q.k] ?? []
    box.replaceChildren(
      ...saved.map((x) => h('div', { class: 'filecard' }, h('div', { class: 'upline' }, h('span', { style: 'color:var(--text)' }, x.name || x.path.split('/').pop()), h('span', null, '✓')), h('div', { class: 'row' },
        h('button', { type: 'button', class: 'btn', onclick: () => openFile(x.path) }, t('open')),
        h('button', { type: 'button', class: 'btn', onclick: async (e) => { e.target.disabled = true; try { const r = await api('remove', { path: x.path }); A[sec][q.k] = r.list ?? []; remember() } catch { alert(t('eNet')) } draw() } }, t('remove'))))),
      ...mine.map((u) => h('div', { class: 'filecard' }, u.state === 'error'
        ? [h('p', { class: 'err', role: 'alert', style: 'margin:0 0 10px' }, t(u.err)), h('div', { class: 'row' }, u.final ? null : h('button', { type: 'button', class: 'btn gold', onclick: () => retryUp(u) }, t('retry')), h('button', { type: 'button', class: 'btn', onclick: () => { dropUp(u); draw() } }, t('cancel')))]
        : progress(u))),
      saved.length + mine.length < 6 ? h('div', { class: 'row' }, fileBtn(q.pdf ? t('upDoc') : t('upPhoto'), q.pdf ? 'image/*,application/pdf' : 'image/*', (f) => { const key = hex12(), id = `${q.k}-${key}`; slots.set(id, draw); addFile(id, q.k, key, f) })) : '')
  }
  for (const u of ups.values()) if (u.list === q.k) slots.set(u.id, draw)
  draw()
  return wrap(q, ctx, nid(), box, true)
}
// jeden screenshot u závodu
T.shot = (q, ctx) => {
  const box = h('div')
  const draw = () => {
    const u = [...ups.values()].find((x) => x.owner === ctx.id && x.state !== 'done'), x = ctx.get(q.k)
    if (u) return box.replaceChildren(...(u.state === 'error' ? [h('p', { class: 'err', role: 'alert', style: 'margin:0 0 10px' }, t(u.err)), h('div', { class: 'row' }, u.final ? null : h('button', { type: 'button', class: 'btn gold', onclick: () => retryUp(u) }, t('retry')), h('button', { type: 'button', class: 'btn', onclick: () => { dropUp(u); draw() } }, t('cancel')))] : progress(u)))
    box.replaceChildren(h('div', { class: 'row' }, x ? [h('button', { type: 'button', class: 'btn', onclick: () => openFile(x.path) }, t('open')), h('button', { type: 'button', class: 'btn', onclick: async () => { await api('remove', { path: x.path }).catch(() => {}); ctx.set(q.k, undefined); draw() } }, t('remove'))]
      : fileBtn(t('upPhoto'), 'image/*', (f) => { const key = hex12(), id = 'race-' + key; slots.set(id, draw); const p = addFile(id, 'race_screenshots', key, f, (it) => ctx.set(q.k, it)); ups.get(id).owner = ctx.id; draw(); return p })))
  }
  draw()
  return wrap(q, ctx, nid(), box, true)
}

function question(q, ctx) {
  const el = T[q.t](q, ctx)
  return q.show ? cond(el, () => q.show(A)) : el
}

// ------------------------------------------------------------------ co chybí a souhrn odpovědí
const visible = (q) => !q.show || !!q.show(A)
function problems() {
  const out = []
  for (const [n, s] of SECTIONS.entries()) for (const q of s.q) {
    if (!q.k || !visible(q)) continue
    const v = A[s.k]?.[q.k], add = (l) => out.push({ step: n + 1, sec: s.k, k: q.k, l })
    if (q.t === 'parent') { const a = ageNow(A.basics?.birth_date); if (a !== null && a < 18 && !(parent?.consent && parent.name?.trim() && /^\S+@\S+\.\S{2,}$/.test(parent.email ?? ''))) add(t('pTitle')) } else if (q.t === 'consent') { if (v !== true) add(L(q.l)) } else if (q.t === 'group') { if (q.req && q.f.some((f) => !f.opt && visible(f) && typeof v?.[f.k] !== 'boolean')) add(L(q.l)) } else if (q.req && empty(v) && A[s.k]?.[q.k + '_unknown'] !== true) add(L(q.l))
    else if (typeof v !== 'object' && check(q, v)) add(`${L(q.l)}: ${check(q, v)}`)
  }
  return out
}
function show(q, v, all) {
  if (all?.[q.k + '_unknown']) return t('unknown')
  if (empty(v)) return null
  if (v === true || v === false) return t(v ? 'yes' : 'no')
  if (q.opts) return (Array.isArray(v) ? v : [v]).map((x) => L(q.opts.find((o) => o.v === x)?.l ?? x)).join(', ')
  if (q.t === 'time') return fmtTime(v) + (all?.[q.k + '_date'] ? ` (${fmtDate(all[q.k + '_date'])})` : '')
  if (q.t === 'date') return fmtDate(v)
  if (q.t === 'num') return `${fmtNum(v)} ${q.units ? L(q.units.find((u) => u.v === (all?.[q.k + '_unit'] ?? 'km')).l) : L(q.unit)}`
  if (q.t === 'scale') return q.k === 'days_per_week' ? String(v) : `${v} / ${q.max}`
  if (q.t === 'files') return v.map((x) => x.name || '1').join(', ')
  if (q.t === 'shot') return '✓'
  if (q.t === 'group') { const r = q.f.filter(visible).map((f) => [L(f.l), show(f, v[f.k], v)]).filter((x) => x[1]); return r.length ? r.map((x) => x.join(': ')).join('\n') : null }
  if (q.t === 'repeat' || q.t === 'body') return v.map((it) => [it.area ? L(AREAS.find((a) => a.v === it.area)?.l) : null, ...q.f.map((f) => { const s = show(f, it[f.k], it); return s ? (f.t === 'text' || f.t === 'date' ? s : `${L(f.l)}: ${s}`) : null })].filter(Boolean).join(' · ')).filter(Boolean).join('\n') || null
  return String(v)
}

// ------------------------------------------------------------------ obrazovky
const main = $('main'), bar = $('bar'), prog = $('prog')
function shell({ pct = null, barEl = null }) {
  prog.hidden = pct === null; if (pct !== null) prog.firstElementChild.style.width = pct + '%'
  bar.hidden = !barEl; bar.replaceChildren(...(barEl ? [h('div', { class: 'in' }, barEl)] : [])); main.classList.toggle('hasbar', !!barEl)
  document.title = t('doc'); $('skip').textContent = t('skip'); $('lang').setAttribute('aria-label', t('language'))
  document.querySelectorAll('#lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.l === lang)))
  status(rec?.status === 'draft' && step > 0 ? saveState : '')
}
function go(s, n, focus) {
  screen = s
  if (n !== undefined && n !== step) { step = n; metaDirty = ++seq; remember(); schedule() }
  render()
  if (focus) { const e = $(focus); if (e) { e.scrollIntoView({ block: 'start' }); (e.querySelector('input:not([type=file]),textarea,select,button') ?? e).focus({ preventScroll: true }); return } }
  scrollTo(0, 0); main.focus({ preventScroll: true })
}
function render(keep) {
  const y = scrollY
  conds.length = 0; slots.clear()
  ;({ load: loadScreen, intro: introScreen, section: sectionScreen, recap: recapScreen, done: doneScreen, videos: videosScreen, login: () => loginScreen(loginMsg) })[screen]()
  if (keep) scrollTo(0, y)
}
function loadScreen() { shell({}); main.replaceChildren(h('p', { class: 'fine' }, t('loading'))) }
function introScreen() {
  shell({})
  main.replaceChildren(h('div', { class: 'stack', style: 'gap:0;padding-top:24px' }, rec.name ? h('p', { class: 'stepno' }, t('hi', rec.name)) : null, h('h1', null, t('title')), h('p', { class: 'lead' }, t('intro')),
    h('button', { type: 'button', class: 'btn gold full', style: 'margin:32px 0 16px;min-height:56px', onclick: () => { const n = Math.min(Math.max(step, 1), 9); n === 9 ? go('recap', 9) : go('section', n) } }, t(step > 0 ? 'resume' : 'start')), h('p', { class: 'fine' }, t('privateNote'))))
}
const move = (n) => { flush(); n <= 0 ? go('intro', 0) : n >= 9 ? go('recap', 9) : go('section', n) }
function navBar(n) {
  return [h('button', { type: 'button', class: 'btn', onclick: () => move(n - 1) }, t('back')), h('button', { type: 'button', class: 'btn gold', onclick: () => {
    // DALŠÍ pustí dál i s prázdnými poli, zastaví jen u špatně vyplněného
    const act = document.activeElement; if (act?.closest('.field')) act.blur()
    const bad = [...main.querySelectorAll('.field.bad')].find((e) => !e.closest('.cond.off'))
    if (bad) { bad.scrollIntoView({ block: 'center' }); bad.querySelector('input,textarea,select')?.focus({ preventScroll: true }) } else move(n + 1)
  } }, t('next'))]
}
function sectionScreen() {
  const s = SECTIONS[step - 1], ctx = secCtx(s.k)
  shell({ pct: (step / 9) * 100, barEl: navBar(step) })
  const qs = s.k === 'health'
    ? [question(s.q[0], ctx), cond(h('div', { class: 'stack' }, s.q.slice(1).map((q) => question(q, ctx))), () => A.health?.consent_health === true)]
    : s.q.map((q) => question(q, ctx))
  main.replaceChildren(h('p', { class: 'stepno' }, t('step', step, L(s.l))), h('h1', null, L(s.l)), h('p', { class: 'why' }, `${t('why')}: ${L(s.why)}`), h('div', { class: 'qs' }, qs))
}
let truth = false, sending = false, sendMsg = '', waitUp = false
function recapScreen() {
  shell({ pct: 100, barEl: [h('button', { type: 'button', class: 'btn', onclick: () => move(8) }, t('back')), h('button', { type: 'button', class: 'btn gold', id: 'send', disabled: sending, onclick: () => submit() }, t(sending ? 'sending' : 'send'))] })
  const miss = problems(), c = h('input', { type: 'checkbox', id: 'truth' }); c.checked = truth
  c.addEventListener('change', () => { truth = c.checked; $('truth-e').textContent = '' })
  main.replaceChildren(h('p', { class: 'stepno' }, t('step', 9, t('recap'))), h('h1', null, t('recap')), h('p', { class: 'why' }, t('recapWhy')),
    h('div', { id: 'miss', tabindex: '-1' }, miss.length ? h('div', { class: 'miss' }, h('h2', null, t('missT')), h('ul', null, miss.map((m) => h('li', null, h('button', { type: 'button', onclick: () => go('section', m.step, `f-${m.sec}-${m.k}`) }, m.l))))) : null),
    h('div', { style: 'margin-top:24px' }, SECTIONS.map((s, n) => {
      const cnt = miss.filter((m) => m.sec === s.k).length
      const rows = s.k === 'movement' ? MOVES.map((m) => [L(m.l), [show({ opts: MOVE_OPTS }, A.movement?.movement_checks?.[m.k]), (A.movement?.movement_videos ?? []).some((v) => v.key === m.k) ? 'video ✓' : null].filter(Boolean).join(' · ') || null])
        : s.q.filter((q) => q.k && q.t !== 'parent' && visible(q)).map((q) => [L(q.l), show(q, A[s.k]?.[q.k], A[s.k])])
      return h('details', { class: 'sec' }, h('summary', null, L(s.l), cnt ? h('span', { class: 'n' }, `${t('missT')}: ${cnt}`) : null), h('div', { class: 'in' }, h('dl', null, rows.map(([a, b]) => [h('dt', null, a), h('dd', { class: b ? null : 'none' }, b ?? t('empty'))])), h('button', { type: 'button', class: 'btn full', onclick: () => go('section', n + 1) }, t('edit'))))
    })),
    h('label', { class: 'check', style: 'margin-top:16px' }, c, h('i'), h('span', null, t('truth'))), h('p', { class: 'err', id: 'truth-e', 'aria-live': 'polite' }), h('div', { id: 'pend', 'aria-live': 'polite' }), h('p', { class: 'err', role: 'alert' }, sendMsg ? t(sendMsg) : ''))
  paintPending()
}
function paintPending() {
  const e = $('pend'); if (!e) return
  const n = activeUps().length
  if (waitUp && !n && !sending) { waitUp = false; submit(true); return }
  if (!waitUp && !e.dataset.ask) { e.replaceChildren(); return }
  if (!n) { e.replaceChildren(); return }
  if (e.dataset.n === `${n}${waitUp}`) { const u = activeUps()[0], b = e.querySelector('.meter i'); if (b) b.style.width = Math.round(u.pct * 100) + '%'; return }
  e.dataset.n = `${n}${waitUp}`
  e.replaceChildren(h('div', { class: 'box', style: 'margin-top:16px' }, h('h2', null, t('upT')), waitUp ? [h('p', null, t('upWaiting')), h('div', { class: 'meter', style: 'margin-top:14px' }, h('i'))] : h('div', { class: 'opts', style: 'margin-top:14px' }, h('button', { type: 'button', class: 'btn', onclick: () => { waitUp = true; paintPending() } }, t('upWait')), h('button', { type: 'button', class: 'btn gold', onclick: () => submit(true) }, t('upLater')))))
}
async function submit(force) {
  if (sending) return
  sendMsg = ''
  if (problems().length) { render(true); $('miss').scrollIntoView({ block: 'start' }); scrollBy(0, -80); $('miss').querySelector('button')?.focus({ preventScroll: true }); return }
  if (!truth) { const e = $('truth-e'); e.textContent = t('eTruth'); $('truth').focus(); return }
  if (activeUps().length && !force) { const e = $('pend'); e.dataset.ask = '1'; delete e.dataset.n; paintPending(); e.scrollIntoView({ block: 'center' }); return }
  // fotky a zprávy (ne videa) se po odeslání dohrát nedají, na ty se počká vždycky
  if (activeUps().some((u) => u.list !== 'movement_videos')) { waitUp = true; const e = $('pend'); e.dataset.ask = '1'; paintPending(); return }
  sending = true; render(true)
  try {
    // skryté odpovědi (třeba závod po přepnutí na „Ne") neposílat, ať nematou trenéra
    for (const s of SECTIONS) for (const q of s.q) {
      if (!q.k || q.t === 'parent') continue
      if (!visible(q)) { for (const k of [q.k, q.k + '_unknown', q.k + '_text', q.k + '_unit']) if (A[s.k] && k in A[s.k]) put(s.k, k, undefined) } else if (q.t === 'group' && A[s.k]?.[q.k]) { const hid = q.f.filter((f) => !visible(f) && f.k in A[s.k][q.k]); if (hid.length) { const o = { ...A[s.k][q.k] }; hid.forEach((f) => delete o[f.k]); put(s.k, q.k, o) } } else if (q.t === 'repeat' && A[s.k]?.[q.k]) { const full = A[s.k][q.k].filter((x) => Object.keys(x).length); if (full.length !== A[s.k][q.k].length) put(s.k, q.k, full.length ? full : undefined) }
    }
    for (let i = 0; i < 20 && dirty(); i++) { if (!(await flush())) { if (!busy) break; await new Promise((r) => setTimeout(r, 400)) } }
    if (dirty()) throw new Error('unsaved')
    await api('submit')
    rec.status = 'submitted'; store.del(cacheKey()); sending = false
    A = { movement: A.movement ?? {} }
    go('done')
  } catch (e) {
    sending = false; sendMsg = 'sendErr'
    if (e.code === 'missing') { try { const r = await api('open'); A = r.answers } catch { /* zůstane, co je */ } sendMsg = '' }
    if (rec.status === 'draft') { render(true); $('truth-e')?.scrollIntoView({ block: 'center' }) }
  }
}
function doneScreen() {
  shell({})
  main.replaceChildren(h('div', { style: 'padding-top:24px' }, h('h1', null, t('doneT')), h('p', { class: 'lead' }, t('done')), h('h2', { style: 'margin-top:36px' }, t('nextT')), h('ol', { class: 'steps' }, h('li', null, t('n1')), h('li', null, t('n2')), h('li', null, t('n3'))),
    h('a', { class: 'btn gold full', href: APP, style: 'min-height:56px' }, t('openApp')), h('div', { class: 'box', style: 'margin-top:28px' }, h('p', null, t('moreVid')), h('button', { type: 'button', class: 'btn full', style: 'margin-top:14px', onclick: () => go('videos') }, t('moreVidBtn')), h('div', { id: 'upst', style: 'margin-top:14px' }))))
  // rozpracovaná videa běží dál i tady
  const box = $('upst'), draw = () => { const a = activeUps(), er = [...ups.values()].filter((u) => u.state === 'error' && !u.final); box.replaceChildren(...(a.length ? progress(a[0]) : er.length ? [h('p', { class: 'err' }, t(er[0].err)), h('button', { type: 'button', class: 'btn full', onclick: () => er.forEach(retryUp) }, t('retry'))] : [])); box.hidden = !a.length && !er.length }
  for (const u of ups.values()) slots.set(u.id, draw)
  draw()
}
function videosScreen() {
  shell({ barEl: h('button', { type: 'button', class: 'btn gold', onclick: () => go('done') }, t('doneBack')) })
  main.replaceChildren(h('h1', null, L(SECTIONS[6].l)), h('div', { class: 'qs' }, filmTip(), MOVES.map((m) => moveCard(m, true))))
}
let loginMsg = ''
function loginScreen(msg = '') {
  loginMsg = msg; screen = 'login'; rec = null; shell({})
  const e1 = h('input', { id: 'le', class: 'inp', type: 'email', autocomplete: 'username', autocapitalize: 'none', required: true }), p1 = h('input', { id: 'lp', class: 'inp', type: 'password', autocomplete: 'current-password', required: true }), er = h('p', { class: 'err', role: 'alert' }, msg ? t(msg) : '')
  const b = h('button', { class: 'btn gold full', style: 'min-height:56px' }, t('signIn'))
  main.replaceChildren(h('div', { style: 'padding-top:24px' }, h('p', { class: 'stepno' }, t('title')), h('h1', null, t('loginT')), h('p', { class: 'why', style: 'margin-bottom:28px' }, t('login')), er.textContent ? h('div', { style: 'margin-bottom:20px' }, er) : null,
    h('form', { onsubmit: async (ev) => {
      ev.preventDefault(); b.disabled = true; er.textContent = ''
      try {
        const r = await fetch(API + '/auth/v1/token?grant_type=password', { method: 'POST', headers: { 'Content-Type': 'application/json', apikey: KEY }, body: JSON.stringify({ email: e1.value.trim(), password: p1.value }) })
        const j = await r.json()
        if (!r.ok) throw Object.assign(new Error('login'), { code: 'login' })
        start(await api('open', { language: lang }, j.access_token))
      } catch (e) { b.disabled = false; const k = e.code === 'login' ? 'eLogin' : e.code === 'not_athlete' ? 'eAthlete' : 'eNet'; er.textContent = t(k); if (!er.isConnected) b.before(er) }
    } }, h('div', { class: 'field' }, h('label', { class: 'lb', for: 'le' }, t('email')), e1), h('div', { class: 'field' }, h('label', { class: 'lb', for: 'lp' }, t('pass')), p1), b),
    h('p', { style: 'margin-top:16px' }, h('a', { href: APP + '/zapomenute-heslo' }, t('forgot')))))
}

// ------------------------------------------------------------------ start
function setLang(l, save) {
  if (l === lang && save) return
  lang = l; document.documentElement.lang = l
  history.replaceState(null, '', PATHS[l] + location.hash)
  if (save && rec) { metaDirty = ++seq; remember(); schedule() }
}
$('lang').addEventListener('click', (e) => { const l = e.target.dataset?.l; if (l && l !== lang) { setLang(l, true); render(true) } })

function start(r) {
  rec = { token: r.token, status: r.status, name: r.name }
  A = r.answers ?? {}; parent = r.parent_consent ?? null; step = r.step ?? 0
  if (location.hash.slice(1) !== r.token) history.replaceState(null, '', location.pathname + '#' + r.token)
  store.set('str2g-intake-last', r.token)
  if (rec.status !== 'draft') { store.del(cacheKey()); go('done'); return }
  // co se nestihlo uložit (offline), má přednost před serverem; ostatní pole bere ze serveru
  const c = store.get(cacheKey())
  if (c?.pending?.length || c?.parentDirty) {
    for (const p of c.pending) { const [s, k] = p.split('.'); if (c.A?.[s] && k in c.A[s]) (A[s] ??= {})[k] = c.A[s][k]; else if (A[s]) delete A[s][k]; pending.set(p, ++seq) }
    if (c.parentDirty) { parent = c.parent; parentDirty = ++seq }
    step = c.step ?? step; schedule(200)
  }
  if (r.language && r.language !== lang && step > 0) setLang(r.language)
  // jméno z účtu předvyplnit, ať se nepíše dvakrát
  if (!A.basics?.full_name && r.name && step === 0) put('basics', 'full_name', r.name)
  go('intro')
}
async function boot() {
  loadScreen()
  const m = location.hash.match(/^#([0-9a-f]{64})$/), token = m?.[1] ?? store.get('str2g-intake-last')
  if (location.hash.length > 1 && !m) return loginScreen('eLink')
  if (!token) return loginScreen()
  rec = { token }
  try { start(await api('open')) } catch (e) {
    if (e.code === 'expired' || e.code === 'bad_link') { store.del('str2g-intake-last'); return loginScreen(!m ? '' : e.code === 'expired' ? 'eExpired' : 'eLink') }
    const c = store.get(cacheKey())
    if (c) { start({ token, status: 'draft', name: c.name, answers: c.A, parent_consent: c.parent, step: c.step, language: c.lang }); status('offline'); return }
    main.replaceChildren(h('h1', null, t('title')), h('p', { class: 'lead' }, t('eNet')), h('button', { type: 'button', class: 'btn gold full', style: 'margin-top:24px', onclick: boot }, t('again')))
  }
}
addEventListener('hashchange', () => { if (location.hash.length > 1 && location.hash.slice(1) !== rec?.token) location.reload() })
boot()
