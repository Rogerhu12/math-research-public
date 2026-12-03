"use strict";
// Continue the paid 5d3a field on its own exact macro-aligned quintic grid.
// The old finite-difference field is only an initial guess, never a certificate.
const fs=require("node:fs"),path=require("node:path");
const kernel=require("./raw100_inward_height.cjs"),common=require("./joint_common_positive_annulus.cjs");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {inner}=require("./keep_extended_taylor_port.cjs");
const {hash,words}=require("./joint_positive_height.cjs");
const ids={
 canonical:"5d3ab4ab68defa275c98890705b79f634a501a5220480043f9003f1af3662983",
 raw:"9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7",
 geometry:"acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5",
 control:"852b6c3ddeb41856a20e728f44bb8d3111aaf16bd7b5f11ebdef72293226cff2",
 shared:"d8b60757d5287fe379e4059f822c152af528c705e96ff0030629c5de96926818",
 field:"2d7b1dd842a546ea3db22cb90012c4861e0eaf1e0be5bb63f6150f07a48e9946",
 report:"96f578d78a712b29c92d3b41b2c35982c26a749dc06148ad396cede5fd213737",
 height_edge:"a8079793fd4be982cd9154a4b89d54823e06dd9ee0d85872f558809287fbd3c4",
 ports:"aedd129a88f42a20ce8d3e96a2e1dbd789377867b55128f6d140b79214099dd6",
 cartesian:["ba678559917e14d226cc0af8fab766468f489d36465563be79811758bc410af7","c22dacd1eefa43dd7ebf27b29c88c7aec44f34a16020e134ad329e52546d1673","91e486be820a8a689aeb861d851931c497307b488786a7cf972adf5d925700d7"]
};
const encode=x=>JSON.stringify(x)+"\n",read=(p,expected)=>{const b=fs.readFileSync(p);if(expected&&hash(b)!==expected)throw Error("Changed paid 5d3a input: "+p);return JSON.parse(b);};
function save(p,w){fs.writeFileSync(p+".new",encode(w));fs.renameSync(p+".new",p);}
function saveTrial(p,w){
 const before=w.jets.flat(2);save(p,w);const stored=read(p),after=stored.jets.flat(2);let signedZeros=0;
 if(before.length!==after.length)throw Error("Changed saved trial shape");
 for(let j=0;j<before.length;j++)if(!Object.is(before[j],after[j])){
  if(!Object.is(before[j],-0)||!Object.is(after[j],0))throw Error("Changed nonzero saved trial word");signedZeros++;
 }
 save(p.replace(/\.json$/,"-identity.json"),{memory_jet:hash(words(before)),stored_jet:hash(words(after)),negative_zero_words:signedZeros});return stored;
}
function inputs(paid){
 const root=path.join(__dirname,"parameters"),raw=read(path.join(root,"keep-shared-cap/raw-100.json"),ids.raw),geo=read(path.join(root,"null-original-returns/keep/annulus-final.json"),ids.geometry);
 const controlPath=path.join(root,"common72-analytic-r256/keep-shared-cap/joint-full72-axis-return-cap.json"),c=read(controlPath,ids.control),s=read(path.resolve(path.dirname(controlPath),c.shared_definition.file),ids.shared),rim=install(raw,c,s);
 if(hash(encode(canonical(rim)))!==ids.canonical||c.complete_cartesian_words_sha256!==ids.canonical)throw Error("Changed complete Cartesian raw words");
 const stored=read(path.join(paid,"field.json"),ids.field),report=read(path.join(paid,"trial.json"),ids.report),edge=read(path.join(paid,"height-edge.json"),ids.height_edge),ports=read(path.join(paid,"ports.json"),ids.ports),faces=ids.cartesian.map((h,j)=>read(path.join(paid,`cartesian-edge-${j}.json`),h));
 for(const z of [stored,report,edge,ports,...faces])if(z.identity.canonical_curve!==ids.canonical||z.identity.controls!==ids.control||z.identity.metric_windows!==ids.geometry)throw Error("Different saved mathematical input");
 const M=stored.material;
 if(M.radial.length!==1153||M.theta.length!==256||M.relative_height.length!==1153*256||report.field_sha256!==ids.field||ports.field_sha256!==ids.field||ports.ports.maxOuter!==192)throw Error("Different original cap discretization");
 const a=.018,b=.2566,step=(b-a)/1152;
 if(M.radial.some((r,j)=>r!==a+step*j)||M.theta.some((t,j)=>t!==Math.PI*j/256))throw Error("Changed original floating grid words");
 const port=inner(c.polar_delta_hex.map(kernel.hex));
 if(M.base!==port[0][0]||edge.edge.r!==b||edge.edge.height.length!==113)throw Error("Different original six-pole or Cauchy height words");
 return {raw,geo,control:c,rim,port,edge:edge.edge,material:M,report,ports:ports.ports,faces:faces.map(z=>z.edge)};
}
function interpolationWeights(x,nodes,der){
 const h=nodes.at(-1)-nodes[0];
 return nodes.map((xi,i)=>{let c=[1];for(let j=0;j<nodes.length;j++)if(j!==i){const b=Array(c.length+1).fill(0);for(let k=0;k<c.length;k++){b[k]+=c[k]*(x-nodes[j])/(xi-nodes[j]);b[k+1]+=c[k]*h/(xi-nodes[j]);}c=b;}
 return c[der]*(der===2?2:1)/h**der;});
}
function seed(data,factor=2){
 const {material:T,port,edge}=data,N=T.theta.length,M=96,lat=kernel.lattice(N),coefficients=[];
 for(let j=0;j<T.radial.length;j++){
  const re=Float64Array.from(T.relative_height.slice(j*N,(j+1)*N)),im=new Float64Array(N);lat.fft(re,im,false);
  coefficients.push(Array.from(re.slice(0,M+1),(v,k)=>v*(k?2:1)/N));
 }
 coefficients[0]=Array.from({length:M+1},(_,k)=>k?(port[0][k]||0):0);
 coefficients[coefficients.length-1]=Array.from({length:M+1},(_,k)=>k?(edge.height[k]||0):edge.height[0]-T.base);
 const rat=common.nested(factor),r=rat.map(([a,b])=>a/b),hr=(T.radial.at(-1)-T.radial[0])/(T.radial.length-1),jets=[];
 for(let i=0;i<r.length;i++){
  const j=Math.min(T.radial.length-7,Math.max(0,Math.floor((r[i]-T.radial[0])/hr)-3)),knots=T.radial.slice(j,j+7),rows=[];
  for(let d=0;d<3;d++){const weights=interpolationWeights(r[i],knots,d);rows.push(Array.from({length:M+1},(_,k)=>weights.reduce((a,w,l)=>a+w*coefficients[j+l][k],0)));}
  jets.push(rows);
 }
 jets[0][0]=coefficients[0].slice();jets[jets.length-1][0]=coefficients.at(-1).slice();
 return {canonical:ids.canonical,control:ids.control,raw:ids.raw,geometry:ids.geometry,shared:ids.shared,
         radial:rat,jets,inner:port,outer:edge,base:T.base,
         initial_guess:{saved_field:ids.field,saved_report:ids.report,source_nr:1152,source_nt:256,
                        interpolation:"7-node degree-six Lagrange seed; no quadrature or collocation claim",factor,cosine_order:M}};
}
function validate(w){
 if(w.canonical!==ids.canonical||w.control!==ids.control||w.raw!==ids.raw||w.geometry!==ids.geometry||w.shared!==ids.shared)throw Error("Changed 5d3a quintic field input");
 const factor=(w.radial.length-1)/313;if(JSON.stringify(w.radial)!==JSON.stringify(common.nested(factor)))throw Error("Different exact physical grid");
 if(!w.jets.every(n=>n.length===3&&n.every(r=>r.length===97&&r.every(Number.isFinite)))||w.jets.length!==w.radial.length)throw Error("Invalid finite trial words");
 for(let k=0;k<=96;k++){
  if(w.jets[0][0][k] !== (k?(w.inner[0][k]||0):0))throw Error("Changed inner Dirichlet word");
  if(w.jets.at(-1)[0][k] !== (k?(w.outer.height[k]||0):w.outer.height[0]-w.base))throw Error("Changed outer Dirichlet word");
 }
}
function returnTrial(w,data,steps=24){
 validate(w);const out=require("./joint_quintic_equation.cjs").collocationTrial({rat:w.radial,jets:w.jets},data.raw,data.geo,kernel,{angles:256,steps});
 const z={...w,jets:out.jets,collocation:{input_jet:hash(words(w.jets.flat(2))),history:out.history,angular_nodes:256,maximum_steps:steps}};validate(z);return z;
}
function boundary(w){
 validate(w);const out={jet:hash(words(w.jets.flat(2))),canonical:w.canonical,base:w.base,radial:w.radial.at(-1),first:w.jets[0],last:w.jets.at(-1),inner:w.inner,outer:w.outer};
 const difference=(row,reference)=>row.map((x,k)=>x-(reference[k]||0));
 out.inner_slope_difference=difference(out.first[1],w.inner[1]);out.outer_slope_difference=difference(out.last[1],w.outer.radial);
 const sizes=row=>({l2:Math.hypot(...row),l1:row.reduce((a,x)=>a+Math.abs(x),0),theta_l1:row.reduce((a,x,k)=>a+Math.abs(2*k*x),0)});
 out.difference_sizes={inner:sizes(out.inner_slope_difference),outer:sizes(out.outer_slope_difference)};return out;
}
function verify(w,data,where){
 validate(w);const g=require("./joint_positive_annulus_guard.cjs"),all=Array.from({length:w.radial.length-1},(_,j)=>j);
 const rows=g.measure(w.jets,w.radial,data.raw,data.geo,kernel.hex,all,1024,128);save(path.join(where,"continuous-rows.json"),rows);
 const spins=g.endTurns(w.jets,w.radial,data.raw,data.geo,kernel.hex,[[0,"0"],[all.length,"0"]]);save(path.join(where,"continuous-spins.json"),spins);
 const gradient=g.closure(rows,w.radial,w.jets).trial_gradient_upper;
 const transfer=require("./joint_radial_development.cjs").integrate(w,rows,spins[0],gradient);
 transfer.target_E_upper=require("./joint_radial_development.cjs").metricUpper(w.radial,data.raw,data.geo);
 transfer.canonical=ids.canonical;transfer.outer_spin=spins[1];transfer.boundary=boundary(w).difference_sizes;
 save(path.join(where,"continuous-spatial.json"),transfer);return transfer;
}
function main(action,paid,outdir,factorWord="2"){
 fs.mkdirSync(outdir,{recursive:true});const data=inputs(paid),file=path.join(outdir,"quintic.json");
 if(action==="seed"){
  const w=saveTrial(file,seed(data,Number(factorWord)));console.log(JSON.stringify({action,factor:Number(factorWord),jet:hash(words(w.jets.flat(2))),boundary:boundary(w).difference_sizes}));return;
 }
 if(action==="return"){
  const w=saveTrial(file,returnTrial(read(file),data)),edge=boundary(w);save(path.join(outdir,"edge.json"),edge);
  console.log(JSON.stringify({action,jet:edge.jet,history:w.collocation.history,boundary:edge.difference_sizes}));return;
 }
 if(action==="edge"){
  const edge=boundary(read(file));save(path.join(outdir,"edge.json"),edge);console.log(JSON.stringify({action,jet:edge.jet,boundary:edge.difference_sizes}));return;
 }
 if(action==="verify"){
  console.log(JSON.stringify(verify(read(file),data,outdir)));return;
 }
 throw Error("Expected seed, return, edge, verify");
}
module.exports={ids,inputs,seed,validate,returnTrial,boundary,verify};
if(require.main===module)main(...process.argv.slice(2));
