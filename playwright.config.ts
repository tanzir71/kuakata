import { defineConfig } from '@playwright/test'
export default defineConfig({
  testDir: 'tests',
  testMatch: '*.spec.ts',
  timeout: 150000,
  workers: 1,
  reporter: 'list',
  use: { baseURL: 'http://127.0.0.1:4183', viewport: { width: 1440, height: 810 } },
  webServer: {
    command: 'npm run preview -- --host 127.0.0.1 --port 4183',
    port: 4183,
    reuseExistingServer: true,
  },
  projects: [
    { name: 'desktop', use: { browserName: 'chromium', channel: 'chrome' } },
    {
      name: 'phone',
      testMatch: ['graphics.spec.ts', 'play.spec.ts'],
      use: {
        browserName: 'chromium',
        channel: 'chrome',
        isMobile: true,
        hasTouch: true,
        viewport: { width: 844, height: 390 },
      },
    },
    { name: 'edge', testMatch: 'play.spec.ts', use: { browserName: 'chromium', channel: 'msedge' } },
    { name: 'firefox', testMatch: 'play.spec.ts', use: { browserName: 'firefox' } },
    {
      name: 'webkit',
      testMatch: 'play.spec.ts',
      use: { browserName: 'webkit', isMobile: true, hasTouch: true, viewport: { width: 844, height: 390 } },
    },
  ],
})
