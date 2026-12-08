import Calculator, { type Query } from "./calculator";
import Link from "next/link";
import { locale, messages } from "../lib/locale";
import { serviceAvailable } from "../lib/health";

export const dynamic = "force-dynamic";
export default async function Page({
  searchParams,
}: {
  searchParams: Promise<Query>;
}) {
  const query = await searchParams;
  const lang = locale(query.lang);
  const copy = messages[lang];
  const ready = await serviceAvailable(
    process.env.API_BASE_URL ?? "http://127.0.0.1:8000",
  );
  return (
    <main lang={lang}>
      <nav aria-label="Language" lang="en">
        <Link
          href={{ pathname: "/", query: { ...query, lang: "en" } }}
          lang="en"
          aria-current={lang === "en" ? "page" : undefined}
        >
          English
        </Link>
        <Link
          href={{ pathname: "/", query: { ...query, lang: "ta" } }}
          lang="ta"
          aria-current={lang === "ta" ? "page" : undefined}
        >
          தமிழ்
        </Link>
      </nav>
      <p className="brand">ASTRO</p>
      <h1>{copy.title}</h1>
      <Calculator lang={lang} query={query} />
      <dl>
        <dt>{copy.status}</dt>
        <dd>{ready ? copy.available : copy.unavailable}</dd>
      </dl>
    </main>
  );
}
