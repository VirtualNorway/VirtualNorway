import { defineConfig } from "vite";

// Serves the region repository next to this one, to try new map data before it is published.
export default defineConfig({ build: { outDir: process.env.REGION_SITE || "../../Oslo/site" }, preview: { port: 5180, strictPort: true, cors: true } });
