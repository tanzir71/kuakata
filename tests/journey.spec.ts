import { test, expect, type Page } from '@playwright/test'
import { startRun, Voyage, type State } from '../src/sim/voyage'
import { makeSaves } from '../src/rules/save'
import { world, home, seed } from './home'
import { cast } from '../src/sim/net'
import { makeSky } from '../src/rules/sky'
const click = (p: Page, name: string) => p.getByRole('button', { name, exact: true }).click({ timeout: 9000 })
async function from(p: Page, r: State) {
  const db: any = {}
  const saves = makeSaves<State>({
    getItem: (k) => db[k] || null,
    setItem: (k, v) => {
      db[k] = v
    },
    removeItem: (k) => {
      delete db[k]
    },
  })
  saves.saveRun(r)
  await p.addInitScript((data) => {
    if (!sessionStorage.fixture) {
      Object.assign(localStorage, data)
      sessionStorage.fixture = 'set'
    }
  }, db)
  await p.goto('/')
  await click(p, 'Back to sea')
}
test.beforeEach(({ page }) => {
  page.on('pageerror', (error) => {
    throw error
  })
  page.on('console', (m) => {
    if (m.type() === 'error') throw Error(m.location().url + ' ' + m.text())
  })
})
test('shore walk, camp and dawn', async ({ page: p }) => {
  const g = new Voyage(startRun('jhau-1012', 'winter'), home, true)
  g.run.wood = 16
  await from(p, g.run)
  await click(p, 'Ashore')
  await p.keyboard.down('w')
  await p.waitForTimeout(3300)
  await p.keyboard.up('w')
  await p.keyboard.press('e')
  await click(p, 'Pitch here')
  await click(p, 'Tarpaulin')
  await click(p, 'Fire · 8 kg')
  await click(p, 'Cook a meal')
  await click(p, 'Sit by camp')
  await p.waitForTimeout(550)
  await p.screenshot({ path: 'local-reports/camp.png' })
  await p.keyboard.press('e')
  await click(p, 'Sleep till dawn')
  await click(p, 'Return to the boat')
  await expect(p.locator('#strip')).toContainText('Day 2')
})
test('auction, upgrades, retirement, PNG and import', async ({ page: p }) => {
  const r = startRun(seed, 'winter')
  Object.assign(r.boat, world.known[1])
  r.hold = [{ k: 'poa', kg: 20, q: 1, t: r.t }]
  await from(p, r)
  await p.keyboard.press('e')
  await click(p, 'Hear the buyers')
  await click(p, 'Take this call')
  await expect(p.getByText('Debt paid')).toBeVisible()
  await click(p, 'At the arot')
  await click(p, 'Boatyard')
  await click(p, 'Tk 2,200')
  await click(p, 'At the arot')
  await click(p, 'Cast off')
  await p.keyboard.press('Escape')
  await click(p, 'Sell the boat and end this run')
  await click(p, 'Sell and finish')
  const png = p.waitForEvent('download')
  await click(p, 'Save card')
  expect((await png).suggestedFilename()).toMatch(/png$/)
  const exp = p.waitForEvent('download')
  await click(p, 'Export')
  const file = await (await exp).path()
  await click(p, 'Past runs')
  const picker = p.waitForEvent('filechooser')
  await click(p, 'Import')
  await (await picker).setFiles(file!)
  await expect(p.getByText(/Added 0/)).toBeVisible()
})
test('mid haul survives reload', async ({ page: p }) => {
  const g = new Voyage(startRun('jhau-1012', 'winter'), home, true)
  const r = g.run,
    s = g.shoals[0]
  Object.assign(r.boat, { x: s.x, z: s.z })
  r.net = { ...cast(r.boat, s), phase: 'haul', pulled: 0.87, good: 0.85, cover: 1, soak: 175 }
  await from(p, r)
  await p.reload()
  await click(p, 'Back to sea')
  await expect(p.locator('#hint')).toContainText('87%')
  await p.keyboard.down('e')
  await expect(p.getByText('Sort the catch')).toBeVisible({ timeout: 12000 })
  await p.keyboard.up('e')
  await p.screenshot({ path: 'local-reports/catch.png' })
})
test('storm resumes at the calm checkpoint', async ({ page: p }) => {
  const g = new Voyage(startRun(seed, 'monsoon'), home, true),
    r = g.run,
    s = makeSky(r)
  let storm
  for (let i = 3; i < 140; i++) {
    storm = s.storm(i)
    if (storm?.level === 3) break
  }
  r.t = storm!.start - 195
  r.boat.x = 500
  r.boat.z = 1200
  g.checkpoint()
  r.weather.danger = true
  r.t = storm!.start + 45
  await from(p, r)
  await expect(p.locator('#strip')).toContainText(s.clock(storm!.start - 195))
})
test('disabled storage, navigation and first view', async ({ page: p }) => {
  await p.addInitScript(() => {
    Object.defineProperty(window, 'localStorage', {
      get: () => {
        throw Error('blocked')
      },
    })
  })
  await p.goto('/')
  await expect(p.getByText(/cannot save/)).toBeVisible()
  await click(p, 'New run')
  await click(p, 'Set out')
  await expect(p.locator('#location')).toContainText('Kuakata')
  const size = await p.evaluate(() =>
    performance
      .getEntriesByType('resource')
      .reduce((n, e) => n + (e as PerformanceResourceTiming).encodedBodySize, 0),
  )
  console.log('First view', size)
  expect(size).toBeLessThan(5000000)
  await p.keyboard.press('m')
  await p.screenshot({ path: 'local-reports/chart.png' })
  await click(p, 'Save mark')
  await click(p, 'Back')
  await expect(p.locator('.mark')).toBeInViewport()
})
test('offline restart after caching the assets', async ({ page: p, context }) => {
  await p.goto('/')
  await p.evaluate(async () => {
    await navigator.serviceWorker.ready
  })
  await p.waitForFunction(() => !!navigator.serviceWorker.controller)
  await context.setOffline(true)
  await p.reload()
  await click(p, 'New run')
  await click(p, 'Set out')
  await expect(p.locator('#strip')).toContainText('Day 1')
  await context.setOffline(false)
})
