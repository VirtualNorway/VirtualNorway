import { defineConfig } from "vite";

// The published page may only run its own code, and read data from the regions' sites.
const csp = "default-src 'self'; connect-src 'self' https://virtualnorway.github.io; img-src 'self' data:; style-src 'self' 'unsafe-inline'; object-src 'none'; base-uri 'none'; form-action 'none'";

export default defineConfig({
  base: "./",
  build: { chunkSizeWarningLimit: 900 },
  plugins: [{ name: "csp", apply: "build", transformIndexHtml: () => [{ tag: "meta", attrs: { "http-equiv": "Content-Security-Policy", content: csp }, injectTo: "head-prepend" }] }],
});
