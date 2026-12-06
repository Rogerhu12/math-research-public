import {fourth,epsilon} from "./pressure.mjs";
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {gunzipSync} from "node:zlib";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const [dir,arg]=process.argv.slice(2),s=Number(arg),L=makeLibrary(),{rational:R,interval:I,add,sub,div,mul,minimum,maximum,rootMetric}=fixed;
if(![-1,1].includes(s))throw Error("fixed side");
const a=rootMetric(sub(R(2,3),R("993993685275221","10000000000000000000")))[0],sha=[],knots=[],m=["m","zero","p"].map(tag=>{
 const folder=path.join(dir,"surface-"+tag),q=JSON.parse(fs.readFileSync(path.join(folder,"parameter.json"))),raw=gunzipSync(fs.readFileSync(path.join(folder,"root.json.gz")));
 if(q.t!==Number(process.env.R422_FREQUENCY))throw Error("frequency face");knots.push(q.s);sha.push(crypto.createHash("sha256").update(raw).digest("hex"));return div(L.fi(JSON.parse(raw).root[0].P[fourth?2:1]),mul(2,a));});
if(knots[0]+knots[2]!==2*knots[1]||knots[0]>=knots[2])throw Error("dyadic anchor interval");
const controls=[m[0],sub(mul(2,m[1]),div(add(m[0],m[2]),2)),m[2]],lo=controls.reduce((z,row)=>minimum(z,row[0]),controls[0][0]),hi=controls.reduce((z,row)=>maximum(z,row[1]),controls[0][1]);
const cost=add(div(mul(2,I(epsilon)),mul(I("3.141592653589793238462643383279"),a)),I(fourth?".000006224634":".000005897021"));
const donor=fourth?[I(".0030799358833203273"),I(".0030810858835361703")]:[I("-.04726647973123653"),I("-.04726533032148238")];
const D=s===1?sub(donor[0],add([lo,hi],cost)):sub(sub([lo,hi],cost),donor[1]);
fs.writeFileSync(path.join(dir,"rows","trial-knots.json"),JSON.stringify(knots));console.log(JSON.stringify({s,moment:fourth?2:1,knots,sha,controls:controls.map(row=>row.map(String)),signedRimPrice:String(D[0]),scale:String(fixed.S)}));if(D[0]<=0n)throw Error("trial pressure sign");
