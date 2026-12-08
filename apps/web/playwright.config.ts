import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "tests/e2e",
  use: {
    channel: process.env.PLAYWRIGHT_CHANNEL,
    baseURL: process.env.WEB_BASE_URL ?? "http://127.0.0.1:3000",
  },
  // Server-rendered fetches need their own backend; leave the regular app running.
  webServer: {
    command:
      "node tests/e2e/prepare-recovery.mjs && npm run dev -- .next/recovery-app --webpack --hostname 127.0.0.1 --port 3175",
    port: 3175,
    env: {
      API_BASE_URL: "http://127.0.0.1:3176",
      NEXT_TELEMETRY_DISABLED: "1",
    },
    reuseExistingServer: false,
    timeout: 120000,
  },
});
