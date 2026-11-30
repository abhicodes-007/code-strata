// Regenerates docs/img/*.png from a built page and checks the page by clicking through it.
// usage: node tools/capture.mjs strata.html docs/img   (needs Chrome; set CHROME=/path if not on macOS default)
import { spawn } from "node:child_process";
import { mkdtempSync, writeFileSync, mkdirSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";

const [page, outDir] = [resolve(process.argv[2]), resolve(process.argv[3])];
const chrome = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
mkdirSync(outDir, { recursive: true });
const port = 9300 + Math.floor(Math.random() * 500);
const proc = spawn(chrome, ["--headless=new", `--remote-debugging-port=${port}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), "cs-"))}`,
  "--window-size=1440,900", "--hide-scrollbars", "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets;
for (let i = 0; i < 50 && !targets; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); } catch { await sleep(200); } }
const ws = new WebSocket(targets.find(t => t.type === "page").webSocketDebuggerUrl);
await new Promise(r => (ws.onopen = r));
let id = 0; const waiting = new Map();
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } };
const send = (method, params = {}) => new Promise(r => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const ev = async expr => (await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true })).result.result.value;
const shot = async name => { const r = await send("Page.captureScreenshot", { format: "png" }); writeFileSync(join(outDir, name), Buffer.from(r.result.data, "base64")); console.log("shot", name); };
const frame = f => `document.getElementById("${f}").contentDocument`;
const checks = [];
const check = (what, ok, got) => { checks.push(ok); console.log(ok ? "ok  " : "FAIL", what, got ?? ""); };

await send("Emulation.setDeviceMetricsOverride", { width: 1440, height: 900, deviceScaleFactor: 1, mobile: false });
await send("Page.navigate", { url: "file://" + page });
await sleep(6000); // rings intro animation
await ev(`${frame("rings")}.getElementById("spin").click()`);
check("rings tab is open first", await ev(`document.getElementById("rings").classList.contains("on")`));
const viol = await ev(`${frame("rings")}.getElementById("viol").textContent`);
check("rings shows break count", Number(viol) > 0, viol);
await shot("hero.png");

await ev(`${frame("rings")}.getElementById("trace").click()`); await sleep(700);
check("trace breaks shows a rule break", /rule break 1 of/.test(await ev(`${frame("rings")}.getElementById("side").textContent`)));
await shot("trace.png");
await ev(`${frame("rings")}.getElementById("trace").click()`);

await ev(`${frame("rings")}.getElementById("rulesBtn").click()`); await sleep(300);
const before = await ev(`${frame("rings")}.getElementById("rTot").textContent`);
await shot("rules.png");
const cell = `${frame("rings")}.querySelector('#rTbl button[data-a=interface][data-b=infrastructure]')`;
await ev(`${cell}.click()`); await sleep(300);
const after = await ev(`${frame("rings")}.getElementById("rTot").textContent`);
check("allowing a pair lowers the break count", Number(after) < Number(before), `${before} -> ${after}`);
check("copy-JSON box reflects the edit", (await ev(`${frame("rings")}.getElementById("rJson").value`)).includes("infrastructure"));
await ev(`${frame("rings")}.getElementById("rReset").click()`); await ev(`${frame("rings")}.getElementById("rClose").click()`);

await ev(`document.querySelector('nav [data-t=layers]').click()`); await sleep(800);
check("layers tab opens", await ev(`document.getElementById("layers").classList.contains("on")`));
check("layers shows the same break count", (await ev(`${frame("layers")}.getElementById("viol").textContent`)) === viol);
await ev(`${frame("layers")}.getElementById("mB").click()`); await sleep(300);
await shot("layers.png");
check("unresolved count is visible", /unresolved imports/.test(await ev(`${frame("layers")}.getElementById("stats").textContent`)));
ws.close(); proc.kill();
if (checks.includes(false)) process.exit(1);
