import { test, expect } from '@playwright/test'
test('Open, sail, reload and resume', async ({ page }, info) => {
  const label = info.project.name,
    full = label === 'desktop' || label === 'phone'
  const issues: string[] = []
  page.on('pageerror', (e) => issues.push(e.message))
  page.on('console', (msg) => {
    if (msg.type() === 'error') issues.push(msg.text())
  })
  page.on('response', (r) => {
    if (!r.ok() && r.status() !== 304) issues.push(r.url() + ' ' + r.status())
  })
  const shot = async (name: string) => {
    if (full) await page.screenshot({ path: 'local-reports/' + label + '-' + name + '.png' })
  }
  const press = async (name: string) =>
    page.getByRole('button', { name, exact: true }).click({ timeout: 12000 })
  try {
    await page.goto(process.env.KUAKATA_URL || '/')
    await page.getByText('New run').waitFor({ timeout: 12000 })
    await shot('title')
    const labels = page.locator('.intro .p-paper')
    expect(await labels.count()).toBeGreaterThan(0)
    expect(
      await labels.evaluateAll((nodes) =>
        nodes.every((node) => getComputedStyle(node).color === 'rgb(20, 34, 58)'),
      ),
    ).toBe(true)
    await press('New run')
    await page.getByRole('textbox').fill('ilish-4821')
    await press('Set out')
    await expect(page.getByText('Kuakata', { exact: true })).toBeVisible()
    await page.waitForTimeout(700)
    await shot('beach')
    if (label === 'desktop') {
      await page.locator('#strip svg').first().hover()
      await expect(page.locator('#tideReadout')).toHaveText(/\d\d:\d\d · -?\d\.\d m/)
      await page.mouse.move(1, 1)
      await expect(page.locator('#tideReadout')).toBeHidden()
    }
    if (full) {
      await press('Work')
      await shot('jobs')
      await press('Leave')
    }
    if (label === 'phone' || label === 'webkit') {
      await page.getByRole('button', { name: 'Cruise' }).tap()
    } else await page.keyboard.down('w')
    await page.waitForTimeout(2200)
    await shot('sailing')
    await expect(page.locator('#boat')).not.toContainText('At anchor')
    if (full) {
      await page.waitForTimeout(57800)
      await shot('offshore')
    }
    await page.keyboard.up('w')
    const snagged = await page
      .locator('#action')
      .innerText()
      .then((label) => label.includes('Cut free'))
    await page.keyboard.press('Escape')
    await expect(page.getByText('Paused')).toBeVisible()
    await page.reload()
    await press('Back to sea')
    await expect(page.locator('#strip')).toContainText('Day 1')
    await expect(page.locator('.mark')).toBeInViewport()
    await shot('resume')
    if (full) {
      await expect(page.locator('#location')).not.toContainText('Kuakata')
      // A straight cruise can catch another crew's drift net. Check the save and cut it loose.
      if (snagged) {
        const cut = page.locator('#action button')
        await expect(cut).toContainText('Cut free')
        await cut.hover()
        await page.mouse.down()
        await page.waitForTimeout(4500)
        await page.mouse.up()
        await expect(page.locator('#action')).not.toContainText('Cut free')
        if (label === 'phone') await page.getByRole('button', { name: 'Cruise', exact: true }).tap()
        else await page.keyboard.press('Shift')
      }
      await expect(page.locator('#boat')).not.toContainText('At anchor')
    }
    console.log(label, await page.locator('#hud').innerText())
    expect(issues).toEqual([])
  } finally {
    if (issues.length) console.log(label, issues.slice(0, 6))
  }
})
