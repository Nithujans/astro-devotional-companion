import { expect, test } from "@playwright/test";
import { createServer } from "node:http";
import { once } from "node:events";

test("web calculator preserves the longitude through a bilingual failure and retry", async ({
  page,
}) => {
  test.setTimeout(90000);
  let recovered = false;
  const requests: string[] = [];
  const backend = createServer((req, res) => {
    const url = new URL(req.url ?? "/", "http://localhost");
    res.setHeader("Content-Type", "application/json");
    if (url.pathname === "/api/v1/health/ready") {
      res.end(JSON.stringify({ status: "ready" }));
    } else if (url.pathname === "/api/v1/dasha/balance") {
      requests.push(url.search);
      res.statusCode = recovered ? 200 : 503;
      // Synthetic backend response for Virgo 12°00′.
      res.end(
        JSON.stringify(
          recovered
            ? {
                en: "Moon — 8 years, 6 months",
                ta: "சந்திரன் — 8 ஆண்டுகள், 6 மாதங்கள்",
              }
            : { detail: "Service unavailable" },
        ),
      );
    } else {
      res.writeHead(404).end();
    }
  });
  backend.listen(3176, "127.0.0.1");
  await once(backend, "listening");
  try {
    await page.goto("http://127.0.0.1:3175/");
    const sign = page.getByRole("combobox");
    const degrees = page.locator('input[name="deg"]');
    const minutes = page.locator('input[name="min"]');
    await sign.selectOption("5");
    await degrees.fill("12");
    await minutes.fill("0");
    await page.getByRole("button", { name: "Calculate" }).click();

    for (const [lang, message] of [
      ["en", "Could not reach the calculator. Try again."],
      ["ta", "கணிப்பானை அணுக முடியவில்லை. மீண்டும் முயலுங்கள்."],
    ]) {
      if (lang === "ta") await page.getByRole("link", { name: "தமிழ்" }).click();
      await expect(
        page.getByRole("alert").filter({ hasText: message }),
      ).toBeVisible();
      await expect(page.getByRole("status")).toHaveCount(0);
      await expect(sign).toHaveValue("5");
      await expect(degrees).toHaveValue("12");
      await expect(minutes).toHaveValue("0");
    }

    const failedCalls = requests.length;
    expect(failedCalls).toBeGreaterThanOrEqual(2);
    recovered = true;
    await page.getByRole("button", { name: "கணக்கிடு" }).click();
    await expect(page.getByRole("status")).toContainText(
      "சந்திரன் — 8 ஆண்டுகள், 6 மாதங்கள்",
    );
    await expect(
      page.getByText("கணிப்பானை அணுக முடியவில்லை. மீண்டும் முயலுங்கள்."),
    ).toHaveCount(0);
    expect(requests.length).toBeGreaterThan(failedCalls);
    expect([...new Set(requests)]).toEqual(["?longitude_minutes=9720"]);
  } finally {
    const closed = once(backend, "close");
    backend.close();
    backend.closeAllConnections();
    await closed;
  }
});
