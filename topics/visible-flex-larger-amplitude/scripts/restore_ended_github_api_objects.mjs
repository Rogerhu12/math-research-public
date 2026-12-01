#!/usr/bin/env node
// Restore exact repeated GitHub run metadata in an ended historical note.
import fs from "node:fs";
import {createHash} from "node:crypto";
const hash=(type,b)=>createHash(type).update(b).digest("hex");
const file=process.argv[2];
if(process.argv.length!==3||!file||fs.statSync(file).size>=100000)throw Error("Expected one complete small note");
const raw=fs.readFileSync(file,"utf8"),tag="\n<!-- ended-admin-api-bindings ",pos=raw.lastIndexOf(tag);
if(pos<0||!raw.endsWith(" -->\n"))throw Error("Missing whole binding");
const binding=JSON.parse(raw.slice(pos+tag.length,-5));
if(binding.schema!=="ended-github-run-api-object-sharing-v1")throw Error("Wrong schema");
function check(text,id){
 const b=Buffer.from(text),g=hash("sha1",Buffer.concat([Buffer.from("blob "+b.length+"\0"),b]));
 if(b.length!==id.bytes||hash("sha256",b)!==id.sha256||g!==id.git_blob_sha)throw Error("Whole original differs");
}
let body=raw.slice(0,pos);
for(const item of binding.blocks){
 if(!Number.isInteger(item.slot)||item.slot<0)throw Error("Invalid slot");
 const re=new RegExp("<!-- ended-admin-api "+item.slot+" -->\\n\x60\x60\x60json\\n([\\s\\S]*?)\\n\x60\x60\x60\\n","g"),matches=[...body.matchAll(re)];
 if(matches.length!==1)throw Error("Ambiguous API block");
 const root=JSON.parse(matches[0][1]);
 function expand(v,seen=[]){
  if(!v||typeof v!=="object")return v;
  if(Object.keys(v).length===1&&Object.hasOwn(v,"$same")){
   if(!Array.isArray(v.$same))throw Error("Invalid object reference");
   const key=JSON.stringify(v.$same);
   if(seen.includes(key))throw Error("Cyclic object reference");
   return expand(v.$same.reduce((x,q)=>x[q],root),[...seen,key]);
  }
  if(Array.isArray(v))return v.map(x=>expand(x,seen));
  return Object.fromEntries(Object.entries(v).map(([q,x])=>[q,expand(x,seen)]));
 }
 const original=JSON.stringify(expand(root))+"\n";
 check(original,item.original);
 body=body.replace(re,()=>"\x60\x60\x60json\n"+original+"\x60\x60\x60\n");
}
check(body,binding.original);
process.stdout.write(body);
