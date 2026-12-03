/* Read all Cartesian end jets of a truly returned fixed-input refined cap; the original fullChart program is unchanged. */
"use strict";
const fs=require("node:fs"),path=require("node:path");
const {load}=require("./common_cap_quintic_trial.cjs"),{validate}=require("./refine_common_cap_quintic.cjs");
const {fullChart}=require("./common_cap_cartan_full_jet.cjs");
const {chartPoints}=require("./joint_radial_development.cjs");
const {capTerms,polynomialTrace,fourierTrace}=require("./common_cap_cartesian_development.cjs");
const {hex}=require("./raw100_inward_height.cjs");
const {hash,words}=require("./joint_positive_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function save(file,value){fs.mkdirSync(path.dirname(file),{recursive:true});fs.writeFileSync(file+".partial",encode(value));fs.renameSync(file+".partial",file);}
function run(rawPath,geoPath,controlPath,annulus,outFile,angles=1024,splits=2){
 const data=load(rawPath,geoPath,controlPath),{raw,geo,control}=data,file=path.join(annulus,"quintic.json"),w=read(file);
 validate(w,data);
 if(!w.collocation?.history?.length)throw Error("No original equation return for this refined field");
 if(angles<512||!Number.isInteger(Math.log2(angles))||!Number.isInteger(splits)||splits<1)throw Error("Invalid complete spatial readback resolution");
 const edgeNames=[0,1,2].map(k=>"cartesian-edge-"+k+".json"),packets=edgeNames.map(name=>read(path.join(annulus,name)));
 for(const q of packets)for(const key of["canonical","control","shared","raw","geometry"])if(q.identity[key]!==data.identity[key])throw Error("A Cartesian reference belongs to another cap: "+key);
 const heightPath=path.join(annulus,"height-edge.json"),height=read(heightPath);
 for(const key of["canonical","control","shared","raw","geometry"])if(height.identity[key]!==data.identity[key])throw Error("A height reference belongs to another cap: "+key);
 if(encode(height.edge)!==encode(w.outer))throw Error("The stored original cap uses another outer Cauchy trace");
 const identity={...data.identity,field:sha(file),stored_jet:hash(words(w.jets.flat(2))),height_edge:sha(heightPath),
  cartesian_edges:Object.fromEntries(edgeNames.map(name=>[name,sha(path.join(annulus,name))])),
  driver:sha(__filename),sources:Object.fromEntries(["common_cap_cartan_full_jet.cjs","common_cap_cartesian_development.cjs","joint_radial_development.cjs","common_cap_quintic_trial.cjs","refine_common_cap_quintic.cjs"].map(name=>[name,sha(path.join(__dirname,name))])),
  refinement:w.refinement,angles,splits,runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null}};
 const indices=Array.from({length:angles/4+1},(_,j)=>j),options={angles,indices,splits},zero={jets:w.jets.map(n=>n.map(a=>a.map(()=>0))),base_shift:0};
 const model=fullChart(w,raw,geo,zero,options),checkIndices=[0,angles/8,angles/4],original=chartPoints(w,raw,geo,angles,checkIndices,splits);
 for(let j=0;j<checkIndices.length;j++)for(const[side,index]of[["inner",0],["outer",w.jets.length-1]])for(let k=0;k<3;k++)if(!Object.is(model.samples[checkIndices[j]][side].base[0][k],original.samples[j].curve[index][k+1]))throw Error("Changed original whole-chart Cartesian positions");
 const fine=fullChart(w,raw,geo,zero,{...options,splits:2*splits}),angularFine=fullChart(w,raw,geo,zero,{...options,angles:2*angles,indices:indices.map(j=>2*j)});
 const terms=capTerms(control.polar_delta_hex.map(hex)),radius=w.radial[0][0]/w.radial[0][1],faces=packets.map(q=>q.edge);
 const targets={inner:theta=>polynomialTrace(terms,radius,theta),outer:theta=>fourierTrace(faces,theta)};
 const maximum=rows=>Array.from({length:6},(_,k)=>Math.max(...rows.map(row=>Math.hypot(...row[k])))),sides={};
 for(const side of["inner","outer"]){
  const actual=model.samples.map(s=>s[side].base),reference=model.samples.map(s=>targets[side](s.theta));
  const difference=against=>actual.map((a,j)=>a.map((v,k)=>v.map((x,d)=>x-against[j][k][d])));
  const baseline=difference(reference),radialDifference=difference(fine.samples.map(s=>s[side].base)),angularDifference=difference(angularFine.samples.map(s=>s[side].base));
  sides[side]={theta:model.samples.map(s=>s.theta),actual,reference,baseline,maximum:maximum(baseline),
   radial_substep_difference:maximum(radialDifference),angular_node_difference:maximum(angularDifference),phase:model.samples.map(s=>s[side].phase)};
 }
 const result={identity,jet_order:["X","r","theta","rr","rtheta","thetatheta"],quarter_nodes:indices.length,full_circle_angular_nodes:angles,sides,
  scope:"Actual full closed-phase chart from unchanged original continuous-quintic words, with complete reference jets and observed numerical resolution differences; no continuous enclosure is asserted."};
 save(outFile,result);
 console.log(encode({stage:"refined_original_whole_cartan_return",canonical:data.identity.canonical,field:identity.field,sha256:sha(outFile),
  sides:Object.fromEntries(Object.entries(sides).map(([side,q])=>[side,{maximum:q.maximum,radial_substep_difference:q.radial_substep_difference,angular_node_difference:q.angular_node_difference}]))}).trim());
 return result;
}
if(require.main===module){const[raw,geo,controls,annulus,out,angles="1024",splits="2"]=process.argv.slice(2);run(raw,geo,controls,annulus,out,+angles,+splits);}
module.exports={run};
