import type { MetadataRoute } from "next";
export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "ASTRO Devotional Companion",
    short_name: "ASTRO",
    start_url: "/",
    display: "standalone",
    icons: [
      { src: "/icons/astro-192.png", sizes: "192x192", type: "image/png" },
      { src: "/icons/astro-512.png", sizes: "512x512", type: "image/png" },
    ],
    background_color: "#faf8f2",
    theme_color: "#274e36",
  };
}
