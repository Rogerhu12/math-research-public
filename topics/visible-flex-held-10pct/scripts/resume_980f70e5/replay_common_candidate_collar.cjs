/* Pay a finite Cartesian collar for the explicitly supplied common raw. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),{load}=require("./common_cap_quintic_trial.cjs");
const {hash}=require("./joint_positive_height.cjs"),{canonical}=require("./joint_cap_extended_dirichlet.cjs"),{collect}=require("./common_finite_collar_build.cjs");
const {bound,geometry,directPoint,exactInner,Q,q}=require("./common_finite_collar_verify.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p));
function save(p,x){const text=encode(x);for(;;){try{fs.writeFileSync(p+".tmp",text);fs.renameSync(p+".tmp",p);return;}catch(e){if(e.code!=="ENOSPC")throw e;try{fs.unlinkSync(p+".tmp");}catch{}console.log(JSON.stringify({waiting_for_disk:true,file:path.basename(p)}));Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,5000);}}}
function run(action,rawPath,geoPath,controlPath,dir){
 const data=load(rawPath,geoPath,controlPath),id=data.identity.canonical;fs.mkdirSync(dir,{recursive:true});
 const sources=Object.fromEntries(["common_finite_collar_build.cjs","common_finite_collar_verify.cjs","common_finite_collar_frenet.cjs"].map(f=>[f,hash(fs.readFileSync(path.join(__dirname,f)))])),binding={...data.identity,sources};
 if(action==="build"){
  if(fs.existsSync(path.join(dir,"collar.json"))&&fs.existsSync(path.join(dir,"identity.json"))){if(encode(read(path.join(dir,"identity.json")))!==encode(binding))throw Error("Changed actual collar identity");console.log(JSON.stringify({canonical:id,reused:true,field:hash(fs.readFileSync(path.join(dir,"collar.json")))}));return;}
  const field=collect(data.raw,data.geo,{width:.00045,modes:224,nodes:1024,step:.000035,orders:256});
  if(field.knots.length!==91||field.knots[0]!==.2566||field.knots.at(-1)!==.295)throw Error("Changed complete physical collar domain");
  save(path.join(dir,"raw.json"),data.raw);save(path.join(dir,"collar.json"),field);save(path.join(dir,"identity.json"),binding);console.log(JSON.stringify({canonical:id,field:hash(encode(field)),cells:90}));return;
 }
 if(encode(read(path.join(dir,"identity.json")))!==encode(binding))throw Error("Unpaid collar source or input identity");
 const raw=read(path.join(dir,"raw.json")),field=read(path.join(dir,"collar.json"));if(hash(encode(canonical(raw)))!==id)throw Error("Different complete common rim");
 if(action==="verify"){
  const cells=[],shape=[],best={};let worst=q(0),where=0;
  for(let i=0;i+1<field.knots.length;i++){
   const gram=bound(field,i,raw,data.geo),s=geometry(raw,field,i),value=new Q(...gram.rational.split("/"));cells.push(gram.rational);shape.push(s);
   if(value.cmp(worst)>0){worst=value;where=i;}
   for(const [key,word]of Object.entries(s)){const x=new Q(...word.split("/"));if(!best[key]||(["K","radius","eta"].includes(key)?x.cmp(best[key])>0:x.cmp(best[key])<0))best[key]=x;}
   if([0,28,48,89].includes(i))directPoint(field,i,q(2,7));
  }
  const packet={gram:cells,shape};save(path.join(dir,"cells.json"),packet);
  const receipt={canonical_curve:id,raw_input:binding.raw,metric_input:binding.geometry,controls:binding.control,shared_words:binding.shared,field:hash(encode(field)),raw:hash(encode(raw)),cells:hash(encode(packet)),worst:where,gram:worst.toString(),geometry:Object.fromEntries(Object.entries(best).map(([k,v])=>[k,v.toString()])),display:{gram:worst.num(),geometry:Object.fromEntries(Object.entries(best).map(([k,v])=>[k,v.num()]))},passes_metric:worst.cmp(q(1,10n**11n))<0,passes_geometry:best.K.cmp(q(1))<0&&best.eta.cmp(q(1,100))<0&&best.det.cmp(q(1,4))>0&&best.nz.cmp(q(99,100))>0};
  save(path.join(dir,"receipt.json"),receipt);const trace=exactInner(raw,field);trace.canonical_curve=id;trace.field_sha256=receipt.field;save(path.join(dir,"inner-rational.json"),trace);
  console.log(JSON.stringify({canonical:id,...receipt.display,passes_metric:receipt.passes_metric,passes_geometry:receipt.passes_geometry}));return;
 }
 if(action==="lift"){
  const receipt=read(path.join(dir,"receipt.json")),cells=read(path.join(dir,"cells.json"));if(receipt.field!==hash(encode(field))||receipt.cells!==hash(encode(cells))||receipt.canonical_curve!==id)throw Error("Different paid actual collar");
  const {exactLift,combine}=require("./common_finite_collar_frenet.cjs"),measured=exactLift(raw,field),lifted=combine(measured,cells.shape,receipt.gram),result={canonical:id,field:receipt.field,terminal:measured,corrected:lifted,passes_metric:new Q(...lifted.integer.spectral.split("/")).cmp(q(1,10n**11n))<0};
  save(path.join(dir,"lift.json"),result);console.log(JSON.stringify({canonical:id,passes_metric:result.passes_metric,...lifted.display}));return;
 }
 throw Error("Expected build, verify or lift");
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
