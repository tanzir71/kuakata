// Handover bot running the TypeScript rules. Use npm run test:rules.
import type { Season } from '../src/rules/tuning'
import type { Place } from '../src/rules/world'
import type { Offer } from '../src/rules/generator'
import fs from 'fs'
import path from 'path'
import { fileURLToPath } from 'url'
import { makeWorld } from '../src/rules/world.js'
import { makeSky } from '../src/rules/sky.js'
import { makeFish, SPECIES, fresh } from '../src/rules/fish.js'
import { price, bids, settle, fuelPrice, fuelStock } from '../src/rules/market.js'
import { survey, night } from '../src/rules/camp.js'
import { makeOffers, adrift, rescueIn, TYPES, TWISTS, heatAt } from '../src/rules/generator.js'
import { newRun, act, holdKg, iced, summary } from '../src/rules/run.js'
import { makeSaves } from '../src/rules/save.js'
import { makeRng } from '../src/rules/rng.js'
import { BOAT, DAY, GEAR, PRICES, SAVE, SCALE, YEAR } from '../src/rules/tuning.js'
const here = path.dirname(fileURLToPath(import.meta.url)),
  W = process.argv[2] || path.join(here, '../public/world'),
  raw = fs.readFileSync(path.join(W, 'home.bin')),
  home = {
    ...JSON.parse(fs.readFileSync(path.join(W, 'home.json'), 'utf8')),
    data: new Int16Array(raw.buffer.slice(raw.byteOffset, raw.byteOffset + raw.length)),
  }
/** What the player is promised. Written out here, not read from tuning.js, so a change there cannot quietly break a promise. */
const PROMISE = { shelterKm: 27, warnH: 3, tripKm: 150, rescueH: 20 }
let bad = 0
const ok = (c: unknown, m: string, x?: unknown) => {
    if (!c && bad++ < 25) console.log('FAIL', m, x ?? '')
  },
  med = (l: number[]) => [...l].sort((a, b) => a - b)[l.length >> 1],
  seasons = Object.keys(YEAR.start) as Season[],
  T0 = performance.now()
const kit = (seed: string, season: Season) => {
  const world = makeWorld({ seed, home }),
    sky = makeSky({ seed, season })
  return { seed, world, sky, fish: makeFish(world, sky, seed) }
}

// 1. the sea: shelter in reach from anywhere, for ever. Bars cover and uncover. The same seed gives the same sea
{
  let worst = 0,
    sum = 0,
    n = 0
  for (const seed of ['ilish-4821', 'jhau-0093', 'nona-7710']) {
    const w = makeWorld({ seed, home }),
      r = makeRng('pts' + seed)
    for (let i = 0; i < 2500; i++) {
      const far = i % 2 ? 9000 : 90000,
        x = r.range(-far, far),
        z = r.range(-200, i % 2 ? 6000 : 60000)
      if (w.edge(x, z) < 40) continue
      const p = w.places(x, z, 3200)[0],
        d = (Math.min(p ? p.d : 9e9, w.coast(x, z) / 0.82) * SCALE.realMPerM) / 1000
      if (d > worst) worst = d
      sum += d
      n++
      ok(d <= PROMISE.shelterKm, 'shelter out of reach', [seed, x | 0, z | 0, d])
    }
  }
  const w = makeWorld({ seed: 'a', home }),
    v = makeWorld({ seed: 'a', home }),
    u = makeWorld({ seed: 'b', home })
  let same = 0,
    diff = 0,
    bar = 0
  const r = makeRng('q')
  for (let i = 0; i < 4000; i++) {
    const x = r.range(-40000, 40000),
      z = r.range(300, 30000)
    if (w.edge(x, z) === v.edge(x, z)) same++
    if (w.edge(x, z) !== u.edge(x, z)) diff++
    if (w.edge(x, z, -1.2) < 0 && w.edge(x, z, 1.2) > 0) bar++
  }
  ok(same === 4000, 'same seed, same sea')
  ok(diff > 1200, 'another seed, another sea', diff)
  ok(bar > 5, 'bars come and go', bar)
  for (const p of w.known)
    if (p.kind !== 'sea')
      ok(w.edge(p.x, p.z) > 5 && w.edge(p.x, p.z) < 20, 'place by the water', [p.id, w.edge(p.x, p.z)])
  console.log(
    `sea: nearest shelter ${(sum / n).toFixed(1)} km on average, ${worst.toFixed(1)} km at worst, ${n} points out to 900 km`,
  )
}

// 2. the sky: every storm is announced, builds up, and leaves a clear day after it. Closed days match the law
{
  let storms = 0,
    minLead = 99,
    days = 0
  const lv: Record<string, number> = {}
  for (const season of seasons)
    for (let s = 0; s < 12; s++) {
      const { sky } = kit('sky' + s, season)
      let last = null
      for (let d = 0; d < 240; d++) {
        days++
        const w = sky.storm(d)
        if (!w) continue
        storms++
        lv[w.name] = (lv[w.name] || 0) + 1
        const lead = (w.start - w.warn) / 60
        minLead = Math.min(minLead, lead)
        ok(lead >= PROMISE.warnH - 0.01, 'too little warning', lead)
        ok(sky.force(w.start - 61) === 0 || (last && last.end + 120 > w.start - 61), 'hits out of nowhere')
        ok(sky.force(w.start + 60) > 0.9, 'arrives')
        ok(sky.forecast(w.warn + 1)?.day === d || (last?.end ?? 0) > w.warn, 'radio knows')
        ok(!last || w.start > last.end + 240, 'two in a row', [last?.end, w.start])
        last = w
      }
    }
  const { sky } = kit('y', 'winter')
  let sea = 0,
    hil = 0
  for (let d = 0; d < 24; d++) {
    sea += +sky.bans(d).sea
    hil += +(sky.bans(d).hilsa && !sky.bans(d).sea)
  }
  ok(sea === 4 && hil === 1, 'closed days', [sea, hil])
  let hi = -9,
    lo = 9
  for (let t = 0; t < 12000; t += 10) {
    hi = Math.max(hi, sky.tide(t))
    lo = Math.min(lo, sky.tide(t))
  }
  ok(hi < 1.3 && lo > -1.3 && hi > 1.1, 'tide range', [lo, hi])
  {
    let top = 0,
      n = 0
    for (let s = 0; s < 6; s++) {
      const { storm } = makeSky({ seed: 'sky' + s, season: 'autumn', gentle: true })
      for (let d = 0; d < 240; d++) {
        const w = storm(d)
        if (w) {
          n++
          top = Math.max(top, w.level)
        }
      }
    }
    ok(n > 50 && top === 2, 'gentler storms', [n, top])
  }
  console.log(
    `sky: ${storms} storms in ${days} days, shortest warning ${minLead.toFixed(1)} h`,
    lv,
    `tide ${lo.toFixed(2)} to ${hi.toFixed(2)} m`,
  )
}

// 3. offers: three, everywhere, always, and all of them possible
const checkOffers = (K: ReturnType<typeof kit>, offers: Offer[], ctx: { t: number }) => {
  ok(offers.length === 3, 'three offers')
  const ban = K.sky.bans(K.sky.dayOf(ctx.t))
  for (const j of offers) {
    ok(
      j.stages.length >= 2 && j.stages.every((s) => Number.isFinite(s.x) && Number.isFinite(s.z) && s.at),
      'stages',
      j.id,
    )
    ok(j.kms <= PROMISE.tripKm && j.diesel <= BOAT.tankL + BOAT.cans * BOAT.canL, 'too far', [
      j.type,
      j.kms,
      j.diesel,
    ])
    ok(j.pay > 0, 'pay')
    ok(!/undefined|NaN|null/.test(JSON.stringify(j.p) + j.stages.map((s) => s.at).join()), 'text', j.p)
    ok(!(ban.sea && TYPES[j.type].fishing), 'fishing on a closed day', j.type)
    ok(!(ban.hilsa && j.p.fish === 'Ilish'), 'hilsa on a closed day')
    ok(!j.by || j.by - ctx.t >= (j.kms / (BOAT.cruise * SCALE.kmhPerMps)) * 60 * 1.05, 'no time', [
      j.type,
      j.by === null ? null : j.by - ctx.t,
      j.kms,
    ])
  }
}
{
  let n = 0
  const types: Record<string, number> = {},
    tw: Record<string, number> = {}
  for (const season of seasons) {
    const K = kit('grid', season),
      ps: Place[] = [
        ...K.world.places(0, 0, 60000).filter((p) => p.kind === 'port'),
        ...K.world.known.filter((p) => p.id === 'kuakata'),
      ]
    for (const [q, place] of ps.entries())
      for (let i = 0; i < 18; i++) {
        const ctx = {
            seed: 'grid',
            trip: [0, 1, 3, 9, 40, 300][i % 6],
            place,
            t: (i * 1.4 + 0.25 + (i % 5) * 0.15 + ((q * 0.37) % 9)) * DAY,
            recent: { types: [], places: [] },
          },
          o = makeOffers(K.world, K.sky, ctx)
        checkOffers(K, o, ctx)
        n += 3
        for (const j of o) {
          types[j.type] = (types[j.type] || 0) + 1
          j.twists.forEach((q) => (tw[q] = (tw[q] || 0) + 1))
        }
      }
  }
  ok(Object.keys(types).length === Object.keys(TYPES).length, 'every kind of trip is used', types)
  ok(
    Object.keys(TWISTS).every((q) => tw[q] > 30),
    'every twist is used',
    tw,
  )
  console.log(`offers: ${n} checked`, types, tw)
}

// 4. lives. careful reads the sky and camps. careless never looks up. Both must always have something to do
function live(seed: string, season: Season, days: number, careful: boolean, cut = 0) {
  const K = kit(seed, season),
    { world, sky, fish } = K,
    r = makeRng('bot:' + seed + careful)
  let run = newRun({
    seed,
    season,
    ...(() => {
      const k = world.known.find((p) => p.id === 'kuakata')!
      return { x: k.x, z: k.z }
    })(),
  })
  const st = {
    hauls: 0,
    empty: 0,
    stranded: 0,
    worstWait: 0,
    storms: 0,
    camps: 0,
    trips: 0,
    idle: 0,
    log: [] as string[],
    fish: 0,
    night: 0,
    dry: 0,
  }
  let place = world.known.find((p) => p.id === 'kuakata')!,
    steps = 0
  const go = (x: number, z: number, why?: string) => {
    const B = run.boat,
      m = Math.hypot(x - B.x, z - B.z) * 1.15,
      hours = m / 100 / (BOAT.cruise * SCALE.kmhPerMps * GEAR.engine.steps[run.gear.engine].v)
    let left = m,
      safe = true
    while (left > 0 && !run.over) {
      const seg = Math.min(left, 220),
        f = 1 - (left - seg) / m
      if (B.diesel < (seg / 100) * BOAT.literPerKm && !act.can(run)) {
        st.dry++
        act.move(run, seg, 'row')
        act.pass(run, seg / 2.6 / 1)
        if (run.strength < 0.12) {
          strand('no diesel')
          return false
        }
      } else {
        act.move(run, seg)
        act.pass(run, (hours * 60 * seg) / m)
      }
      left -= seg
      B.x += (x - B.x) * Math.min(1, seg / (left + seg))
      B.z += (z - B.z) * Math.min(1, seg / (left + seg))
      if (!sail(seg / 100 / 9)) return false
    }
    B.x = x
    B.z = z
    return safe
  }
  const sail = (h: number) => {
    const B = run.boat,
      wv = sky.waveAt(world, B.x, B.z, run.t),
      over = wv - BOAT.waveOkM
    if (over > 0) {
      if (!act.hurt(run, over * 0.11 * h * (careful ? 0.7 : 1.2))) return sink()
      if (r.chance(over * 0.1 * h * GEAR.engine.steps[run.gear.engine].flood)) {
        strand('flooded')
        return false
      }
    }
    return true
  }
  const shoreNear = () => {
    const p = world.places(run.boat.x, run.boat.z, 4000)[0] || world.ports(run.boat.x, run.boat.z)[0]
    return world.snap({ ...p })
  }
  const sink = () => {
    const s = shoreNear(),
      alive = act.lose(run, s)
    st.log.push('lost')
    if (alive) place = world.ports(run.boat.x, run.boat.z)[0]
    return false
  }
  const strand = (why?: string) => {
    st.stranded++
    const wait = rescueIn(seed, run.t, {
      lamp: careful,
      flag: careful,
      vhf: run.gear.radio > 1,
      offKm: world.coast(run.boat.x, run.boat.z) / 100,
    })
    st.worstWait = Math.max(st.worstWait, wait)
    ok(wait <= PROMISE.rescueH * 60, 'nobody came', wait)
    act.pass(run, wait, { resting: true })
    const p = world.ports(run.boat.x, run.boat.z)[0]
    act.towed(run, p)
    place = p
  }
  const shelter = () => {
    const p =
      world.places(run.boat.x, run.boat.z, 3600).filter((q) => q.kind !== 'sea')[0] ||
      world.ports(run.boat.x, run.boat.z)[0]
    go(p.x, p.z, 'shelter')
    if (run.over) return
    const w = sky.forecast(run.t) || sky.now(run.t),
      until = Math.max(run.t + 60, w ? w.end + 60 : run.t + 300),
      spot = world.snap({ ...p })
    const camp = campAt(spot, until)
    st.storms += w ? 1 : 0
    return camp
  }
  const campAt = (p: Place, until: number) => {
    let s = null
    for (const d of [8, 14, 22])
      for (let a = 0; a < 16; a++) {
        const x = p.x + Math.cos(a * 0.3927) * d * 2,
          z = p.z + Math.sin(a * 0.3927) * d * 2
        if (world.edge(x, z) < -3) {
          const q = survey(world, sky, x, z, run.t)
          if (!s || q.above + q.cover > s.above + s.cover) s = { ...q, x, z }
        }
      }
    if (!s) s = { x: p.x, z: p.z }
    const o = night(world, sky, seed, s, {
      tarp: true,
      fire: careful,
      cooked: run.hold.length > 0 || run.money > 100,
      moored: careful ? 'both' : 'rope',
      from: run.t,
      to: until,
      kit: run.gear.camp,
    })
    st.camps++
    run.stats.nights++
    run.strength = Math.min(1, run.strength + o.rest)
    act.pass(run, until - run.t, { resting: true })
    if (!act.hurt(run, o.hull)) sink()
    ok(Number.isFinite(o.rest) && o.log.every((l) => l.t && l.d), 'camp', o)
    return o
  }
  const goPort = () => {
    const p = world.ports(run.boat.x, run.boat.z)[0]
    if (go(p.x, p.z, 'home') && !run.over) place = p
  }
  while (run.t < days * DAY && !run.over && steps++ < days * 14) {
    if (cut && steps % cut === 0) run = JSON.parse(JSON.stringify(run))
    const atPort = Math.hypot(run.boat.x - place.x, run.boat.z - place.z) < 60,
      day = sky.dayOf(run.t),
      night_ = sky.light(run.t) === 'night',
      w = sky.forecast(run.t, run.gear.radio > 0 || atPort)
    if (atPort) {
      for (let i = run.hold.length - 1; i >= 0; i--) {
        const q = run.hold[i],
          base = price(seed, sky, place, q.k, run.t, run.sold),
          b = bids(seed, run.t, place, q, base),
          prem = run.trip?.premium && SPECIES[q.k].en === run.trip.p.fish ? run.trip.premium : 1,
          s = settle(q, Math.max(b[1], careful ? b[2] * 0.97 : 0) * prem, run.t, iced(run), run.dadon)
        ok(s.tk >= 0 && s.q <= 1, 'sale', s)
        act.sell(run, i, s, place.id)
        st.fish = (st.fish || 0) + s.tk + s.dadon
      }
      if (run.trip) act.done(run, careful || r.chance(0.6))
      const tk = fuelPrice(seed, sky, place, run.t),
        stock = fuelStock(seed, sky, place, run.t)
      act.fuel(run, Math.min(stock, 60), tk)
      while (stock > 30 && run.boat.cans < BOAT.cans && run.money > tk * 10 + 400) {
        run.money -= tk * 10
        run.boat.cans++
      }
      if (run.money < 800 && run.boat.diesel < 12) {
        run.dadon += 4000
        run.money += 4000
      }
      const need = Math.min(40, (run.money - 300) / PRICES.icePerKg)
      if (run.ice < 30 && need > 5 && act.spend(run, Math.round(need * PRICES.icePerKg))) run.ice += need
      if (run.boat.hull < 0.75) {
        const pc = Math.min(
          Math.round((1 - run.boat.hull) * 100),
          Math.floor(run.money / 2 / PRICES.hullPer1pct),
        )
        if (pc > 0 && act.spend(run, pc * PRICES.hullPer1pct)) {
          run.boat.hull += pc / 100
          act.pass(run, 120)
        }
      }
      if (run.strength < 0.75 && act.spend(run, PRICES.mealTk)) act.eat(run)
      for (const k of ['radio', 'hold', 'net', 'engine', 'lamp', 'hull', 'camp'] as const) {
        const nx = GEAR[k].steps[run.gear[k] + 1]
        if (nx && run.money > nx.tk * 1.4 + 4000) act.buy(run, k)
      }
      const ctx = { seed, trip: run.trips, place, t: run.t, again: run.again, recent: run.recent },
        offers = makeOffers(world, sky, ctx)
      checkOffers(K, offers, ctx)
      const j = offers[careful ? (w && w.level > 1 ? 0 : r.int(0, 1)) : r.int(0, 2)]
      act.take(run, j)
      st.trips++
      if (
        (w && w.level > 0 && w.inMin < 420 && careful) ||
        run.strength < 0.35 ||
        (night_ && careful && r.chance(0.6))
      ) {
        const to = w && w.inMin < 420 ? w.end + 60 : run.t + 480
        act.pass(run, Math.max(60, to - run.t), { resting: true })
        run.strength = Math.min(1, run.strength + 0.7)
        st.idle++
        continue
      }
    }
    if (sky.bans(day).sea) {
      const s = run.trip?.stages.at(-1)
      if (s && s.place !== 'sea') {
        if (go(s.x, s.z) && !run.over) {
          const p = world.ports(s.x, s.z)[0]
          act.done(run, true)
          goPort()
        }
      } else act.pass(run, 300, { resting: true })
      continue
    }
    if (careful && w && w.inMin < 300) {
      if (atPort) {
        act.pass(run, w.end - run.t + 60, { resting: true })
      } else {
        const p = world.ports(run.boat.x, run.boat.z)[0]
        if ((p.d * 1.15) / 9 < w.inMin * 0.8) goPort()
        else shelter()
      }
      continue
    }
    const far = ((run.boat.diesel * 0.28) / BOAT.literPerKm) * 100,
      l = fish
        .near(run.boat.x, run.boat.z, run.t, Math.min(1500, Math.max(400, far)), run.fished)
        .filter((s) => world.coast(s.x, s.z) < (careful ? 2600 : 6000) && s.depth > 2)
    if (!l.length) {
      st.empty++
      const a = r.range(0.4, 2.7)
      let x = run.boat.x + Math.cos(a) * 500,
        z = run.boat.z + Math.sin(a) * 500
      if (world.edge(x, z) < 20) {
        x = run.boat.x
        z = run.boat.z + 420
      }
      if (world.edge(x, z) > 20) go(x, z)
      else act.pass(run, 60)
      if (run.boat.diesel < 8) goPort()
      continue
    }
    const s = l[careful ? 0 : Math.min(l.length - 1, r.int(0, 2))]
    if (!go(s.x, s.z) || run.over) continue
    const lamp = sky.light(run.t) === 'night',
      soak = careful ? 150 : 80
    if (lamp) st.night++
    const h = fish.haul(s, run.t + soak, {
      gear: lamp && r.chance(0.5) ? 'lamp' : 'drift',
      cover: r.range(0.35, 0.95),
      soak,
      skill: r.range(careful ? 0.5 : 0.25, 0.95),
      net: run.gear.net,
      lampGather: lamp ? fish.gather(soak, sky.moon(run.t), run.gear.lamp) : 1,
    })
    st.hauls++
    act.pass(run, soak + 30)
    if (!sail((soak + 30) / 60)) continue
    run.boat.diesel = Math.max(0, run.boat.diesel - (lamp ? (BOAT.lampLperH * soak) / 60 : 0))
    const B = sky.bans(sky.dayOf(h.items[0]?.t ?? run.t))
    ok(
      !h.items.some((q) => q.k === 'ilish' && (B.hilsa || (B.jatka && q.size === 'small'))),
      'caught what the law protects',
      h,
    )
    act.stow(run, h)
    fish.mark(run.fished, s, run.t, 0.5)
    for (const q of adrift(world, sky, seed, run.boat.x, run.boat.z, run.t, 200)) {
      ok(world.edge(q.x, q.z) > 5, 'adrift on land', q)
      if (q.kind === 'jerrycan' && q.d < 150) run.boat.diesel = Math.min(BOAT.tankL, run.boat.diesel + q.l)
    }
    const full = holdKg(run) > GEAR.hold.steps[run.gear.hold].kg * 0.8,
      low =
        run.boat.diesel <
        (Math.hypot(run.boat.x - place.x, run.boat.z - place.z) / 100) * BOAT.literPerKm * 1.5 + 3,
      tired = run.strength < 0.3,
      old = run.hold.length && run.t - run.hold[0].t > (careful ? 900 : 2200)
    if (full || low || old) goPort()
    else if (tired || (careful && sky.light(run.t) === 'night' && run.strength < 0.6)) {
      if (careful) {
        const p = world.places(run.boat.x, run.boat.z, 2500)[0]
        if (p && go(p.x, p.z) && !run.over) campAt(world.snap({ ...p }), run.t + 420)
      } else (act.pass(run, 240, { resting: true }), (run.strength = Math.min(1, run.strength + 0.25)))
    }
  }
  ok(steps < days * 14, 'stuck', [seed, season, run.t / DAY, steps])
  return { run, st, days: run.t / DAY }
}
for (const careful of [true, false]) {
  const L: ReturnType<typeof live>[] = []
  for (let i = 0; i < 48; i++) L.push(live('life-' + i, seasons[i % 4], 30, careful))
  const tot = (f: (q: ReturnType<typeof live>) => number) => L.reduce((a, q) => a + f(q), 0),
    days = tot((q) => q.days)
  console.log(
    `${careful ? 'careful' : 'careless'}: ${days.toFixed(0)} days, median ${Math.round(med(L.map((q) => q.run.earned / q.days)))} Tk earned a day, ${(tot((q) => q.st.hauls) / days).toFixed(1)} hauls a day, ${Math.round((100 * tot((q) => q.st.fish || 0)) / tot((q) => q.run.earned))}% of it from fish, ${Math.round(med(L.map((q) => q.run.stats.kg / Math.max(1, q.st.hauls))))} kg a haul, ${(tot((q) => q.run.stats.km) / days).toFixed(0)} km a day, ${tot((q) => q.run.stats.boatsLost)} boats lost, ${tot((q) => q.st.stranded)} times stranded (longest wait ${(Math.max(...L.map((q) => q.st.worstWait)) / 60).toFixed(1)} h), ${tot((q) => q.st.camps)} camps, ${tot((q) => q.st.night)} night hauls, dadon cleared in ${L.filter((q) => q.run.dadon <= 0).length} of ${L.length}, runs over early ${L.filter((q) => q.run.over).length}`,
  )
  if (careful) {
    ok(
      L.filter((q) => q.run.over).length <= 2,
      'careful play should live',
      L.filter((q) => q.run.over).length,
    )
    ok(med(L.map((q) => q.run.earned / q.days)) > 2500, 'careful play should pay')
  } else ok(tot((q) => q.run.stats.boatsLost) > 5, 'careless play should cost boats')
}

// 5. same seed, same life. Saving and loading changes nothing
{
  const a = live('same', 'monsoon', 12, true),
    b = live('same', 'monsoon', 12, true, 3)
  ok(JSON.stringify(a.run) === JSON.stringify(b.run), 'resume equals no break')
}
// 6. camp: a red spot floods, a green one does not
{
  const K = kit('camp', 'monsoon')
  let red = 0,
    wet = 0,
    green = 0,
    dry = 0
  for (const p of K.world.places(0, 0, 4000).filter((q) => q.kind === 'char'))
    for (const d of [0, 6, 12, 20, 30, 44]) {
      const x = p.x + d,
        z = p.z,
        t = 1140 + d * 60
      if (K.world.edge(x, z) > -2) continue
      const s = survey(K.world, K.sky, x, z, t),
        o = night(
          K.world,
          K.sky,
          'camp',
          { x, z },
          { tarp: true, fire: true, cooked: false, moored: 'both', from: t, to: t + 540 },
        )
      const f = o.log.some((l) => l.k === 'tide')
      if (s.dry) {
        green++
        dry += +!f
      } else {
        red++
        wet += +f
      }
    }
  ok(red && wet === red, 'red spots flood', [red, wet])
  ok(green && dry === green, 'green spots stay dry', [green, dry])
  console.log(`camp: ${green} dry spots, ${red} wet ones`)
}
// 7. fish: some within 12 km of the beach at any hour of any day when the sea is open
{
  let least = 99,
    sum = 0,
    n = 0
  for (const season of seasons) {
    const K = kit('many', season)
    for (let d = 0; d < 24; d++)
      for (const h of [6, 12, 18, 23]) {
        const l = K.fish.near(0, 500, d * DAY + h * 60, 1200)
        least = Math.min(least, l.length)
        sum += l.length
        n++
      }
  }
  ok(least >= 2, 'an empty sea', least)
  console.log(`fish: ${(sum / n).toFixed(1)} shoals within 12 km of Kuakata, never fewer than ${least}`)
}
// 8. saves: newest wins, a torn write falls back, full or blocked storage still plays
class Fake {
  m: Map<string, string>
  max: number
  constructor(max = 1e9) {
    this.m = new Map()
    this.max = max
  }
  getItem(k: string) {
    return this.m.get(k) ?? null
  }
  setItem(k: string, v: string) {
    let s = v.length
    for (const [q, w] of this.m) if (q !== k) s += w.length
    if (s > this.max) throw new Error('quota')
    this.m.set(k, v)
  }
  removeItem(k: string) {
    this.m.delete(k)
  }
}
{
  const st = new Fake(),
    s = makeSaves(st),
    run = live('save', 'winter', 6, true).run
  run.over = null
  for (let i = 1; i <= 5; i++) {
    run.money = i
    s.saveRun(run)
  }
  ok(s.loadRun()?.money === 5, 'newest slot')
  const top = [...st.m]
    .filter(([k]) => /run\.[ab]/.test(k))
    .sort((x, y) => JSON.parse(y[1]).n - JSON.parse(x[1]).n)[0][0]
  console.log(`save: ${(st.m.get(top)!.length / 1000).toFixed(1)} KB after six days`)
  st.m.set(top, st.m.get(top)!.slice(0, 80))
  ok(s.loadRun()?.money === 4, 'torn write falls back')
  for (let i = 0; i < 70; i++) s.addRun({ ...summary(run, i), id: 'r' + i, score: (i * 37) % 1000, when: i })
  ok(s.runs().length === SAVE.keepRuns, 'keeps the best')
  const s2 = makeSaves(new Fake())
  ok(
    s2.importAll(s.exportAll(), true).added === SAVE.keepRuns && s2.loadRun()?.money === 4,
    'export and import',
  )
  ok(!s2.importAll('junk').ok, 'bad import refused')
  const none = makeSaves({
    getItem() {
      throw 1
    },
    setItem() {
      throw 1
    },
    removeItem() {},
  })
  ok(!none.persistent && none.saveRun(run) && none.loadRun(), 'plays on without storage')
  ok(summary(run).seed === 'save', 'summary')
}
console.log(
  `heat ${[0, 5, 10, 30, 100].map((i) => heatAt(i).toFixed(2)).join(' ')}. ${((performance.now() - T0) / 1000).toFixed(0)} s`,
)
console.log(bad ? bad + ' problems' : 'all good')
process.exit(bad ? 1 : 0)
