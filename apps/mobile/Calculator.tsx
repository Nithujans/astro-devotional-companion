import { useState } from "react";
import { Pressable, StyleSheet, Text, TextInput, View } from "react-native";
import { dashaCopy, longitudeMinutes } from "./dasha";

export default function Calculator({ lang }: { lang: "en" | "ta" }) {
  const c = dashaCopy[lang];
  const [sign, setSign] = useState(8);
  const [open, setOpen] = useState(false);
  const [deg, setDeg] = useState("13");
  const [min, setMin] = useState("40");
  const [result, setResult] = useState<{ en: string; ta: string } | null>(null);
  const [error, setError] = useState<"invalid" | "offline" | null>(null);
  const [busy, setBusy] = useState(false);
  function reset() {
    setResult(null);
    setError(null);
  }
  async function calculate() {
    reset();
    const longitude = longitudeMinutes(sign, deg, min);
    if (longitude === null) {
      setError("invalid");
      return;
    }
    setOpen(false);
    setBusy(true);
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 8000);
    try {
      const base = process.env.EXPO_PUBLIC_API_BASE_URL;
      if (!base) throw new Error();
      const response = await fetch(
        base + "/api/v1/dasha/balance?longitude_minutes=" + longitude,
        { signal: controller.signal },
      );
      if (!response.ok) throw new Error();
      const data = await response.json();
      if (typeof data.en !== "string" || typeof data.ta !== "string")
        throw new Error();
      setResult(data);
    } catch {
      setError("offline");
    } finally {
      clearTimeout(timer);
      setBusy(false);
    }
  }
  return (
    <View style={s.card}>
      <Text accessibilityRole="header" style={s.title}>
        {c.title}
      </Text>
      <Text>{c.intro}</Text>
      <Text>{c.sign}</Text>
      <Pressable
        disabled={busy}
        accessibilityRole="button"
        accessibilityLabel={c.sign + ": " + c.signs[sign]}
        accessibilityState={{ expanded: open }}
        onPress={() => setOpen(!open)}
        style={s.input}
      >
        <Text>{c.signs[sign]} ▾</Text>
      </Pressable>
      {open &&
        c.signs.map((name, i) => (
          <Pressable
            accessibilityRole="radio"
            accessibilityState={{ checked: i === sign }}
            key={i}
            onPress={() => {
              reset();
              setSign(i);
              setOpen(false);
            }}
            style={s.input}
          >
            <Text>{name}</Text>
          </Pressable>
        ))}
      <Text>{c.deg}</Text>
      <TextInput
        accessibilityLabel={c.deg}
        keyboardType="number-pad"
        editable={!busy}
        value={deg}
        onChangeText={(v) => {
          reset();
          setDeg(v);
        }}
        style={s.input}
      />
      <Text>{c.min}</Text>
      <TextInput
        accessibilityLabel={c.min}
        keyboardType="number-pad"
        editable={!busy}
        value={min}
        onChangeText={(v) => {
          reset();
          setMin(v);
        }}
        style={s.input}
      />
      <Pressable
        accessibilityRole="button"
        disabled={busy}
        onPress={calculate}
        style={s.submit}
      >
        <Text style={s.white}>{busy ? c.busy : c.submit}</Text>
      </Pressable>
      {error && <Text accessibilityRole="alert">{c[error]}</Text>}
      {result && (
        <View accessibilityLiveRegion="polite">
          <Text>{c.result}</Text>
          <Text style={s.title}>{result[lang]}</Text>
        </View>
      )}
    </View>
  );
}
const s = StyleSheet.create({
  card: { gap: 8, paddingTop: 12 },
  title: { fontSize: 22, fontWeight: "600", color: "#172d21" },
  input: {
    borderWidth: 1,
    borderColor: "#647466",
    borderRadius: 8,
    minHeight: 48,
    padding: 12,
    color: "#172d21",
    backgroundColor: "#fff",
  },
  submit: {
    minHeight: 48,
    justifyContent: "center",
    alignItems: "center",
    backgroundColor: "#214532",
    borderRadius: 8,
  },
  white: { color: "#fff", fontWeight: "600" },
});
