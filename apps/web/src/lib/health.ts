export async function serviceAvailable(
  base: string,
  request = fetch,
): Promise<boolean> {
  try {
    const response = await request(new URL("/api/v1/health/ready", base), {
      cache: "no-store",
      signal: AbortSignal.timeout(3500),
    });
    return response.ok && (await response.json()).status === "ready";
  } catch {
    return false;
  }
}
