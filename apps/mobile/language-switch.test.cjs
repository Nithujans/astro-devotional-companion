const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { test } = require("node:test");
const { runInNewContext } = require("node:vm");
const { Children, isValidElement } = require("react");
const ts = require("typescript");

// Exercise the registered screen and its press handlers without mounting a native host.
function loadScreen() {
  let screen;
  let state;
  const modules = {
    expo: { registerRootComponent: component => { screen = component; } },
    react: { useState: initial => [state ?? initial, value => { state = value; }] },
    "react/jsx-runtime": require("react/jsx-runtime"),
    "react-native": {
      Pressable: "Pressable", ScrollView: "ScrollView", Text: "Text", View: "View",
      StyleSheet: { create: styles => styles },
    },
  };
  const source = readFileSync(require.resolve("./index.tsx"), "utf8");
  const compiled = ts.transpileModule(source, {
    compilerOptions: { jsx: ts.JsxEmit.ReactJSX, module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022 },
  });
  runInNewContext(compiled.outputText, { exports: {}, require: name => modules[name] });
  return screen;
}

function elements(root) {
  const result = [];
  function visit(element) {
    if (!isValidElement(element)) return;
    result.push(element);
    Children.forEach(element.props.children, visit);
  }
  visit(root);
  return result;
}

test("English to Tamil to English updates the heading and selects exactly one language", () => {
  const render = loadScreen();
  function check(selected, title) {
    const nodes = elements(render());
    const headings = nodes.filter(node => node.props.accessibilityRole === "header");
    assert.deepEqual(headings.map(node => node.props.children), [title]);
    const buttons = nodes.filter(node => node.props.accessibilityRole === "button");
    assert.deepEqual(buttons.map(node => node.props.accessibilityLabel).sort(), ["English", "தமிழ்"]);
    for (const { props } of buttons) {
      assert.equal(props.accessibilityState.selected, props.accessibilityLabel === selected);
    }
    return Object.fromEntries(buttons.map(({ props }) => [props.accessibilityLabel, props.onPress]));
  }
  check("English", "Devotional companion")["தமிழ்"]();
  check("தமிழ்", "பக்தித் துணை").English();
  check("English", "Devotional companion");
});

test("calculator preserves the API result while switching language", async () => {
  const values = [];
  let cursor = 0;
  let calls = 0;
  const base = process.env.ASTRO_TEST_API_URL || "http://api.test";
  const modules = {
    react: { useState(initial) {
      const i = cursor++;
      if (!(i in values)) values[i] = initial;
      return [values[i], next => { values[i] = next; }];
    } },
    "react/jsx-runtime": require("react/jsx-runtime"),
    "react-native": {
      Pressable: "Pressable", Text: "Text", TextInput: "TextInput", View: "View",
      StyleSheet: { create: s => s },
    },
  };
  function load(file) {
    const exports = {};
    const compiled = ts.transpileModule(readFileSync(require.resolve(file), "utf8"), {
      compilerOptions: {jsx: ts.JsxEmit.ReactJSX, module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022},
    });
    runInNewContext(compiled.outputText, {exports, require: key => modules[key], AbortController, setTimeout, clearTimeout,
      process: {env:{EXPO_PUBLIC_API_BASE_URL:base}},
      fetch: async (url, options) => {
        calls++;
        assert.equal(url, base + "/api/v1/dasha/balance?longitude_minutes=15220");
        if (process.env.ASTRO_TEST_API_URL) return fetch(url, options);
        return {ok:true,json:async()=>({en:"Venus — 19 years, 6 months",ta:"சுக்கிரன் — 19 ஆண்டுகள், 6 மாதங்கள்"})};
      },
    });
    return exports;
  }
  modules["./dasha"] = load("./dasha.ts");
  const calculator = load("./Calculator.tsx").default;
  function render(lang) {
    cursor = 0;
    return elements(calculator({lang}));
  }
  const start = render("en");
  await start.find(n => n.type === "Pressable" && n.props.children.props.children === "Calculate").props.onPress();
  assert.ok(render("en").some(n => n.props.children === "Venus — 19 years, 6 months"));
  assert.ok(render("ta").some(n => n.props.children === "சுக்கிரன் — 19 ஆண்டுகள், 6 மாதங்கள்"));
  assert.equal(calls, 1);
});
