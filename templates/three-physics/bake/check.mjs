// npm run bake:check [-- <shot>]: bake twice to temp files, require byte-identical output,
// and print sha256 of both runs and of the committed assets/poses-<shot>.json.
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
const shot = process.argv[2] ?? readFileSync(new URL("../assets/shot.js", import.meta.url), "utf8").match(/SHOT = "(\w+)"/)[1];
const bake = new URL("./bake.mjs", import.meta.url).pathname;
const outs = ["a", "b"].map((k) => new URL(`./.check-${shot}-${k}.json`, import.meta.url).pathname);
for (const o of outs) execFileSync(process.execPath, [bake, "--shot", shot, "--out", o], { stdio: "ignore" });
const sha = (f) => createHash("sha256").update(readFileSync(f)).digest("hex");
const files = [...outs, new URL(`../assets/poses-${shot}.json`, import.meta.url).pathname];
for (const f of files) console.log(sha(f), f.split("/").slice(-2).join("/"));
const same = files.every((f) => readFileSync(f).equals(readFileSync(files[0])));
console.log(same ? `BAKE DETERMINISTIC (${shot}): 2 runs + assets byte-identical` : `BAKE MISMATCH (${shot})`);
process.exit(same ? 0 : 1);
