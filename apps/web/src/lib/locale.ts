export const messages = {
  en: {
    title: "Devotional companion",
    status: "Development service",
    available: "Available",
    unavailable: "Unavailable",
  },
  ta: {
    title: "பக்தித் துணை",
    status: "மேம்பாட்டுச் சேவை",
    available: "கிடைக்கிறது",
    unavailable: "கிடைக்கவில்லை",
  },
} as const;

export function locale(value: unknown): keyof typeof messages {
  return value === "ta" ? "ta" : "en";
}
