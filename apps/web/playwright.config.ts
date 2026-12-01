import {defineConfig} from "@playwright/test";
export default defineConfig({testDir:"tests/e2e",use:{channel:process.env.PLAYWRIGHT_CHANNEL,baseURL:process.env.WEB_BASE_URL ?? "http://127.0.0.1:3000"}});
