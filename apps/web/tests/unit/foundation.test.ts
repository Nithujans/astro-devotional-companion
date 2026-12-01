import { test } from "node:test";
import assert from "node:assert/strict";
import { locale } from "../../src/lib/locale.ts";
import { serviceAvailable } from "../../src/lib/health.ts";
test("Tamil and English fallback", () => {
  assert.equal(locale("ta"), "ta");
  assert.equal(locale("fr"), "en");
});
test("healthy and unavailable responses", async () => {
  assert.equal(
    await serviceAvailable("http://test", async () =>
      Response.json({ status: "ready" }),
    ),
    true,
  );
  assert.equal(
    await serviceAvailable(
      "http://test",
      async () => new Response("", { status: 503 }),
    ),
    false,
  );
  assert.equal(
    await serviceAvailable("http://test", async () => {
      throw Error("offline");
    }),
    false,
  );
});
