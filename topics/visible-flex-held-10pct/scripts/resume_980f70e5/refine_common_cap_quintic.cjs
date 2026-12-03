/* Same physical input, scalar placement and degree-192 height traces at every level.
   CLI: seed|return|verify RAW GEO CONTROL PAID OUT FACTOR COSINE_ORDER ANGLES [STEPS=24]
   PAID is the existing original 626-cell field; it is never solved again here.
   Higher interior angular modes have exactly zero boundary heights. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),K=require("./raw100_inward_height.cjs"),common=require("./joint_common_positive_annulus.cjs"),original=require("./common_cap_quintic_trial.cjs");
const {inner}=require("./keep_extended_taylor_port.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p)),same=(a,b)=>encode(a)===encode(b);
function save(file,value){
 fs.mkdirSync(path.dirname(file),{recursive:true});const content=encode(value);
 for(;;)try{fs.writeFileSync(file+".tmp",content);fs.renameSync(file+".tmp",file);return;}catch(e){if(e.code!=="ENOSPC")throw e;try{fs.unlinkSync(file+".tmp");}catch{}console.log(JSON.stringify({waiting_for_disk:true,file:path.basename(file)}));Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,5000);}
}
function fieldSave(file,w){
 const before=w.jets.flat(2);save(file,w);const stored=read(file),after=stored.jets.flat(2);let count=0;
 if(before.length!==after.length)throw Error("Changed saved representation");
 for(let j=0;j<before.length;j++)if(!Object.is(before[j],after[j])){if(!Object.is(before[j],-0)||!Object.is(after[j],0))throw Error("Changed a nonzero refined field word");count++;}
 save(file.replace(/\.json$/,"-identity.json"),{memory_jet:hash(words(before)),stored_jet:hash(words(after)),negative_zero_words:count});return stored;
}
function validate(w,data){
 const {identity,control}=data,p=w.refinement;
 for(const k of ["canonical","control","shared","raw","geometry"])if(w[k]!==identity[k])throw Error("Changed refined physical input "+k);
 if(!p||p.schema!=="fixed-common-cap-refinement-v1"||!Number.isSafeInteger(p.factor)||p.factor<1||!Number.isInteger(Math.log2(p.factor))||!Number.isSafeInteger(p.cosine_order)||p.cosine_order<96||p.height_trace_cutoff!==96||!Number.isInteger(Math.log2(p.angular_nodes))||p.angular_nodes<256||p.cosine_order>=p.angular_nodes/2)throw Error("Invalid explicit refinement representation");
 if(!same(w.radial,common.nested(p.factor))||w.jets.length!==w.radial.length||!w.jets.every(n=>n.length===3&&n.every(a=>a.length===p.cosine_order+1&&a.every(Number.isFinite))))throw Error("Different complete original material grid");
 const port=inner(control.polar_delta_hex.map(K.hex));if(!same(w.inner,port)||w.base!==port[0][0])throw Error("Changed installed polar words or physical scalar placement");
 for(let k=0;k<=p.cosine_order;k++){
  const left=k===0?0:k<=96?(w.inner[0][k]||0):0,right=k===0?w.outer.height[0]-w.base:k<=96?(w.outer.height[k]||0):0;
  if(w.jets[0][0][k]!==left||w.jets.at(-1)[0][k]!==right)throw Error("Changed exact fixed Dirichlet coefficient "+k);
 }
}
function loadPaid(rawPath,geoPath,controlPath,paid,factor,order,angles){
 const data=original.load(rawPath,geoPath,controlPath),wPath=path.join(paid,"quintic.json"),w=read(wPath);original.validate(w,data.identity);
 const port=inner(data.control.polar_delta_hex.map(K.hex));if(!same(w.inner,port)||w.base!==port[0][0])throw Error("The original field does not have the installed polar mean");
 if(!w.collocation?.history?.length||!w.collocation.history.at(-1).every(Number.isFinite)||w.collocation.history.at(-1)[1]<=0)throw Error("Missing actual original collocation return");
 const edgeFiles=["height-edge.json",...[0,1,2].map(j=>"cartesian-edge-"+j+".json")],edges={};
 for(const name of edgeFiles){const q=read(path.join(paid,name));for(const k of ["canonical","control","shared","raw","geometry"])if(q.identity[k]!==data.identity[k])throw Error("Different fixed Cauchy reference "+name);edges[name]=sha(path.join(paid,name));}
 if(!same(read(path.join(paid,"height-edge.json")).edge,w.outer))throw Error("Different full original outer words");
 if(!Number.isSafeInteger(factor)||factor<1||!Number.isInteger(Math.log2(factor))||!Number.isSafeInteger(order)||order<96||!Number.isInteger(Math.log2(angles))||angles<256||order>=angles/2)throw Error("Specify factor, cosine order and angular quadrature explicitly");
 if(factor===2&&order===96&&angles===256)throw Error("This original level is already paid; consume it directly");
 const sources=Object.fromEntries(["joint_quintic_equation.cjs","raw100_inward_height.cjs","joint_common_positive_annulus.cjs","joint_positive_annulus_guard.cjs","joint_radial_development.cjs","keep_extended_taylor_port.cjs"].map(f=>[f,sha(path.join(__dirname,f))]));
 const key={schema:"fixed-common-cap-refinement-v1",identity:data.identity,parent_field:sha(wPath),parent_stored_jet:hash(words(w.jets.flat(2))),parent_collocation:w.collocation,edge_files:edges,physical_base:w.base,inner_sha256:hash(encode(w.inner)),outer_sha256:hash(encode(w.outer)),factor,cosine_order:order,angular_nodes:angles,height_trace_cutoff:96,sources,driver:sha(__filename)};
 return {...data,w,key,paid};
}
function rationalCompare(a,b){const x=BigInt(a[0])*BigInt(b[1])-BigInt(b[0])*BigInt(a[1]);return x<0n?-1:x>0n?1:0;}
function at(w,target){
 const rat=w.radial;if(rationalCompare(target,rat[0])<0||rationalCompare(target,rat.at(-1))>0)throw Error("No extrapolated physical radius");
 let lo=0,hi=rat.length-1;
 while(lo<=hi){const m=(lo+hi)>>1,c=rationalCompare(rat[m],target);if(c===0)return w.jets[m].map(a=>a.slice());if(c<0)lo=m+1;else hi=m-1;}
 const i=hi,l=rat[i],r=rat[i+1],dh=BigInt(r[0])*BigInt(l[1])-BigInt(l[0])*BigInt(r[1]),hd=BigInt(r[1])*BigInt(l[1]);
 const dx=BigInt(target[0])*BigInt(l[1])-BigInt(l[0])*BigInt(target[1]),xd=BigInt(target[1])*BigInt(l[1]),h=Number(dh)/Number(hd),x=Number(dx*hd)/Number(xd*dh);
 const a=w.jets[i],b=w.jets[i+1],out=[[],[],[]];
 for(let k=0;k<a[0].length;k++){
  const z=a[0][k],s=h*a[1][k],A=h*h*a[2][k]/2,D=b[0][k]-z-s-A,V=h*b[1][k]-s-2*A,Q=h*h*b[2][k]-2*A;
  const c=10*D-4*V+Q/2,d=-15*D+7*V-Q,e=6*D-3*V+Q/2;
  out[0].push(z+x*(s+x*(A+x*(c+x*(d+x*e)))));
  out[1].push((s+x*(2*A+x*(3*c+x*(4*d+5*x*e))))/h);
  out[2].push((2*A+x*(6*c+x*(12*d+20*x*e)))/(h*h));
 }
 return out;
}
function seed(d){
 const radial=common.nested(d.key.factor),jets=radial.map(r=>at(d.w,r).map(a=>a.concat(Array(d.key.cosine_order+1-a.length).fill(0))));
 const out={...d.w,radial,jets,refinement:d.key,initial_guess:{field:d.key.parent_field,stored_jet:d.key.parent_stored_jet,role:"Exact-rational-grid quintic resampling and zero angular extension are only a starting guess; the new original rows must be returned."}};
 delete out.collocation;validate(out,d);return out;
}
function prepare(d,out){
 fs.mkdirSync(out,{recursive:true});const kp=path.join(out,"refinement-binding.json");
 if(fs.existsSync(kp)&&!same(read(kp),d.key))throw Error("Refusing to overwrite another refinement package");save(kp,d.key);
 for(const [name,id]of Object.entries(d.key.edge_files)){const target=path.join(out,name);if(fs.existsSync(target)){if(sha(target)!==id)throw Error("Changed fixed edge copy");}else fs.copyFileSync(path.join(d.paid,name),target);}
}
function run(action,rawPath,geoPath,controlPath,paid,out,factorWord,orderWord,angleWord,stepsWord="24"){
 const d=loadPaid(rawPath,geoPath,controlPath,paid,+factorWord,+orderWord,+angleWord),file=path.join(out,"quintic.json");prepare(d,out);
 if(action==="seed"){
  if(fs.existsSync(file)){const w=read(file);validate(w,d);if(!same(w.refinement,d.key))throw Error("Different existing refined field");console.log(JSON.stringify({stage:"fixed_input_refinement_seed",reused:true,field:sha(file),cells:w.radial.length-1}));return w;}
  const w=fieldSave(file,seed(d));save(path.join(out,"edge.json"),original.boundary(w));console.log(JSON.stringify({stage:"fixed_input_refinement_seed",field:sha(file),stored_jet:hash(words(w.jets.flat(2))),cells:w.radial.length-1,cosine_order:d.key.cosine_order,angular_nodes:d.key.angular_nodes,scope:"Seed only; no convergence claim."}));return w;
 }
 const w=read(file);validate(w,d);if(!same(w.refinement,d.key))throw Error("Different actual refinement point");
 if(action==="return"){
  const steps=+stepsWord;if(!Number.isSafeInteger(steps)||steps<1)throw Error("Positive explicit original iteration count required");
  const ret=require("./joint_quintic_equation.cjs").collocationTrial({rat:w.radial,jets:w.jets},d.raw,d.geo,K,{angles:d.key.angular_nodes,steps});
  const actual=fieldSave(file,{...w,jets:ret.jets,collocation:{input_jet:hash(words(w.jets.flat(2))),cosine_order:d.key.cosine_order,angular_nodes:d.key.angular_nodes,maximum_steps:steps,history:ret.history,original_equation:d.key.sources["joint_quintic_equation.cjs"]}});
  validate(actual,d);const edge=original.boundary(actual);save(path.join(out,"edge.json"),edge);
  const last=ret.history.at(-1),report={stage:"fixed_input_original_return",canonical:actual.canonical,field:sha(file),stored_jet:edge.jet,cells:actual.radial.length-1,cosine_order:d.key.cosine_order,angular_nodes:d.key.angular_nodes,history:ret.history,boundary:edge.difference_sizes,below_original_iteration_tolerance:last[0]<1e-11,scope:"Actual original rows at the unchanged physical input and scalar mean. No monotone refinement or exact zero-period conclusion is assumed."};
  save(path.join(out,"return-summary.json"),report);console.log(JSON.stringify(report));if(!last.every(Number.isFinite)||last[1]<=0)throw Error("Returned field left the positive branch");return actual;
 }
 if(action==="verify"){
  if(!w.collocation?.history?.length)throw Error("The seed has not been returned on its own original equations");
  const g=require("./joint_positive_annulus_guard.cjs"),dev=require("./joint_radial_development.cjs"),L=w.radial.length-1,N=2**Math.ceil(Math.log2(1024*d.key.cosine_order/96));
  const rows=g.measure(w.jets,w.radial,d.raw,d.geo,K.hex,Array.from({length:L},(_,j)=>j),N,128);save(path.join(out,"continuous-rows.json"),rows);
  const spins=g.endTurns(w.jets,w.radial,d.raw,d.geo,K.hex,[[0,"0"],[L,"0"]]);save(path.join(out,"continuous-spins.json"),spins);
  const gradient=g.closure(rows,w.radial,w.jets).trial_gradient_upper,transfer=dev.integrate(w,rows,spins[0],gradient);
  Object.assign(transfer,{canonical:w.canonical,target_E_upper:dev.metricUpper(w.radial,d.raw,d.geo),outer_spin:spins[1],boundary:original.boundary(w).difference_sizes,refinement_binding_sha256:sha(path.join(out,"refinement-binding.json")),cosine_order:d.key.cosine_order,angular_norming_nodes:N});
  save(path.join(out,"continuous-spatial.json"),transfer);console.log(JSON.stringify({stage:"fixed_input_refinement_continuous",...transfer}));return transfer;
 }
 throw Error("Expected seed, return or verify");
}
module.exports={rationalCompare,at,validate,loadPaid,seed,run};
if(require.main===module)run(...process.argv.slice(2));
