/* Original 626-cell, 97-mode cap response at its own saved continuous-field point. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),zlib=require("node:zlib");
const {hex,radial}=require("./raw100_inward_height.cjs"),{install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const {prepare}=require("./common_cap_quintic_tangent.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function save(p,q){fs.mkdirSync(path.dirname(p),{recursive:true});const text=encode(q),data=p.endsWith(".gz")?zlib.gzipSync(text):text;for(;;){try{fs.writeFileSync(p+".tmp",data);fs.renameSync(p+".tmp",p);return;}catch(e){if(e.code!=="ENOSPC")throw e;try{fs.unlinkSync(p+".tmp");}catch{}console.log(JSON.stringify({waiting_for_disk:true,file:path.basename(p)}));Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,5000);}}}
function quadrature(n){const nodes=[],weights=[];for(let j=1;j<=n;j++){let x=Math.cos(Math.PI*(j-.25)/(n+.5)),dp=0;for(let it=0;it<16;it++){let a=1,b=x;for(let k=2;k<=n;k++){const c=((2*k-1)*x*b-(k-1)*a)/k;a=b;b=c;}dp=n*(x*b-a)/(x*x-1);const d=b/dp;x-=d;if(Math.abs(d)<2e-16)break;}nodes.push((1+x)/2);weights.push(1/((1-x*x)*dp*dp));}return {nodes,weights};}
function axisObserver(w,raw,geo,order=16){
 const r=w.radial.map(([a,b])=>a/b),co=geo.coefficients_hex.map(hex),R=hex(raw.R_hex),W=hex(raw.W_hex),{nodes,weights}=quadrature(order),base=w.jets.map(n=>n.map(row=>[row.reduce((a,x)=>a+x,0),row.reduce((a,x,k)=>a+(k%2?-x:x),0)]));
 function slope(a,b,h,x,k){const z=a[0][k],s=h*a[1][k],A=h*h*a[2][k]/2,D=b[0][k]-z-s-A,V=h*b[1][k]-s-2*A,Q=h*h*b[2][k]-2*A,c=10*D-4*V+Q/2,d=-15*D+7*V-Q,e=6*D-3*V+Q/2;return (s+x*(2*A+x*(3*c+x*(4*d+5*x*e))))/h;}
 const records=[],axis=[0,0];for(let i=0;i+1<r.length;i++){const h=r[i+1]-r[i];for(let j=0;j<nodes.length;j++){const x=nodes[j],weight=h*weights[j],E=radial(r[i]+h*x,R,W,co)[0],s=[0,1].map(k=>slope(base[i],base[i+1],h,x,k));for(let k=0;k<2;k++){const d=E-1-s[k]*s[k];axis[k]+=weight*d/(1+Math.sqrt(1+d));}records.push({i,h,x,weight,E,s});}}
 function direction(jets){const v=jets.map(n=>n.map(row=>[row.reduce((a,x)=>a+x,0),row.reduce((a,x,k)=>a+(k%2?-x:x),0)])),out=[0,0];for(const p of records)for(let k=0;k<2;k++){const ds=slope(v[p.i],v[p.i+1],p.h,p.x,k),d=p.E-1-p.s[k]*p.s[k];out[k]-=p.weight*p.s[k]*ds/Math.sqrt(1+d);}return out;}
 return {axis,direction,order};
}
function run(rawPath,geoPath,controlPath,quinticPath,responsePath,out,indices=null,jetCache=null){
 const c=read(controlPath),shared=path.resolve(path.dirname(controlPath),c.shared_definition.file),raw=install(read(rawPath),c,read(shared)),geo=read(geoPath),w=read(quinticPath),base=read(responsePath),curve=hash(encode(canonical(raw)));
 if(curve!==c.complete_cartesian_words_sha256||curve!==w.canonical||curve!==base.identity.canonical_curve||sha(controlPath)!==w.control||sha(controlPath)!==base.identity.controls||sha(shared)!==w.shared||sha(shared)!==c.shared_definition.sha256||sha(rawPath)!==w.raw||sha(rawPath)!==c.base_raw||sha(geoPath)!==w.geometry)throw Error("Different original quintic response point");
 const model=prepare({rat:w.radial,jets:w.jets},raw,geo,{angles:256}),last=w.collocation.history.at(-1);
 if(model.base_residual!==last[0]||model.minimum_B!==last[1])throw Error("Paid original quintic residual changed");
 const identity={canonical:curve,control:sha(controlPath),quintic:sha(quinticPath),stored_jet:hash(words(w.jets.flat(2))),cauchy_response:sha(responsePath),original_equation:sha(require.resolve("./joint_quintic_equation.cjs")),jacobian_source:sha(require.resolve("./common_cap_quintic_tangent.cjs")),driver:sha(__filename),angles:256,modes:96,cells:626,linear_tolerance:2e-12,base_residual:model.base_residual,minimum_B:model.minimum_B};
 const ax=axisObserver(w,raw,geo,16),ax8=axisObserver(w,raw,geo,8),selected=indices||Array.from({length:base.variations.length},(_,j)=>j);save(path.join(out,"identity.json"),identity);console.log(JSON.stringify({stage:"original_quintic_primal",...identity,axis_quadrature_difference:ax.axis.map((x,k)=>x-ax8.axis[k])}));
 const results=[];
 for(const j of selected){
  const rhs=base.variations[j],key={identity,column:j,rhs},file=path.join(out,"column-"+j+".json");
  if(fs.existsSync(file)){const saved=read(file);if(encode(saved.key)!==encode(key))throw Error("Changed saved full quintic column");if(saved.value.relative_linear_residual<1e-8&&saved.value.max_linear_residual<1e-11){results.push(saved.value);continue;}}
  const derivativeCheck=[0,17,53].includes(j)?model.centeredCheck(model.boundary(rhs.inner_height,rhs.outer_height),4096):null;if(derivativeCheck&&!(derivativeCheck.relative<1e-5))throw Error("Original full collocation derivative check: "+JSON.stringify(derivativeCheck));
  const solved=model.solve(rhs.inner_height,rhs.outer_height,{tolerance:identity.linear_tolerance,cycles:4,onIteration:q=>{if(q.iteration===1||q.iteration%5===0)console.log(JSON.stringify({stage:"full_quintic_gmres",column:j,...q}));}});
  const first=solved.jets[0],last=solved.jets.at(-1),difference=(a,b)=>a.map((x,k)=>x-(b[k]||0)),value={column:j,label:rhs.label,derivative_check:derivativeCheck,relative_linear_residual:solved.relative,max_linear_residual:solved.max_projected_linear_residual,full_angular_linear_residual:solved.full_angular_linear_residual,history:solved.history,inner:{signed:difference(first[1],rhs.inner_radial)},outer:{signed:difference(last[1],rhs.outer_radial)},observation:{axis:ax.direction(solved.jets),second:{inner:first[2],outer:last[2]}},first,last,base_shift:solved.base_shift};
  const packet={key,jets:solved.jets,base_shift:solved.base_shift};value.jet_packet_sha256=hash(encode(packet));save(path.join(jetCache||out,"jets-"+j+".json.gz"),packet);save(file,{key,value});results.push(value);
  console.log(JSON.stringify({stage:"full_quintic_column",column:j,relative:solved.relative,projected:solved.max_projected_linear_residual,full_angular:solved.full_angular_linear_residual,derivative_check:derivativeCheck}));
  if(!(solved.relative<1e-8&&solved.max_projected_linear_residual<1e-11))throw Error("Unresolved original full quintic linear column");
  if(typeof globalThis.gc==="function")globalThis.gc();
 }
 const edge=require("./common_cap_quintic_trial.cjs").boundary(w),actual={inner:{signed:edge.inner_slope_difference},outer:{signed:edge.outer_slope_difference}},definitions=selected.map(j=>j<base.polar_units.length?{column:j,label:base.variations[j].label,type:"polar",index:j,unit:base.polar_units[j]}:{column:j,label:base.variations[j].label,type:"shape",raw_column:base.columns[j-base.polar_units.length],unit:base.units[j-base.polar_units.length]});
 const result={identity,columns:selected,definitions,actual,variations:results,axis_baseline_extra:ax.axis,axis_quadrature_difference:ax.axis.map((x,k)=>x-ax8.axis[k]),scope:"Every node and both original radial Gauss points, full angular coefficients; angular means only precondition the true Jacobian."};save(path.join(out,"response.json"),result);return result;
}
if(require.main===module){const [raw,geo,control,w,response,out,which,jetCache]=process.argv.slice(2);run(raw,geo,control,w,response,out,which&&which!=="all"?which.split(",").map(Number):null,jetCache||null);}
module.exports={axisObserver,run};
