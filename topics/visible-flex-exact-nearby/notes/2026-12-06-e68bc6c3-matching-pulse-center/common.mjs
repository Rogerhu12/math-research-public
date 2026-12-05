import fs from "node:fs";
import crypto from "node:crypto";
import vm from "node:vm";
import { gunzipSync, gzipSync } from "node:zlib";
import { fixed, profileFour } from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import { corrections } from "../2026-12-06-e68bc6c3-matching-pulse-boundary-proxy.mjs";

export const par = {om: 5.3, c: .0196, k: 2};
export const width = .000066;
export const slope = .0006;
export const crossings = [396, 436];
export function read(file) {
  return fs.readFileSync(new URL(file, import.meta.url), "utf8");
}
export function requireSHA256(text, wanted) {
  const got = crypto.createHash("sha256").update(text).digest("hex");
  if (got !== wanted) throw Error("source hash " + got);
}
export function writeTrial(path, data) {
  const bytes = Buffer.from(JSON.stringify(data));
  fs.writeFileSync(path, gzipSync(bytes, {level: 2}));
  return crypto.createHash("sha256").update(bytes).digest("hex");
}
export function readTrial(path) {
  return JSON.parse(gunzipSync(fs.readFileSync(path)));
}
const donor = JSON.parse(read("../2026-12-05-a95a6ced-exact-384-mixed-cap-input.json"));
if (donor.denominator !== 2**52 || donor.mixedNumerators.length !== 384) throw Error("wrong donor");
export const mixed = corrections[192].map((d,i) => donor.mixedNumerators[i] + d);
export const input = mixed.map(x => x * 2**-52);

export function makeLibrary(terminalIndex=30200) {
  const metric = read("../../results/R395-positive-cap-budget.mjs");
  const r403 = read("../2026-12-05-a95a6ced-positive-cap/validate.cjs");
  requireSHA256(r403, "86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914");
  let body = r403.slice(r403.indexOf("const {S,interval"), r403.indexOf("const raw=fs.readFileSync"));
  body = body.replace(/function metricProfile\(y\)\{[^\n]*\}/,
    "function metricProfile(y){return current(y).slice(0,3);}");
  body = body.replace(/function rawThird\(y\)\{[\s\S]*?\n\}\nfunction metricLocal/,
    "function rawThird(y){return current(y)[3];}\nfunction metricLocal");
  body = body.replaceAll("30200", String(terminalIndex));
  const {interval,add,mul} = fixed;
  const amplitude = [interval("2.9944369909")[0],interval("2.9944369913")[1]];
  const current = y => {
    const [base,bump] = profileFour(y,interval(0),interval(0));
    return base.map((v,i) => add(v,mul(amplitude,bump[i])));
  };
  const names = "S,interval,rational,range,sub,add,mul,div,square,neg,absMax,rootMetric,unit,oneBit,fi,shortjet,jet,di,shifted,buildTrig,buildTable,metricLocal,onSegment,section,pack,prod,minus,avg,boundPoly,angular,sum,scaled,poly,fixedScalar,polarCross,bothSignedFields,ab,requireBound";
  return Function("vm","metricSource","current",body+"return {"+names+"};")(vm,metric,current);
}

export function localWeights(nodes, y) {
  let i=0, j=nodes.length-1;
  while (j-i>1) {
    const mid=(i+j)>>1;
    if (nodes[mid].y<=y) i=mid; else j=mid;
  }
  return i;
}

