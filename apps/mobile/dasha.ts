export const dashaCopy = {
  en: {
    title: "Dasha balance",
    intro: "Enter the Moon’s sidereal longitude at birth.",
    sign: "Sign",
    deg: "Degrees (0–29)",
    min: "Minutes (0–59)",
    submit: "Calculate",
    result: "Starting Mahadasha and remaining duration",
    invalid: "Enter whole degrees from 0 to 29 and minutes from 0 to 59.",
    offline: "Could not reach the calculator. Try again.",
    busy: "Calculating…",
    signs: [
      "Aries",
      "Taurus",
      "Gemini",
      "Cancer",
      "Leo",
      "Virgo",
      "Libra",
      "Scorpio",
      "Sagittarius",
      "Capricorn",
      "Aquarius",
      "Pisces",
    ],
  },
  ta: {
    title: "தசா இருப்பு",
    intro: "பிறந்த நேரத்தில் சந்திரனின் நிராயண நிலையை உள்ளிடுங்கள்.",
    sign: "ராசி",
    deg: "பாகை (0–29)",
    min: "கலை (0–59)",
    submit: "கணக்கிடு",
    result: "பிறப்பில் மகாதசையும் மீதமுள்ள காலமும்",
    invalid: "பாகை 0 முதல் 29 வரை, கலை 0 முதல் 59 வரை முழு எண்களாக இருக்க வேண்டும்.",
    offline: "கணிப்பானை அணுக முடியவில்லை. மீண்டும் முயலுங்கள்.",
    busy: "கணக்கிடுகிறது…",
    signs: [
      "மேஷம்",
      "ரிஷபம்",
      "மிதுனம்",
      "கடகம்",
      "சிம்மம்",
      "கன்னி",
      "துலாம்",
      "விருச்சிகம்",
      "தனுசு",
      "மகரம்",
      "கும்பம்",
      "மீனம்",
    ],
  },
} as const;

export function longitudeMinutes(
  sign: number,
  degrees: string,
  minutes: string,
) {
  if (
    !Number.isInteger(sign) ||
    sign < 0 ||
    sign > 11 ||
    !/^\d{1,2}$/.test(degrees) ||
    !/^\d{1,2}$/.test(minutes)
  )
    return null;
  const d = Number(degrees),
    m = Number(minutes);
  return d < 30 && m < 60 ? (sign * 30 + d) * 60 + m : null;
}
