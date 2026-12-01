import ts from "typescript-eslint";
import next from "@next/eslint-plugin-next";

export default [
  ...ts.configs.recommended,
  {
    files: ["src/**/*.{ts,tsx}"],
    plugins: { "@next/next": next },
    rules: next.configs.recommended.rules,
  },
];
