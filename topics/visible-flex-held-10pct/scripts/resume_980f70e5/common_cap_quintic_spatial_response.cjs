/* Whole-chart Cartesian end responses from the paid bf82 quintic directions. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto");
const {load,validate}=require("./common_cap_quintic_trial.cjs"),{fullChart}=require("./common_cap_cartan_full_jet.cjs");
const {chartPoints}=require("./joint_radial_development.cjs"),{capTerms,polynomialTrace,fourierTrace}=require("./common_cap_cartesian_development.cjs"),{hex}=require("./raw100_inward_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex"),sha=p=>hash(fs.readFileSync(p)),read=p=>JSON.parse(fs.readFileSync(p)),zero=()=>Array.from({length:6},()=>[0,0,0]);
function save(p,x){fs.mkdirSync(path.dirname(p),{recursive:true});const text=encode(x);fs.writeFileSync(p+".tmp",text);fs.renameSync(p+".tmp",p);}
function run(rawPath,geoPath,controlPath,paid,out,which=null,angles=1024,splits=2){
 const data=load(rawPath,geoPath,controlPath),{raw,geo,control}=data,wPath=path.join(paid,"annulus/quintic.json"),w=read(wPath),inputPath=path.join(paid,"inputs/inputs.json"),inputs=read(inputPath),responsePath=path.join(paid,"response/response.json"),response=read(responsePath);
 validate(w,data.identity);
 if(sha(wPath)!==response.identity.quintic||sha(inputPath)!==response.identity.cauchy_response||inputs.identity.canonical_curve!==data.identity.canonical||inputs.identity.controls!==data.identity.control||response.identity.control!==data.identity.control||response.identity.canonical!==data.identity.canonical)throw Error("Different paid full quintic response point");
 if(angles<512||!Number.isInteger(Math.log2(angles))||!Number.isInteger(splits)||splits<1)throw Error("Unresolved full spatial sampling");
 const sources=Object.fromEntries(["common_cap_cartan_full_jet.cjs","common_cap_cartesian_development.cjs","joint_radial_development.cjs","common_cap_quintic_trial.cjs"].map(f=>[f,sha(path.join(__dirname,f))]));
 const identity={...data.identity,field:sha(wPath),stored_jet:response.identity.stored_jet,boundary:sha(inputPath),response:sha(responsePath),sources,driver:sha(__filename),angles,splits,runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null}};
 const indices=Array.from({length:angles/4+1},(_,j)=>j),options={angles,indices,splits},terms=capTerms(control.polar_delta_hex.map(hex)),faces=[0,1,2].map(k=>read(path.join(paid,"annulus/cartesian-edge-"+k+".json")).edge),empty={jets:w.jets.map(n=>n.map(a=>a.map(()=>0))),base_shift:0};
 const targets={inner:theta=>polynomialTrace(terms,.018,theta),outer:theta=>fourierTrace(faces,theta)},baseFile=path.join(out,"baseline.json");let baseline;
 const same=(a,b)=>encode(a)===encode(b),maxima=rows=>Array.from({length:6},(_,k)=>Math.max(...rows.map(row=>Math.hypot(...row[k]))));
 if(fs.existsSync(baseFile)){baseline=read(baseFile);if(!same(baseline.identity,identity))throw Error("Changed closed-phase baseline checkpoint");}
 else{
  const model=fullChart(w,raw,geo,empty,options),checkIndices=[0,angles/8,angles/4],original=chartPoints(w,raw,geo,angles,checkIndices,splits);
  for(let j=0;j<checkIndices.length;j++)for(const [side,index]of[["inner",0],["outer",w.jets.length-1]])for(let k=0;k<3;k++)if(!Object.is(model.samples[checkIndices[j]][side].base[0][k],original.samples[j].curve[index][k+1]))throw Error("Original complete chart position changed");
  const fine=fullChart(w,raw,geo,empty,{...options,splits:2*splits}),angularFine=fullChart(w,raw,geo,empty,{...options,angles:2*angles,indices:indices.map(j=>2*j)}),sides={};
  for(const side of["inner","outer"]){
   const actual=model.samples.map(s=>s[side].base),reference=model.samples.map(s=>targets[side](s.theta)),residual=actual.map((a,j)=>a.map((v,k)=>v.map((x,d)=>x-reference[j][k][d]))),difference=actual.map((a,j)=>a.map((v,k)=>v.map((x,d)=>x-fine.samples[j][side].base[k][d])));
   const angularDifference=actual.map((a,j)=>a.map((v,k)=>v.map((x,d)=>x-angularFine.samples[j][side].base[k][d])));
   sides[side]={theta:model.samples.map(s=>s.theta),actual,reference,baseline:residual,maximum:maxima(residual),radial_substep_difference:maxima(difference),angular_node_difference:maxima(angularDifference),phase:model.samples.map(s=>s[side].phase)};
  }
  baseline={identity,sides,actual_sha256:hash(encode(model.samples.map(s=>[s.inner.base,s.outer.base]))),scope:model.scope};save(baseFile,baseline);
  console.log(JSON.stringify({stage:"whole_cartan_baseline",canonical:w.canonical,sha256:hash(encode(baseline)),inner:sides.inner.maximum,outer:sides.outer.maximum,radial_substep_difference:{inner:sides.inner.radial_substep_difference,outer:sides.outer.radial_substep_difference},angular_node_difference:{inner:sides.inner.angular_node_difference,outer:sides.outer.angular_node_difference}}));
 }
 const selected=which||response.columns,columns=[];
 for(const j of selected){
  const row=response.variations.find(v=>v.column===j);if(!row)throw Error("Missing actual quintic direction "+j);
  const packetFile=path.join(paid,"response/jets-"+j+".json.gz"),packet=JSON.parse(zlib.gunzipSync(fs.readFileSync(packetFile)));
  if(hash(encode(packet))!==row.jet_packet_sha256||!same(packet.key.identity,response.identity)||packet.key.column!==j||!same(packet.key.rhs,inputs.variations[j]))throw Error("Changed actual full direction field");
  const key={identity,column:j,jet_packet_sha256:row.jet_packet_sha256},file=path.join(out,"column-"+j+".json");
  if(fs.existsSync(file)){const q=read(file);if(!same(q.key,key))throw Error("Changed whole-chart column checkpoint");columns.push(q.value);continue;}
  const model=fullChart(w,raw,geo,packet,options);if(hash(encode(model.samples.map(s=>[s.inner.base,s.outer.base])))!==baseline.actual_sha256)throw Error("A parameter tangent changed the whole-chart base");
  const polar=j<inputs.polar_units.length,reference={inner:polar?theta=>polynomialTrace(inputs.polar[j].dterms,.018,theta):zero,outer:polar?zero:theta=>fourierTrace(inputs.shape[j-inputs.polar_units.length].edge.faces,theta)},sides={};
  for(const side of["inner","outer"]){
   const actual=model.samples.map(s=>s[side].derivative),target=model.samples.map(s=>reference[side](s.theta)),derivative=actual.map((a,k)=>a.map((v,d)=>v.map((x,q)=>x-target[k][d][q])));
   sides[side]={derivative,phase:model.samples.map(s=>s[side].phase.slice(3)),maximum:maxima(derivative)};
  }
  const value={column:j,definition:response.definitions.find(d=>d.column===j),sides};save(file,{key,value});columns.push(value);
  console.log(JSON.stringify({stage:"whole_cartan_column",column:j,inner:sides.inner.maximum,outer:sides.outer.maximum,sha256:hash(encode({key,value}))}));if(typeof globalThis.gc==="function")globalThis.gc();
 }
 const sides=Object.fromEntries(["inner","outer"].map(side=>[side,{...baseline.sides[side],columns:columns.map(q=>({column:q.column,...q.sides[side]}))}]));
 const report={identity,columns:selected,definitions:columns.map(q=>q.definition),jet_order:["X","r","theta","rr","rtheta","thetatheta"],quarter_nodes:indices.length,full_circle_angular_nodes:angles,sides,scope:"Common raw, own 626-cell full Jacobian and original closed-phase whole-chart Cartesian observations; angular jets are not replaced by ideal local boundary developments. Finite model only; continuous glue costs must be paid separately."};
 save(path.join(out,"response.json"),report);console.log(JSON.stringify({stage:"whole_cartan_complete",canonical:w.canonical,columns:selected.length,quarter_nodes:indices.length,sha256:hash(encode(report))}));return report;
}
if(require.main===module){const [raw,geo,controls,paid,out,which="all",angles="1024",splits="2"]=process.argv.slice(2);run(raw,geo,controls,paid,out,which==="all"?null:which.split(",").map(Number),+angles,+splits);}
module.exports={run};
