import test from 'node:test'
import assert from 'node:assert/strict'
import { world, sky, home, seed } from './home'
import { tile } from '../src/render/tiles'
import { makeRng } from '../src/rules/rng'
import { WAVES, heightAt } from '../src/render/look'
import { Voyage, startRun } from '../src/sim/voyage'
import { distance, falling } from '../src/sim/net'
import { Course } from '../src/sim/course'
import { angle } from '../src/sim/weather'
import { bids, price, settle } from '../src/rules/market'
import { act, iced } from '../src/rules/run'
const dt = 1 / 60
const input = { axis: 0, turn: 0, action: false, wait: false, bail: false, row: false, trim: 0 }
test('sample ten five-minute routes through the actual orthographic footprint', () => {
  const means: number[] = []
  for (let i = 0; i < 10; i++) {
    let water = 0,
      total = 0
    for (let t = 0; t < 300; t += 3) {
      const x = (i - 5) * 310 + Math.sin(i * 1.1) * t * 6,
        z = 430 + t * 9
      if (world.edge(x, z) < 5) continue
      const h = world.edge(x, z) < 120 ? 56 : 92
      for (let j = 0; j < 24; j++)
        for (let k = 0; k < 16; k++) {
          const a = (((j + 0.5) / 24 - 0.5) * h * 16) / 9 / Math.SQRT2,
            b = ((k + 0.5) / 16 - 0.5) * h * Math.sqrt(1.5)
          if (world.edge(x + a + b, z - a + b, sky.tide(330 + t)) > 3) water++
          total++
        }
    }
    means.push(Math.round((water * 1000) / total) / 10)
    assert.ok(water / total >= 0.7)
  }
  console.log('Water coverage %', means)
})
test('twenty random offshore views contain at least six visible props', () => {
  const rng = makeRng('twenty')
  let min = Infinity
  for (let i = 0; i < 20; i++) {
    const x = rng.range(-9000, 9000),
      z = rng.range(500, 7400)
    if (world.edge(x, z) < 60) {
      i--
      continue
    }
    let count = 0
    for (let a = Math.floor((x - 90) / 128); a <= Math.floor((x + 90) / 128); a++)
      for (let b = Math.floor((z - 90) / 128); b <= Math.floor((z + 90) / 128); b++) {
        for (const [, X, Z, , , Y] of tile(a * 128, b * 128, world).props)
          if (
            Math.abs(X - x - Z + z) < (56 * 16) / 9 / Math.SQRT2 &&
            Math.abs(X - x + Z - z - 2 * Y) < 56 * Math.sqrt(1.5)
          )
            count++
      }
    min = Math.min(min, count)
  }
  console.log('Minimum in view', min)
  assert.ok(min >= 6)
})
test('wave continuity on origin shifts over 500 km east', () => {
  for (let x = 0; x <= 50000; x += 10) {
    const origin = Math.round(x / 2048) * 2048
    assert.ok(Math.abs(x - origin) <= 1024)
    for (const [a, b, L] of WAVES) {
      const k = (Math.PI * 2) / L,
        phase = 2 * Math.PI * (((a * origin) / L) % 1)
      assert.ok(
        Math.abs(Math.sin(k * (a * x + b * 707)) - Math.sin(k * (a * (x - origin) + b * 707) + phase)) < 1e-9,
      )
    }
    assert.ok(Number.isFinite(heightAt(x, 707, 2, 1)))
  }
})
test('sail 14 km to the beach without diesel or a tow', () => {
  const g = new Voyage(startRun(seed, 'monsoon'), home, true),
    r = g.run,
    b = r.boat
  b.z += 1400
  b.diesel = 0
  b.cans = 0
  r.move.fast = false
  r.rig.sail = true
  b.ry = Math.PI
  const p = g.world.known[0]
  for (let i = 0; i < 60 * 600 && distance(b, p) > 32; i++) {
    const delta = angle(Math.atan2(p.x - b.x, p.z - b.z) - b.ry)
    const trim = Math.abs(angle(Math.PI / 2 - g.sky.wind(r.t).to - b.ry)) / 2
    g.step(dt, { ...input, trim: Math.sign(trim - r.rig.trim), turn: Math.min(1, Math.max(-1, -delta * 3)) })
  }
  console.log('Sail end', Math.round(distance(b, p)), r.t - 330)
  assert.equal(b.diesel, 0)
  assert.ok(distance(b, p) <= 32)
})
test('first voyage from push-off to an auction using live motion and the route guide', () => {
  const g = new Voyage(startRun('jhau-1012', 'winter'), home, true),
    r = g.run,
    b = r.boat
  for (let i = 0; i < 60 * 38; i++) {
    if (g.shoals[0]?.d < 48 && g.depth > 2) break
    g.step(dt, { ...input, axis: 1 })
  }
  g.begin()
  assert.ok(r.net, 'shoot')
  while (r.net.phase === 'shoot' && r.t < 390) g.step(dt, { ...input, axis: 1 })
  assert.ok(r.net.cover > 0.45)
  while (r.net.soak < 130 && r.t < 650) g.step(dt, { ...input, wait: true })
  g.begin()
  while (!r.sort && r.t < 680) g.step(dt, { ...input, action: falling(r.net!) })
  assert.ok(r.sort!.kg > 0)
  r.sort!.turtle = false
  g.stow()
  const route = new Course(),
    port = g.world.known[1]
  let elapsed = 0
  for (; elapsed < 60 * 480 && !g.port; elapsed++) {
    const p = route.next(g.world, b, port, g.sky.tide(r.t), r.t)
    const delta = angle(Math.atan2(p.x - b.x, p.z - b.z) - b.ry)
    g.step(dt, { ...input, turn: Math.max(-1, Math.min(1, -delta * 3)), axis: Math.abs(delta) > 0.6 ? 0 : 1 })
  }
  console.log('First arrival at auction in seconds', g.clock)
  assert.ok(g.clock < 600)
  assert.equal(g.port?.id, 'alipur')
  const lot = r.hold[0],
    calls = bids(r.seed, r.t, port, lot, price(r.seed, g.sky, port, lot.k, r.t, r.sold))
  act.sell(r, 0, settle(lot, calls[1], r.t, iced(r), r.dadon), port.id)
  assert.ok(r.earned > 0)
})
