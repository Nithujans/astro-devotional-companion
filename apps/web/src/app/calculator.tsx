import { dashaCopy, longitudeMinutes } from "../lib/dasha";

export type Query = Record<string, string | string[] | undefined>;

export default async function Calculator({
  lang,
  query,
}: {
  lang: "en" | "ta";
  query: Query;
}) {
  const c = dashaCopy[lang];
  const value = (key: string, fallback: string) =>
    typeof query[key] === "string" ? query[key] : fallback;
  const sign = value("sign", "8"),
    deg = value("deg", "13"),
    min = value("min", "40");
  let output = "",
    error = "";
  if (
    query.sign !== undefined ||
    query.deg !== undefined ||
    query.min !== undefined
  ) {
    const longitude =
      /^\d{1,2}$/.test(sign) &&
      [query.deg, query.min, query.sign].every((v) => typeof v === "string")
        ? longitudeMinutes(Number(sign), deg, min)
        : null;
    if (longitude === null) error = c.invalid;
    else {
      try {
        const base = process.env.API_BASE_URL ?? "http://127.0.0.1:8000";
        const response = await fetch(
          base + "/api/v1/dasha/balance?longitude_minutes=" + longitude,
          { cache: "no-store", signal: AbortSignal.timeout(5000) },
        );
        if (!response.ok) throw new Error();
        const data = await response.json();
        if (typeof data[lang] !== "string") throw new Error();
        output = data[lang];
      } catch {
        error = c.offline;
      }
    }
  }
  return (
    <section className="calculator">
      <h2>{c.title}</h2>
      <p>{c.intro}</p>
      <form action="/" method="get">
        <input type="hidden" name="lang" value={lang} />
        <label>
          {c.sign}
          <select name="sign" defaultValue={sign}>
            {c.signs.map((s, i) => (
              <option key={i} value={i}>
                {s}
              </option>
            ))}
          </select>
        </label>
        <label>
          {c.deg}
          <input
            type="number"
            name="deg"
            min={0}
            max={29}
            required
            defaultValue={deg}
          />
        </label>
        <label>
          {c.min}
          <input
            type="number"
            name="min"
            min={0}
            max={59}
            required
            defaultValue={min}
          />
        </label>
        <button>{c.submit}</button>
      </form>
      {error && <p role="alert">{error}</p>}
      {output && (
        <div role="status">
          <p>{c.result}</p>
          <strong>{output}</strong>
        </div>
      )}
    </section>
  );
}
