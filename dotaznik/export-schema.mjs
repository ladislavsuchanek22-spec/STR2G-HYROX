// Vygeneruje popisky otázek pro záložku Dotazník ve Strong Coach.
import { writeFileSync } from 'node:fs'
import { SECTIONS, AREAS, MOVES, MOVE_OPTS } from './texts.js'
const data = { sections: SECTIONS.map(({ k, l, q }) => ({ k, l, q: q.filter((x) => x.k && !['parent', 'moves'].includes(x.t)) })), areas: AREAS.map(({ v, l }) => ({ v, l })), moves: MOVES.map(({ k, l, angle }) => ({ k, l, angle })), moveOpts: MOVE_OPTS }
writeFileSync(process.argv[2], JSON.stringify(data, null, 1) + '\n')
