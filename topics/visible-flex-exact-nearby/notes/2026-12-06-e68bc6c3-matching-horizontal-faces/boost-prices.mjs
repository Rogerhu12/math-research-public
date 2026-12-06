import fs from "node:fs";
import {original,run} from "../2026-12-06-e68bc6c3-matching-high-strip/reference.mjs";
const [fields,config]=process.argv.slice(2),p=JSON.parse(fs.readFileSync(config));
let src=original("../2026-12-06-e68bc6c3-matching-inner/root-margin.mjs","fa5d42b8df32254b453a16c5ab04df17249d4b36345065be4d0a2c7422195e14");
function rep(a,b){if(!src.includes(a))throw Error("missing radial identity source "+a);src=src.replace(a,b);}
const start=src.indexOf("const l=L.fi(row.l)"),stop=src.indexOf("K=row.K.map",start);
if(start<0||stop<0)throw Error("radial geometry");
src=src.slice(0,start)+'const h=sub(L.fi(row.r),L.fi(row.l)),a=[I("1.14")[0],I("1.2")[1]],v=[I(".4")[0],I(".568")[1]],'+src.slice(stop);
rep('mu=I(".00023199")','mu=I('+JSON.stringify(p.mu)+')');
rep('cap=I(".00003")','cap=I(".00006")');
rep('if(rr<0n)rr=0n;','if(rr<0n)rr=0n;rr=minimum(rr,I(".000059")[0]);');
rep("if(row.k>=396)","if(row.k>="+p.first+")");
rep("row.k===435","row.k==="+(p.end-1));
const tail=src.indexOf("const [fields,atlas]");
if(tail<0)throw Error("radial entry");
src=src.slice(0,tail)+'const rows=JSON.parse(fs.readFileSync(process.argv[2]));console.log(JSON.stringify(booster(rows,null,makeLibrary(),null,null,fixed)));';
await run(src);
