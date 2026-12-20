import { encounters } from '../src/sim/offshore'
import test from 'node:test'
import assert from 'node:assert/strict'
import { home, world, sky, seed } from './home'
import { drive, motion } from '../src/sim/boat'
import { course, clear } from '../src/sim/course'
import { startRun, Voyage } from '../src/sim/voyage'
import { sailSpeed } from '../src/sim/offshore'
import { cast, lay, pull, falling, distance } from '../src/sim/net'
import { hit, seaStep } from '../src/sim/weather'
import { act, holdKg } from '../src/rules/run'
import { makeSaves } from '../src/rules/save'
import { makeSky } from '../src/rules/sky'
import { makeRng } from '../src/rules/rng'
import { GEAR } from '../src/rules/tuning'
import { accept } from '../src/sim/work'
test('no saleable catch when a soak runs into the closed season', () => {
  const g = game(),
    r = g.run
  const n = cast(r.boat, g.shoals[0])
  Object.assign(n, { soak: 150, cover: 1, good: 1, pulled: 1 })
  for (let i = 0; i < 24 && !g.closed; i++) r.t += 1440
  assert.equal(g.closed, true)
  g.finish(n)
  assert.equal(r.sort!.items.length, 0)
  assert.equal(r.sort!.kg, 0)
  assert.ok(r.sort!.back.length)
})
const dt = 1 / 60,
  idle = { axis: 0, turn: 0, action: false, wait: false, bail: false, row: false, trim: 0 }
const game = () => new Voyage(startRun(seed, 'winter'), home, true)
class Local {
  data = new Map<string, string>()
  getItem(k: string) {
    return this.data.get(k) ?? null
  }
  setItem(k: string, d: string) {
    this.data.set(k, d)
  }
  removeItem(k: string) {
    this.data.delete(k)
  }
}
test('Thrust, reverse, turn, cruise and true scale', () => {
  const r = startRun(seed, 'winter'),
    b = r.boat,
    m = motion()
  assert.equal(
    Math.round(
      distance(
        world.known[0],
        world.known.find((p) => p.id === 'bijoy')!,
      ) / 100,
    ),
    36,
  )
  Object.assign(b, { x: -5900, z: 4650, ry: 0 })
  m.fast = false
  for (let i = 0; i < 108; i++) drive(b, m, world, sky, 330, dt, 0, 1)
  assert.ok(Math.abs(m.v - 8.1) < 0.01)
  m.cruise = true
  let metres = 0
  for (let i = 0; i < 14400; i++) {
    m.cruise = true
    metres += drive(b, m, world, sky, 330 + i * dt, dt, 0, 1)
  }
  assert.ok(metres > 3560 && metres <= 3600)
  for (let i = 0; i < 240; i++) drive(b, m, world, sky, 570, dt, 1, -1)
  assert.ok(m.v < 0 && b.ry < 0)
})
test('Course rounds the river mouth and avoids banks', () => {
  const [from, to] = world.known
  for (const tide of [-0.95, 0, 1]) {
    const path = course(world, from, to, tide)
    let b = from,
      len = 0
    for (const p of path) {
      assert.ok(clear(world, b, p, tide, 1))
      len += distance(b, p)
      b = p as typeof b
    }
    assert.ok(len >= 1100 && len < 1600)
  }
})
test('Net cover, soak, pull quality, tear, stowing and saved haul', () => {
  const g = game(),
    s = g.shoals[0],
    b = g.run.boat
  Object.assign(b, { x: s.x - s.r, z: s.z })
  const n = (g.run.net = cast(b, s))
  for (let d = 0; d <= 2 * s.r; d += 2) lay(n, { x: s.x - s.r + d, z: s.z })
  assert.ok(n.cover > 0.94)
  n.phase = 'haul'
  n.soak = 180
  for (let i = 0; i < 600; i++) pull(n, dt, falling(n), 1)
  const saves = makeSaves<typeof g.run>(new Local())
  saves.saveRun(g.run)
  const loaded = saves.loadRun()!
  assert.deepEqual(loaded.net, n)
  for (let i = 0; i < 1300 && !pull(n, dt, falling(n), 1); i++) {}
  assert.ok(n.good >= 0.99 && !n.torn)
  g.finish(n)
  g.run.sort!.turtle = false
  g.stow()
  assert.ok(holdKg(g.run) > 0)
  const bad = cast(b, s)
  for (let i = 0; i < 950; i++) pull(bad, dt, true, 1)
  assert.ok(bad.torn)
})
test('Food, load, ice melt and engine consumption', () => {
  const r = startRun(seed, 'winter')
  act.pass(r, 600)
  assert.ok(Math.abs(r.ice - 11) < 0.01)
  assert.ok(r.strength < 0.7)
  act.eat(r)
  assert.equal(r.strength, 1)
  act.move(r, 1000, 'engine', true)
  assert.ok(Math.abs(r.boat.diesel - 16.32) < 0.01)
  assert.ok(act.can(r))
  assert.equal(r.boat.cans, 0)
})
test('Beam seas, slamming, bailing and drogue', () => {
  const g = game(),
    r = g.run
  hit(r, 2.1, Math.PI / 2)
  assert.ok(Math.abs(r.boat.water - 0.14) < 0.001)
  r.move.v = 15
  hit(r, 2.1, 0)
  assert.equal(r.weather.slam, 1)
  r.weather.drogue = true
  hit(r, 2.1, Math.PI / 2)
  assert.ok(Math.abs(r.boat.water - 0.21) < 0.001)
  for (let i = 0; i < 60; i++) seaStep(r, g.world, g.sky, dt, true)
  assert.ok(Math.abs(r.boat.water - 0.13) < 0.001)
})
test('Level three storm, open water versus shelter and calm checkpoint', () => {
  const r = startRun(seed, 'monsoon'),
    g = new Voyage(r, home, true)
  let storm
  for (let i = 6; i < 600; i++) {
    storm = g.sky.storm(i)
    if (storm?.level === 3) break
  }
  assert.equal(storm!.level, 3)
  r.t = storm!.start - 200
  g.checkpoint()
  r.t = storm!.start + 60
  const t = r.t
  const open = g.sky.waveAt(world, -5900, 4500, t)
  const lee = world.known.find((p) => p.id === 'bijoy')!
  assert.ok(open > 2 && g.sky.waveAt(world, lee.x, lee.z, t) < 1.1)
  const safe = JSON.parse(r.quiet)
  assert.equal(safe.t, storm!.start - 200)
  for (let i = 0; i < 30; i++) hit(r, open, Math.PI / 2)
  assert.ok(r.boat.hull === 0 || r.boat.water >= 1)
})
test('Run dry, sail and wait for rescue', () => {
  assert.equal(sailSpeed({ to: 0, kmh: 20 }, Math.PI / 2, 0), 4)
  assert.equal(sailSpeed({ to: 0, kmh: 20 }, -Math.PI / 2, 0), 0)
  const g = game(),
    r = g.run
  Object.assign(r.boat, { x: 0, z: 1400, diesel: 0, cans: 0 })
  g.scan()
  g.signal()
  const due = r.rig.rescue
  assert.ok(due - r.t <= 1200)
  r.t = due - 0.01
  g.step(dt, { ...idle })
  assert.ok(r.boat.diesel >= 5 && g.port)
})
test('200 jobs without a dead end through the live stage rules', () => {
  const g = game(),
    r = g.run,
    types = new Set<string>(),
    twists = new Set<string>()
  const random = makeRng('work')
  for (let i = 0; i < 200; i++) {
    const port = world.known[i % 2]
    Object.assign(r.boat, { x: port.x, z: port.z, diesel: 40, water: 0, hull: 1 })
    g.scan()
    const offers = g.offers
    assert.equal(offers.length, 3)
    const job = random.pick(offers)
    types.add(job.type)
    job.twists.forEach((t) => twists.add(t))
    accept(g, job)
    for (let j = 0; r.trip && j < 5; j++) {
      const s = g.job!
      Object.assign(r.boat, { x: s.x, z: s.z })
      g.scan()
      if (s.kind === 'catch') r.hold = [{ k: s.fish!, kg: s.kg!, gear: s.gear, t: r.t, q: 1 }]
      if (s.kind === 'camp') {
        const p = g.world
          .near(s.x, s.z)
          .find((c) => c.x.toFixed() === s.x.toFixed() && c.z.toFixed() === s.z.toFixed())!
        r.boat.x = p.x + p.a * Math.cos(p.turn)
        r.boat.z = p.z + p.a * Math.sin(p.turn)
        g.camp('land')
        assert.ok(r.camp)
        g.camp('sleep')
        g.camp('return')
        continue
      }
      if (s.kind === 'land')
        while (
          (job.twists.includes('night') && !g.night) ||
          (job.twists.includes('ebb') && g.sky.tide(r.t) < -0.6)
        )
          r.t += 5
      for (let k = 0; k < 1100 && r.stage === j && r.trip; k++) g.step(dt, { ...idle, action: true })
    }
    assert.equal(r.trips, i + 1, job.type + ' ' + g.job?.kind)
    r.t += 120
    r.hold = []
  }
  console.log('Live stage types', types.size, 'twists', twists.size)
  assert.equal(types.size, 10)
})
test('obstacle grace and cutting a fouled drift net', () => {
  const r = game().run
  r.move.fast = false
  r.move.v = 9
  const p = { x: r.boat.x, z: r.boat.z + 3, k: 'net_floats', ry: 0, id: 'floats' }
  for (let i = 0; i < 179; i++) encounters(r, [p], dt, false)
  assert.equal(r.rig.foul, 0)
  for (let i = 0; i < 3; i++) encounters(r, [p], dt, false)
  assert.ok(r.rig.foul > 0)
  for (let i = 0; i < 241; i++) encounters(r, [p], dt, true)
  assert.equal(r.rig.foul, 0)
  assert.equal(r.dadon, 45300)
})
