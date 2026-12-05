import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
const [dir,boostFile,gaugeFile,tableFile]=process.argv.slice(2);
const G=JSON.parse(fs.readFileSync(gaugeFile)),B=JSON.parse(fs.readFileSync(boostFile));
if(G.scale!==B.scale||B.end!==G.last||B.cells!==500||B.start>=G.first||!(BigInt(B.minimumNormalizedResidual)>0n&&BigInt(B.minA)>0n&&BigInt(G.adjustedMinimumResidual)>0n&&BigInt(G.adjustedMinimumA)>0n&&G.outerResidual>0&&G.outerA>0))throw Error("invalid component receipt");
const gain=Number(BigInt(B.gainLower)-BigInt(G.overlapFeeUpper))/1e30-1e-15;
const src=fs.readFileSync(new URL("../2026-12-06-e68bc6c3-matching-pulse-center/join.mjs",import.meta.url),"utf8"),table=fs.readFileSync(tableFile);
const sha=s=>crypto.createHash("sha256").update(s).digest("hex");
if(sha(src)!=="8612bd29513999ac045190c207190d72dc5ef703064c9da51bb037a43e8224a2"||sha(table)!=="6eacd776a13a163e0af3c75a30ea66491f9aa5ff28534887daf11709f404f91a")throw Error("R431 join or high geometry checksum");
const common=new URL("./common.mjs",import.meta.url);
let code=src.replace('from "./common.mjs"','from '+JSON.stringify(common.href))
 .replace("table=lib.buildTable()","table=JSON.parse(fs.readFileSync("+JSON.stringify(path.resolve(tableFile))+")).map(r=>r.map(z=>z.map(BigInt)))")
 .replaceAll("436","596").replace("if(!margin.every(v=>v>3.70e-7))","if(first!=="+G.first+"||last!=="+G.last+")throw Error('crossings'); const rawMargin=[...margin];for(let i=0;i<2;i++)margin[i]+="+gain+";if(!margin.every(v=>v>0))")
 .replace('interval(".0030810858835361703"),surplus=sub(sub(sub(c4,pressureFee),transfer),donor)','interval(".0030799358833203273"),surplus=sub(donor,add(add(c4,pressureFee),transfer))')
 .replace('interval(".0000038")','interval(0)').replace("console.log({angularGap:sgap","console.log(JSON.stringify({rawMargin,netRadialGain:"+gain+",angularGap:sgap").replace("trueSign:surplus.map(String)});","trueSign:surplus.map(String)},null,2));");
process.argv.splice(2,process.argv.length-2,dir);
await import("data:text/javascript;base64,"+Buffer.from(code).toString("base64"));
