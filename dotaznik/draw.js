// Kresby: silueta pro mapu těla a schémata záběru k videím. Čisté SVG řetězce.
const line = (pts, w) => `<polyline points="${pts}" stroke-width="${w}"/>`

// souřadnice středů oblastí v siluetě (viewBox 0 0 200 420). Zepředu má člověk pravou ruku vlevo od nás.
const X = { neck: [100, 60], shoulder: [61, 86], elbow: [46, 146], wrist: [36, 203], thoracic: [100, 106], lower_back: [100, 160], hip: [82, 203], thigh_front: [80, 254], thigh_back: [80, 254], knee: [79, 304], calf: [79, 340], ankle: [77, 394] }
export function spot(key, view) {
  const m = key.match(/^(.*)_([lr])$/)
  const [x, y] = X[m ? m[1] : key]
  if (!m) return [x, y]
  const mirrored = (view === 'front') === (m[2] === 'l')
  return [mirrored ? 200 - x : x, y]
}

export const body = (view) => `
<g fill="none" stroke="#333333" stroke-linecap="round" stroke-linejoin="round">
  ${line('100,48 100,70', 20)}
  ${line('64,88 49,146 38,196 35,212', 17)}${line('136,88 151,146 162,196 165,212', 17)}
  ${line('83,206 80,300 78,388', 30)}${line('117,206 120,300 122,388', 30)}
  ${line(view === 'front' ? '78,392 70,404' : '78,392 75,402', 17)}${line(view === 'front' ? '122,392 130,404' : '122,392 125,402', 17)}
</g>
<g fill="#333333"><ellipse cx="100" cy="28" rx="18" ry="22"/>
<path d="M62 78 Q100 66 138 78 Q142 100 131 130 Q126 160 133 196 Q134 216 118 220 L82 220 Q66 216 67 196 Q74 160 69 130 Q58 100 62 78Z"/></g>
<g fill="none" stroke="#4A4A4A" stroke-width="1.5" stroke-linecap="round">
${view === 'front' ? '<path d="M76 108 Q88 120 99 109 M101 109 Q112 120 124 108 M100 124 V176 M92 28h.1 M108 28h.1"/>' : '<path d="M100 80 V186 M80 96 Q88 112 82 124 M120 96 Q112 112 118 124 M84 214 Q92 222 99 214 M101 214 Q108 222 116 214"/>'}</g>`

const F = {
  squat: ['88,28', ['84,40 66,56 92,58 80,80 91,80', '84,40 108,42']],
  lunge: ['80,16', ['80,28 80,50 99,56 99,80 109,80', '80,50 70,72 54,75 56,81', '80,28 88,40 84,50']],
  hinge: ['107,25', ['96,32 66,45 73,63 70,80 81,80', '92,34 86,24', '72,43 66,32'], '<path class="g" d="M58 39 L116 13"/>'],
  overhead: ['80,30', ['80,41 80,60 80,80 90,80', '80,41 80,12'], '<circle class="gf" cx="80" cy="11" r="3.5"/>'],
  single_leg: ['80,17', ['80,28 80,51', '70,30 90,30', '70,30 58,44', '90,30 102,44', '77,51 77,80', '83,51 95,62 88,74']],
  run: ['88,16', ['84,28 76,50 95,54 89,70 97,73', '76,50 70,66 53,62', '84,28 95,39 104,31', '84,28 70,36 65,47']],
  wall_balls: ['76,30', ['72,42 56,57 81,59 70,80 81,80', '72,42 92,38'], '<circle class="g" cx="99" cy="33" r="7"/><path class="g" d="M126 10 V26 M99 22 V15" stroke-dasharray="none"/>'],
}
export function pose(k) {
  const [head, lines, extra = ''] = F[k]
  const [x, y] = head.split(',')
  return `<svg viewBox="0 0 160 90" class="pose" aria-hidden="true"><path class="fr" d="M14 4H4V14 M146 4H156V14 M4 76V86H14 M156 76V86H146"/><path class="fl" d="M24 82H136"/><circle class="hd" cx="${x}" cy="${y}" r="7"/>${lines.map((p) => `<polyline class="b" points="${p}"/>`).join('')}${extra}</svg>`
}
