import type { Metadata } from "next";
import "./style.css";

export const metadata: Metadata = { title: "ASTRO · Devotional companion" };
export default function Layout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
