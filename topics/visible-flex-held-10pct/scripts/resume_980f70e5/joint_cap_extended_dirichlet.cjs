/* Install the literal shared Cartesian curve and solve its original annular height problem. */
"use strict";
const {hex,solve}=require("./raw100_inward_height.cjs");
const {dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
const {inner}=require("./keep_extended_taylor_port.cjs");
const {changedPlanar,changedRaw}=require("./joint_cap_raw_dirichlet.cjs");
function canonical(raw){
 return [raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
}
function install(initial,control,signed){
 let raw={...initial},cases=control.planar_order;
 if(cases==="signed-final-source-words"){
   if(!signed||signed.canonical_sha256!==control.complete_cartesian_words_sha256||signed.base_raw!==control.base_raw)throw Error("Wrong common-rim packet");
   for(const [name,field] of Object.entries(signed.words)){
     if(!["x_odd_cos_hex","y_odd_sin_hex","z_even_cos_hex"].includes(name))throw Error("Unexpected coordinate field");
     raw[name]=initial[name].slice();const k=name==="z_even_cos_hex"?raw.even:raw.odd;
     for(const [m,w] of Object.entries(field)){const i=k.indexOf(Number(m));if(i<0)throw Error("Absent mode");raw[name][i]=w;}
   }
 } else {
   if(cases!==undefined&&cases!=="ascending-mode-successive-binary64-add")throw Error("Unknown update convention");
   let prev=0;
   for(const [m,h] of control.planar_delta_hex||[]){
     if(m<=prev)throw Error("Non-monotone Fourier updates");
     raw=changedPlanar(raw,[[m,hex(h)]],hex);prev=m;
   }
   raw=changedRaw(raw,control.z_delta_hex.map(([k,h])=>[k,hex(h)]),hex);
   for(const [field,terms] of [["x_odd_cos_hex",control.x_final_hex||[]],["y_odd_sin_hex",control.y_final_hex||[]],["z_even_cos_hex",control.z_final_hex]]){
     const ks=field==="z_even_cos_hex"?raw.even:raw.odd;
     for(const [m,w]of terms)if(raw[field][ks.indexOf(m)]!==w)throw Error("Wrong final Cartesian word "+field+" "+m);
   }
 }
 return raw;
}
function polarTangents(inner,state){
 const scales=[2e-5,5e-5,5e-5,5e-5,5e-5,1e-8],h=.0625;
 const diff=(high,low)=>high.map((value,k)=>(value-low[k])/(2*h));
 return scales.map((s,j)=>{
   const lo=state.slice(),hi=state.slice();lo[j]-=h*s;hi[j]+=h*s;
   const b=inner(lo),t=inner(hi);
   return {label:["lambda","P2","P3","P4","P5","height"][j],inner_height:diff(t[0],b[0]),inner_radial:diff(t[1],b[1]),outer_height:[0],outer_radial:[0]};
 });
}
function compute(raw,geo,control,options={}){
 const steps=control.polar_delta_hex.map(hex),kernel=inner(steps,true),core=inner(steps);
 if(!kernel.pass)throw Error("Actual marked inner metric did not pass its bound");
 const cache=new Map(),records=[];
 for(const level of control.levels){
   const [nr,nt,modes,maxOuter,step]=level,key=[modes,maxOuter,step].join(",");
   if(!cache.has(key))cache.set(key,solve(raw,geo,{nodes:1024,modes,step,stop:.2566,orders:Math.max(128,maxOuter)}).records.at(-1));
   const edge=cache.get(key);
   const opts={nr,nt,maxOuter};
   if(options.field)opts.field=true;
   if(options.polar)opts.variations=polarTangents(inner,steps);
   const v=dirichlet(raw,geo,core,edge,opts);
   const rms=Math.hypot(...v.inner.signed.map((x,j)=>x*(j?Math.SQRT1_2:1)),...v.outer.signed.map((x,j)=>x*(j?Math.SQRT1_2:1)));
   records.push({level,physical:v,two_end_rms:rms,outer_height:edge.height,outer_slope:edge.radial});
 }
 return {kernel,records};
}
if(require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),[curve,geometry,params,out,...flags]=process.argv.slice(2);
 const read=p=>JSON.parse(fs.readFileSync(p)),hash=s=>crypto.createHash("sha256").update(s).digest("hex"),sha=p=>hash(fs.readFileSync(p)),c=read(params);
 if(sha(curve)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(curve)!==c.base_raw||sha(geometry)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("Wrong original curve or metric");
 let signed;
 if(c.shared_definition){const p=path.resolve(path.dirname(params),c.shared_definition.file);if(sha(p)!==c.shared_definition.sha256)throw Error("Wrong shared definition bytes");signed=read(p);}
 const raw=install(read(curve),c,signed),id=hash(JSON.stringify(canonical(raw))+"\n");
 if(c.complete_cartesian_words_sha256!==undefined&&id!==c.complete_cartesian_words_sha256)throw Error("Whole physical rim identity mismatch");
 if(flags.some(t=>!["--field","--polar"].includes(t)))throw Error("Unknown output option");
 const doc=compute(raw,read(geometry),c,{field:flags.includes("--field"),polar:flags.includes("--polar")});
 Object.assign(doc,{source:sha(__filename),controls:sha(params),geometry:sha(geometry),canonical_curve:id,
                    algorithms:Object.fromEntries(["raw100_inward_height.cjs","keep_positive_cap_dirichlet.cjs","keep_extended_taylor_port.cjs","joint_cap_raw_dirichlet.cjs"].map(n=>[n,sha(require.resolve("./"+n))]))});
 fs.writeFileSync(out,JSON.stringify(doc)+"\n");
}
module.exports={install,canonical,compute,polarTangents};
