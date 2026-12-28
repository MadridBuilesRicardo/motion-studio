// npm run shot -- <name>: select the shot index.html renders, then bake its poses.
import { writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { SHOTS } from "./shots.mjs";
const name = process.argv[2];
if (!SHOTS[name]) { console.error(`usage: npm run shot -- <${Object.keys(SHOTS).join("|")}>`); process.exit(2); }
writeFileSync(new URL("../assets/shot.js", import.meta.url), `// Which shot index.html renders. Set with: npm run shot -- <${Object.keys(SHOTS).join("|")}>\nexport const SHOT = "${name}";\n`);
execFileSync(process.execPath, [new URL("./bake.mjs", import.meta.url).pathname, "--shot", name], { stdio: "inherit" });
