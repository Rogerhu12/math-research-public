/* Append same-point analytic Cauchy directions without rewriting any paid column.
   CLI: RAW GEO CONTROL ANNULUS BASE_INPUTS OUT [74,76,...,96]
   Then common_cap_quintic_response.cjs selects the printed global indices only.
   BASE_INPUTS must belong to exactly this saved field; it cannot be a previous
   accepted raw relabelled as a new-point Jacobian. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),{load,validate}=require("./common_cap_quintic_trial.cjs"),{hex}=require("./raw100_inward_height.cjs"),{inner}=require("./keep_extended_taylor_port.cjs");
const {solve}=require("./common_cap_cartesian_tangent.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p)),same=(a,b)=>encode(a)===encode(b);
function save(p,x){
 fs.mkdirSync(path.dirname(p),{recursive:true});const text=encode(x);
 for(;;){try{fs.writeFileSync(p+".tmp",text);fs.renameSync(p+".tmp",p);return;}catch(e){if(e.code!=="ENOSPC")throw e;try{fs.unlinkSync(p+".tmp");}catch{}console.log(JSON.stringify({waiting_for_disk:true,file:path.basename(p)}));Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,5000);}}
}
function run(rawPath,geoPath,controlPath,annulus,basePath,out,modeWord="74,76,78,80,82,84,86,88,90,92,94,96"){
 const d=load(rawPath,geoPath,controlPath),wPath=path.join(annulus,"quintic.json"),w=read(wPath),old=read(basePath);validate(w,d.identity);
 if(old.identity.canonical_curve!==d.identity.canonical||old.identity.controls!==d.identity.control||old.identity.shared_controls!==d.identity.shared||old.identity.quintic!==sha(wPath)||old.identity.stored_jet!==hash(words(w.jets.flat(2))))throw Error("The paid boundary package is not at this exact original field point");
 if(old.polar_units.length!==6||old.polar.length!==6||old.columns.length!==old.shape.length||old.units.length!==old.shape.length||old.variations.length!==old.shape.length+6||!same(old.columns,old.shape.map(v=>v.column))||!same(old.units,old.shape.map(v=>v.unit))||!same(old.variations,[...old.polar,...old.shape].map(v=>v.variation)))throw Error("Incomplete original analytic boundary package");
 const sourceNames=["common_cap_cartesian_tangent.cjs","analytic_raw_cone_derivatives.cjs","common_cap_polar_tangent.cjs"],sources=Object.fromEntries(sourceNames.map(f=>[f,sha(path.join(__dirname,f))]));
 if(!same(old.identity.sources,sources))throw Error("Different proved analytic boundary source; use an explicit new derivation");
 const center=inner(d.control.polar_delta_hex.map(hex));
 if(!same(center,w.inner)||w.base!==center[0][0])throw Error("Different exact installed polar words");
 const modes=modeWord.split(",").map(Number);
 if(!modes.length||modes.some(m=>!Number.isSafeInteger(m)||m<2||m%2)||new Set(modes).size!==modes.length)throw Error("Supply distinct positive even original modes");
 const columns=[...modes.map(m=>["z",m]),...modes.map(m=>["p",m])],keys=new Set(old.columns.map(c=>c.join(":")));
 for(const [type,m]of columns){if(keys.has(type+":"+m))throw Error("The requested original column is already paid");if(type==="z"?!d.raw.even.includes(m):!d.raw.odd.includes(m-1)||!d.raw.odd.includes(m+1))throw Error("This mode is not represented by the original raw words");}
 const units=columns.map(([type,m])=>m<50?(type==="z"?1e-9:1e-11):m<64?(type==="z"?1e-11:1e-13):(type==="z"?1e-13:1e-14)),parent=sha(basePath),offset=old.variations.length;
 const edge=read(path.join(annulus,"height-edge.json")).edge,faces=[0,1,2].map(a=>read(path.join(annulus,"cartesian-edge-"+a+".json")).edge);
 const extension={parent_inputs_sha256:parent,parent_columns:offset,canonical:d.identity.canonical,quintic:sha(wPath),stored_jet:old.identity.stored_jet,raw_columns:columns,units,global_indices:columns.map((_,j)=>offset+j),sources,driver:sha(__filename),runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null},scope:"Only these new analytic boundary columns; original package contents retained verbatim as values, with their original identity."};
 const added=columns.map((column,j)=>{
  const key={extension,column,unit:units[j]},file=path.join(out,"append-cauchy-"+column.join("")+".json");
  if(fs.existsSync(file)){const v=read(file);if(!same(v.key,key)||v.sha256!==hash(encode(v.value)))throw Error("Different appended Cauchy checkpoint");return v.value;}
  const q=solve(d.raw,d.geo,column,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:224,unit:units[j]}),b=q.base.records.at(-1),v=q.derivative.records.at(-1),{faces:baseFaces,...baseEdge}=b;
  if(!same(baseFaces,faces)||!same(baseEdge,edge))throw Error("An appended tangent changed the original complete Cauchy base words");
  const value={column,unit:units[j],edge:v,variation:{label:(column[0]==="z"?"vertical":"horizontal")+"-"+column[1],inner_height:[0],inner_radial:[0],outer_height:v.height.slice(0,97),outer_radial:v.radial.slice(0,97)}};
  save(file,{key,sha256:hash(encode(value)),value});console.log(JSON.stringify({stage:"append_analytic_quintic_boundary",canonical:d.identity.canonical,global_column:offset+j,column,unit:units[j],sha256:hash(encode(value))}));if(typeof globalThis.gc==="function")globalThis.gc();return value;
 });
 const report={...old,columns:[...old.columns,...columns],units:[...old.units,...units],shape:[...old.shape,...added],variations:[...old.variations,...added.map(v=>v.variation)],driver:sha(__filename),extension};
 if(!same(report.shape.slice(0,old.shape.length),old.shape)||!same(report.polar,old.polar)||!same(report.variations.slice(0,offset),old.variations))throw Error("An existing paid boundary column changed");
 save(path.join(out,"inputs.json"),report);save(path.join(out,"append-manifest.json"),extension);
 console.log(JSON.stringify({stage:"append_quintic_inputs_complete",canonical:d.identity.canonical,parent_inputs_sha256:parent,sha256:hash(encode(report)),appended_columns:columns.length,indices:extension.global_indices,scope:extension.scope}));return report;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
