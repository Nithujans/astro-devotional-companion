import { test, expect } from "@playwright/test";
test("keyboard language navigation and narrow screen", async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 760 });
  await page.goto("/");
  await expect(page.getByRole("heading", { level: 1 })).toHaveText(
    "Devotional companion",
  );
  const tamil = page.getByRole("link", { name: "தமிழ்" });
  await tamil.focus();
  await page.keyboard.press("Enter");
  await expect(page.locator("main")).toHaveAttribute("lang", "ta");
  await expect(page.getByRole("heading", { level: 1 })).toHaveText(
    "பக்தித் துணை",
  );
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth,
    ),
  ).toBe(true);
});
