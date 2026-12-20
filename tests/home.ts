import { readFileSync } from 'node:fs'
import { makeWorld } from '../src/rules/world'
import { makeSky } from '../src/rules/sky'
const raw = readFileSync('public/world/home.bin')
export const home = {
  ...JSON.parse(readFileSync('public/world/home.json', 'utf8')),
  data: new Int16Array(raw.buffer, raw.byteOffset, raw.length / 2),
}
export const seed = 'ilish-4821',
  world = makeWorld({ seed, home }),
  sky = makeSky({ seed, season: 'winter' })
