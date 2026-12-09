import { expect, test } from "@playwright/test";

test("Dasha balance stays the same when language changes", async ({ page }) => {
  await page.goto("/");
  await page
    .getByRole("combobox", { name: "Sign", exact: true })
    .selectOption("8");
  await page.getByLabel("Degrees (0–29)").fill("13");
  await page.getByLabel("Minutes (0–59)").fill("40");
  await page.getByRole("button", { name: "Calculate" }).click();
  await expect(page.getByRole("status")).toContainText(
    "Venus — 19 years, 6 months",
  );
  await page.getByRole("link", { name: "தமிழ்" }).click();
  await expect(page.getByRole("status")).toContainText(
    "சுக்கிரன் — 19 ஆண்டுகள், 6 மாதங்கள்",
  );
  await expect(
    page.getByRole("combobox", { name: "ராசி", exact: true }),
  ).toHaveValue("8");
  await page.getByRole("link", { name: "English" }).click();
  await expect(page.getByRole("status")).toContainText(
    "Venus — 19 years, 6 months",
  );
});
