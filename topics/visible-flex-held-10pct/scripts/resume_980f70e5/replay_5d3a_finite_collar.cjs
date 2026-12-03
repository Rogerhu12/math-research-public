"use strict";
// A new finite Cartesian collar for the complete 5d3a rim. No 988d field is read.
const fs=require("node:fs"),path=require("node:path");
const {hash}=require("./joint_positive_height.cjs"),{inputs,ids}=require("./common_5d3a_spatial_annulus.cjs");
const {collect}=require("./common_finite_collar_build.cjs");
const {bound,geometry,directPoint,exactInner,Q,q}=require("./common_finite_collar_verify.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p));
function run(action,paid,dir){
 fs.mkdirSync(dir,{recursive:true});const data=inputs(paid),write=(name,value)=>fs.writeFileSync(path.join(dir,name),encode(value));
 if(action==="build"){
  const field=collect(data.rim,data.geo,{width:.00045,modes:224,nodes:1024,step:.000035,orders:256});
  if(field.knots.length!==91||field.knots[0]!==.2566||field.knots.at(-1)!==Number.parseFloat(.295))throw Error("Changed complete physical collar domain");
  write("raw.json",data.rim);write("collar.json",field);
  console.log(JSON.stringify({canonical:ids.canonical,field:hash(encode(field)),cells:field.knots.length-1}));return;
 }
 const raw=read(path.join(dir,"raw.json")),field=read(path.join(dir,"collar.json"));
 if(hash(encode(require("./joint_cap_extended_dirichlet.cjs").canonical(raw)))!==ids.canonical)throw Error("Different complete 5d3a rim");
 if(action==="verify"){
  const cells=[],shape=[],best={};let worst=q(0),where=0;
  for(let i=0;i+1<field.knots.length;i++){
   const gram=bound(field,i,raw,data.geo),s=geometry(raw,field,i),value=new Q(...gram.rational.split("/"));cells.push(gram.rational);shape.push(s);
   if(value.cmp(worst)>0){worst=value;where=i;}
   for(const [key,word]of Object.entries(s)){const x=new Q(...word.split("/"));if(!best[key]||(["K","radius","eta"].includes(key)?x.cmp(best[key])>0:x.cmp(best[key])<0))best[key]=x;}
   if([0,28,48,89].includes(i))directPoint(field,i,q(2,7));
  }
  const cellPacket={gram:cells,shape};write("cells.json",cellPacket);
  const receipt={canonical_curve:ids.canonical,raw_input:ids.raw,metric_input:ids.geometry,controls:ids.control,shared_words:ids.shared,
   field:hash(encode(field)),raw:hash(encode(raw)),cells:hash(encode(cellPacket)),worst:where,gram:worst.toString(),
   geometry:Object.fromEntries(Object.entries(best).map(([k,v])=>[k,v.toString()])),display:{gram:worst.num(),geometry:Object.fromEntries(Object.entries(best).map(([k,v])=>[k,v.num()]))},
   passes_metric:worst.cmp(q(1,10n**11n))<0,passes_geometry:best.K.cmp(q(1))<0&&best.eta.cmp(q(1,100))<0&&best.det.cmp(q(1,4))>0&&best.nz.cmp(q(99,100))>0};
  write("receipt.json",receipt);const inner=exactInner(raw,field);inner.canonical_curve=ids.canonical;inner.field_sha256=receipt.field;write("inner-rational.json",inner);
  console.log(JSON.stringify({canonical:ids.canonical,...receipt.display,passes_metric:receipt.passes_metric,passes_geometry:receipt.passes_geometry}));return;
 }
 if(action==="lift"){
  const receipt=read(path.join(dir,"receipt.json")),cells=read(path.join(dir,"cells.json"));
  if(receipt.field!==hash(encode(field))||receipt.cells!==hash(encode(cells))||receipt.canonical_curve!==ids.canonical)throw Error("Different paid finite collar");
  const {exactLift,combine}=require("./common_finite_collar_frenet.cjs"),measured=exactLift(raw,field),lifted=combine(measured,cells.shape,receipt.gram);
  const result={canonical:ids.canonical,field:receipt.field,terminal:measured,corrected:lifted,passes_metric:new Q(...lifted.integer.spectral.split("/")).cmp(q(1,10n**11n))<0};write("lift.json",result);console.log(JSON.stringify({canonical:ids.canonical,passes_metric:result.passes_metric,...lifted.display}));return;
 }
 throw Error("Expected build, verify, or lift");
}
module.exports={run};
if(require.main===module)run(...process.argv.slice(2));
