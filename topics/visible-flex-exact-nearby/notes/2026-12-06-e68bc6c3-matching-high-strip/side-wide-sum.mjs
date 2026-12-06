import fs from "node:fs";
import path from "node:path";
const [dir]=process.argv.slice(2),get=p=>JSON.parse(fs.readFileSync(path.join(dir,p))),prior=JSON.parse(fs.readFileSync(new URL("./side-ann-extended-receipt.json",import.meta.url))).annulus;
const cost=(6n*BigInt(prior.overlapIntegralRhoP)+4n)/5n,c=get("corners.json").required.map(BigInt),r=get("rim.json"),rows=[-1,1].map(x=>get("sum-"+x+".json")),z=rows.map((x,i)=>BigInt(x.scalarGainLower)-c[i]-cost);
console.log(JSON.stringify({originalAnnulus:prior.trial,areaPrice:String(cost),required:c.map(String),gains:rows.map(x=>x.scalarGainLower),net:z.map(String),signedRimPrice:r.signedRimPrice,scale:"1e30"}));if(z.some(x=>x<=0n))process.exitCode=1;
