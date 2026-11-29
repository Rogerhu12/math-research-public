#!/usr/bin/env node
"use strict";
// Expose R327's existing directed quadrature rows, preserving every interval operation.
const fs=require("node:fs"),vm=require("node:vm"),path=require("node:path"),crypto=require("node:crypto");
const infile=path.join(__dirname,"2ecf-r327-material-curvature-two-arms.cjs");
const original=fs.readFileSync(infile,"utf8");
const sourceSHA=crypto.createHash("sha256").update(original).digest("hex");
if(sourceSHA!=="25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd")throw Error("Unexpected R327 source");
let src=original;
function inject(a,b){
  if(src.split(a).length!==2)throw Error("Ambiguous R327 source expression");
  src=src.replace(a,b);
}
inject("panels.push({ds,g,dg,ddg,y})","panels.push({ds,g,dg,ddg,y,s})");
inject("for(const {ds,g,dg,ddg,y} of panels)","for(const {ds,g,dg,ddg,y,s} of panels)");
inject("si=plus(si,mul(ds,sn));co=plus(co,mul(ds,cs));beta=next;",
       "const nsi=plus(si,mul(ds,sn)),nco=plus(co,mul(ds,cs)); rows.push([s,[beta[0],next[1]],q,union(si,nsi),union(co,nco)]); si=nsi;co=nco;beta=next;");
const ctx={rows:[]};
vm.runInNewContext(src+"\nthis.result=curve();",ctx);
const data={R327SourceSHA:sourceSHA,A:ctx.result.A,rows:ctx.rows};
fs.writeFileSync(process.argv[2],JSON.stringify(data)+"\n",{flag:"wx"});
