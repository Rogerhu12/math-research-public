import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {s,readTrial} from "./common.mjs";
const [task,dir]=process.argv.slice(2),pins={"angular-b.mjs":"40e1b992b73b5de7a17d752c75920d053be34456f35b2ef68d15b2514d0ebbf0","gauge-budget.mjs":"3fd053ce6314072eef627b745fc9444e4204abb6ea859a7ea45d9497b228198a"};
const grid=JSON.parse(fs.readFileSync(path.join(dir,"parts/root-grid.json"))),[u,v]=grid.cross,first=grid.Y[u],last=grid.Y[v];
const sw=s===-1?1762:2019,end=s===-1?2590:2825,polar=JSON.parse(fs.readFileSync(path.join(dir,"polar.json")));
const numberEnd=polar.to,tab=fs.readFileSync(path.join(dir,"metric-table.json")),sha=x=>crypto.createHash("sha256").update(x).digest("hex");
if(sha(tab)!==(s===-1?"0a86ab8627fbfb7c935421753f0fbac604db26ddc34115bb4bf432353c6416a2":"d93cdaeea5b895835334da2cc8e86e5f87f044bbacafde9c0e5abdae77e64cd3"))throw Error("geometry checksum");
let code,args,base;
const abs=(s)=>JSON.stringify(new URL(s,import.meta.url).href);
if(task==="angular"||task==="budget"){
 const f=task==="angular"?"angular-b.mjs":"gauge-budget.mjs";base=new URL("../2026-12-06-e68bc6c3-matching-high-center/"+f,import.meta.url);code=fs.readFileSync(base,"utf8");if(sha(code)!==pins[f])throw Error("R447 source");
 if(task==="angular"){
 const data=readTrial(path.join(dir,"inner.json.gz")),n=data.nodes.length-2;
 const checked=s===-1?"ff8cd7d3b4119cbdfa89d8d81c5b6c9f043ecc0c277b2c8279deb2a70ac21959":"fd3d4366b41eb1700cdc223be3c36b18969d4418c22823295315188d6181953b";
 code=code.replace("let i=34;i<=604","let i=0;i<="+n).replace("first:34,last:604","first:0,last:"+n).replace("27fab478d5ee661355e130e734e53f1699439604d0897e6026a2c68ce89410c2",checked);args=[dir];
 }else{
 code=code.replace("B.first!==34||B.last!==604","B.first!==0||B.last<500").replace("first=.04000786875623167,last=.08006859925326625","first="+first+",last="+last).replace("gauge[0].j===172","gauge[0].j===141").replace("gauge.at(-1).j===3019","gauge.at(-1).j==="+(sw-1)).replace("outer[0].j===3020","outer[0].j==="+sw).replace("outer.at(-1).j===4124","outer.at(-1).j==="+(end-1)).replace("outer.at(-1).r===1.4885973205985712","outer.at(-1).r==="+numberEnd);
 args=[path.join(dir,"gauge"),path.join(dir,"outer"),path.join(dir,"angular-b.json")];}
}else if(task==="join"||task==="overlap"){
 base=new URL("../2026-12-06-e68bc6c3-matching-pulse-center/join.mjs",import.meta.url);code=fs.readFileSync(base,"utf8");if(sha(code)!=="8612bd29513999ac045190c207190d72dc5ef703064c9da51bb037a43e8224a2")throw Error("R431 source");
 const G=task==="join"?JSON.parse(fs.readFileSync(path.join(dir,"budget.json"))):null,fee=G?Number(BigInt(G.overlapFeeUpper))/1e30+1e-15:0;
 const hj=[-1,1].map(sg=>Object.fromEntries([u,v].map(k=>[k,JSON.parse(fs.readFileSync(path.join(dir,"hj/root-"+sg+"-"+k+".json")))])));
 if(!((!G||(G.first===first&&G.last===last&&BigInt(G.adjustedMinimumResidual)>0n&&BigInt(G.adjustedMinimumA)>0n))&&hj.every(a=>a[v].F>0)&&BigInt(polar.upperGap[0])>0n&&BigInt(polar.lowerGap[1])<0n))throw Error("component consistency");
 code=code.replace("table=lib.buildTable()","table=JSON.parse(fs.readFileSync("+JSON.stringify(path.join(dir,"metric-table.json"))+")).map(r=>r.map(z=>z.map(BigInt)))").replaceAll("396",String(u)).replaceAll("436",String(v)).replace(/const hj=\[-1,1\]\.map\(s=>JSON\.parse\(fs\.readFileSync\(path\.join\(dir,"hj-"\+s\+"\.json"\),"utf8"\)\)\);/,"const hj="+JSON.stringify(hj)+";").replace("P[2]","P[1]").replace(".00006600000000001",".00036000000000001").replace("mul(97,add","mul(92,add").replace("if(!margin.every(v=>v>3.70e-7))","const rawMargin=[...margin];for(let i=0;i<2;i++)margin[i]-="+fee+";if(!margin.every(v=>v>0))");
 code=code.replace('interval(".0030810858835361703"),surplus=sub(sub(sub(c4,pressureFee),transfer),donor)',s===-1?'interval("-.04726533032148238"),surplus=sub(sub(sub(c4,pressureFee),transfer),donor)':'interval("-.04726647973123653"),surplus=sub(donor,add(add(c4,pressureFee),transfer))').replace('interval(".0000038")','interval(0)').replace("console.log({angularGap:sgap","console.log(JSON.stringify({rawMargin,additionalFee:"+fee+",angularGap:sgap").replace("trueSign:surplus.map(String)});","trueSign:surplus.map(String)},null,2));");if(task==="overlap")code=code.slice(0,code.indexOf("const a0=lib.rootMetric"))+"console.log(JSON.stringify({rawCrossings:rawMargin,first,last},null,2));";args=[dir];
}else throw Error("angular|budget|overlap|join directory");
code=code.replace('from "./common.mjs"',"from "+abs("./common.mjs")).replace('from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs"',"from "+abs("../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs"));
process.argv.splice(2,process.argv.length-2,...args);await import("data:text/javascript;base64,"+Buffer.from(code).toString("base64"));
