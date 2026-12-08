import { registerRootComponent } from "expo";
import Calculator from "./Calculator";
import { useState } from "react";
import { Pressable, ScrollView, StyleSheet, Text, View } from "react-native";

const languages = [
  { id: "en", label: "English", title: "Devotional companion" },
  { id: "ta", label: "தமிழ்", title: "பக்தித் துணை" },
] as const;

function App() {
  const [language, setLanguage] = useState<(typeof languages)[number]>(languages[0]);

  return (
    <ScrollView contentContainerStyle={styles.screen}>
      <View style={styles.content}>
        <Text style={styles.brand}>ASTRO</Text>
        <Text accessibilityRole="header" accessibilityLanguage={language.id} style={styles.title}>
          {language.title}
        </Text>
        <View style={styles.options}>
          {languages.map((option) => {
            const selected = language.id === option.id;
            return (
              <Pressable
                key={option.id}
                accessibilityRole="button"
                accessibilityLabel={option.label}
                accessibilityLanguage={option.id}
                accessibilityState={{ selected }}
                onPress={() => setLanguage(option)}
                style={[styles.button, selected && styles.selected]}
              >
                <Text style={[styles.label, selected && styles.selectedLabel]}>{option.label}</Text>
              </Pressable>
            );
          })}
        </View>
        <Calculator lang={language.id} />
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  screen: { flexGrow: 1, justifyContent: "center", padding: 24, backgroundColor: "#faf8f2" },
  content: { width: "100%", maxWidth: 520, alignSelf: "center", gap: 16 },
  brand: { color: "#425849", fontWeight: "700", letterSpacing: 2 },
  title: { color: "#172d21", fontSize: 34, fontWeight: "600" },
  options: { flexDirection: "row", flexWrap: "wrap", gap: 10 },
  button: { minHeight: 48, justifyContent: "center", paddingHorizontal: 18, borderRadius: 8,
    borderWidth: 1, borderColor: "#425849" },
  selected: { backgroundColor: "#214532" },
  label: { color: "#214532", fontSize: 17 },
  selectedLabel: { color: "#fff" },
});

registerRootComponent(App);
