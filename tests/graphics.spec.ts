import { test, expect } from '@playwright/test'
test('measure frame work while sailing', async ({ page }, info) => {
  const mobile = info.project.name === 'phone'
  await page.addInitScript(() => {
    const proto = WebGL2RenderingContext.prototype as any
    const counts = { calls: 0, faces: 0 },
      history: any[] = []
    for (const key of ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced']) {
      const method = proto[key]
      proto[key] = function (...args: number[]) {
        counts.calls++
        if (args[0] === 4)
          counts.faces +=
            ((key.startsWith('drawArrays') ? args[2] : args[1]) *
              (key.endsWith('Instanced') ? args.at(-1)! : 1)) /
            3
        return method.apply(this, args)
      }
    }
    ;(window as any).framesDone = history
    function frame(t: number) {
      if (counts.calls) history.push({ t, ...counts })
      counts.faces = counts.calls = 0
      requestAnimationFrame(frame)
    }
    requestAnimationFrame(frame)
  })
  await page.goto('/')
  await page.getByRole('button', { name: 'New run' }).click()
  await page.getByRole('button', { name: 'Set out' }).click()
  await page.waitForTimeout(1400)
  await page.screenshot({ path: 'local-reports/' + info.project.name + '-first.png' })
  await page.keyboard.press('Shift')
  await page.waitForTimeout(4500)
  const data = await page.evaluate(() => {
    const history = (window as any).framesDone as { t: number; calls: number; faces: number }[]
    const frames = history.filter((f) => f.t > history.at(-1)!.t - 2500)
    return {
      fps: ((frames.length - 1) * 1000) / (frames.at(-1)!.t - frames[0].t),
      calls: Math.max(...history.map((p) => p.calls)),
      triangles: Math.max(...history.map((p) => p.faces)),
    }
  })
  console.log(info.project.name, data)
  expect(data.calls).toBeLessThanOrEqual(mobile ? 120 : 250)
  expect(data.triangles).toBeLessThanOrEqual(mobile ? 200000 : 600000)
})
