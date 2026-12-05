// Floating location check, using the complete physical negative label diagnostic.
import crypto from "node:crypto";
import fs from "node:fs";

const path = new URL("2026-12-05-a95a6ced-full-turn-coupled-phase-diagnostic.mjs", import.meta.url);
const original = fs.readFileSync(path, "utf8");
const header = "blob " + Buffer.byteLength(original) + "\0";
const blob = crypto.createHash("sha1").update(header).update(original).digest("hex");
if (blob !== "aeb7637e7200f533928c61f87231aa3e93b0a771") throw Error("Unrecognized solver");

const start = original.indexOf("function makeProfile");
const end = original.indexOf("return {a,s,O,ap");
const parametersStart = original.indexOf("vs={angle:") + "vs={angle:".length;
const parametersEnd = original.indexOf(",radial:", parametersStart);
const parameters = JSON.parse(original.slice(parametersStart, parametersEnd));
if (start < 0 || end < 0 || parameters.length !== 8) throw Error("Unrecognized solver layout");

const observations = String.raw`
const raw = [Math.PI/6, Math.PI/2, 5*Math.PI/6].flatMap(v => [v-.022, v+.022]);
const labels = raw.map(value => {
  const scaled = value * P / twopi, lo = Math.floor(scaled), fraction = scaled - lo;
  return (1-fraction)*arc[lo] + fraction*arc[lo+1];
});
const period = Math.PI;
const mod = v => ((v % period) + period) % period;
return labels.map((label,index) => {
  const image = mod(hop(label));
  const gaps = labels.map(other => Math.abs(mod(image-other+period/2) - period/2));
  return {raw:raw[index], label, image, gap:Math.min(...gaps)};
});
}
const H=.32, pot=2/3+parameters[0];
globalThis.profile=makeProfile(H,pot,[]);
return runNeg({nodes, nx:steps, H, pot, ep:parameters.slice(1), labels:true});
`;
const run = Function("nodes", "steps", "parameters", original.slice(start,end) + observations);
for (const [nodes,steps] of [[1024,900],[2048,2000]]) {
  console.log(JSON.stringify({nodes,steps,rows:run(nodes,steps,parameters)}));
}
