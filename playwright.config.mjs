import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  reporter: [['list'], ['html', { outputFolder: 'playwright-report', open: 'never' }]],
  use: { baseURL: 'http://localhost:4321', trace: 'retain-on-failure' },
  webServer: {
    command: 'npm run preview -- --host localhost',
    url: 'http://localhost:4321/presenter-sdk-docs/',
    reuseExistingServer: !process.env.CI,
  },
});
