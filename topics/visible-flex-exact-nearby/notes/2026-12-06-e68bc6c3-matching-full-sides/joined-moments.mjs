import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {gunzipSync} from "node:zlib";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";

// The sixteen normalized donor rows, SHA-256 3297837346536588ece5f767f899ba217307949a7311463017d3051d0a293da3.
const donor=[["2","-0.04726647973123653","-0.04726533032148238"],["4","0.0030799358833203273","0.0030810858835361703"],["6","-0.0013795994482283464","-0.0013784487182123685"],["8","-0.006975855052762761","-0.006974703453608197"],["10","0.0018667787742315187","0.0018679313818631181"],["12","-0.0012463493751359354","-0.0012451956196888497"],["14","-0.002881786888334245","-0.0028806318457332224"],["16","0.0012564198534029502","0.0012575763224963602"],["18","-0.0011736445275066943","-0.0011724864925824461"],["20","-0.0014972468729492472","-0.0014960871328557107"],["22","0.0008689667989465042","0.0008701283835477798"],["24","-0.0010649963990798852","-0.00106383283063242"],["26","-0.0008034806695368366","-0.0008023149779047317"],["28","0.0005956872970825025","0.0005968552512376979"],["30","-0.0009424664374840942","-0.0009412960814673579"],["32","-0.00040552279449648137","-0.00040434989727975356"]];
const donorFile=fs.readFileSync(new URL("../2026-12-05-a95a6ced-negative-rim-circular-moments.md",import.meta.url));
if(crypto.createHash("sha256").update(donorFile).digest("hex")!=="3297837346536588ece5f767f899ba217307949a7311463017d3051d0a293da3")throw Error("frozen donor table changed");
for(const [n,lo,hi] of donor)if(!donorFile.toString().includes("| "+n+" | "+lo+" | "+hi+" |"))throw Error("unbound donor row");
const [work,epsilon,expected]=process.argv.slice(2);
const rim=JSON.parse(fs.readFileSync(expected));
const {interval:I,rational:R,add,sub,mul,div,rootMetric,minimum,maximum,S}=fixed;
const library=makeLibrary(),radius=rootMetric(sub(R(2,3),R("993993685275221","10000000000000000000")))[0];
const anchored=["m","zero","p"].map((tag,i)=>{
 const buf=gunzipSync(fs.readFileSync(path.join(work,"surface-"+tag,"root.json.gz")));
 if(crypto.createHash("sha256").update(buf).digest("hex")!==rim.sha[i])throw Error("root pressure signature");
 const P=JSON.parse(buf).root[0].P;
 if(P.length<17)throw Error("missing root pressure row");
 return P;
});
const band=div(mul(2,I(epsilon)),mul(I("3.141592653589793238462643383279"),radius));
const proof=donor.map(([n,low,high],j)=>{
 const k=Number(n);
 if(k!==2*(j+1))throw Error("donor order");
 const M=anchored.map(P=>div(library.fi(P[j+1]),mul(2,radius)));
 const B=[M[0],sub(mul(2,M[1]),div(add(M[0],M[2]),2)),M[2]];
 const floor=B.reduce((x,r)=>minimum(x,r[0]),B[0][0]),top=B.reduce((x,r)=>maximum(x,r[1]),B[0][1]);
 const gain=add(I("42.744"),mul(I(".257"),k*k-4));
 const fee=add(band,mul(gain,I(".00000010920409")));
 return {frequency:k,bernstein:B.map(z=>z.map(String)),conditional:[String(sub(sub([floor,top],fee),I(high))[0]),String(sub(add([floor,top],fee),I(low))[1])]};
});
console.log(JSON.stringify({knots:rim.knots,sha:rim.sha,pressureHalfWidth:epsilon,rootPressureFee:band.map(String),scale:String(S),rows:proof}));
