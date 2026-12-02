import { registerRootComponent } from "expo";
import { StyleSheet, Text, View } from "react-native";

function App() {
  return (
    <View style={styles.screen}>
      <Text accessibilityRole="header">ASTRO</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, alignItems: "center", justifyContent: "center" },
});

registerRootComponent(App);
