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
