"use strict";
/* Recompare one frozen physical curve at every tested integration setting and on two overlapping material annuli. */
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const rawSystem=require("./raw100_inward_height.cjs"),{dirichlet}=require("./keep_positive_cap_dirichlet.cjs"),{inner}=require("./keep_extended_taylor_port.cjs");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),{initial}=require("./shared_rim_fixed_initial.cjs");
const hash=t=>crypto.createHash("sha256").update(t).digest("hex"),sha=p=>hash(fs.readFileSync(p)),read=p=>JSON.parse(fs.readFileSync(p));
function fixedIntegrator(){
 const p=require.resolve("./raw100_inward_height.cjs");if(sha(p)!=="e87bf1136434e4699a18a1f4cdc4fac9e4d3bc2bd61fc63ed61c0e3500ed0e85")throw Error("Original RK source changed");
 const s=fs.readFileSync(p,"utf8"),a=s.indexOf("const co=geo.coefficients_hex"),b=s.indexOf("const qangle=",a);
 if(a<0||b<=a)throw Error("Missing original Frenet initialization");
 const body=s.slice(0,a)+"const co=geo.coefficients_hex.map(hex),lat=lattice(N),{c,speed,y,mu}=initial(raw,N,options.initialBits),arr=()=>new Float64Array(N);\n  "+s.slice(b);
 return new Function("initial",body+"\nreturn solve;")(initial);
}
function knots(stop,step){
 const breaks=[.018,.030,.045,.050,.065,.070,.100,.120,.150,.160,.200,.220,.240,.250,.2566,.260,.265].filter(r=>r<=stop),r=[breaks[0]];
 for(let j=1;j<breaks.length;j++){const a=breaks[j-1],b=breaks[j],n=Math.ceil((b-a)/step);for(let k=1;k<=n;k++)r.push(k===n?b:a+(b-a)*k/n);}return r;
}
function trace(field,r){
 const rr=field.radial,j=rr.reduce((q,z,k)=>Math.abs(rr[q]-r)<Math.abs(z-r)?q:k,0),p=Math.max(0,Math.min(rr.length-5,j-2)),x=rr.slice(p,p+5);
 const weights=x.map((u,k)=>x.reduce((s,v,m)=>{if(k===m)return s;let a=1/(u-v);for(let t=0;t<5;t++)if(t!==k&&t!==m)a*=(rr[j]-x[t])/(u-x[t]);return s+a;},0));
 const n=field.theta.length,z=field.relative_height;return {r:rr[j],height:Array.from({length:n},(_,k)=>z[j*n+k]),radial:Array.from({length:n},(_,k)=>weights.reduce((s,v,t)=>s+v*z[(p+t)*n+k],0))};
}
function compare(curve,geo,scales,{integration=true,overlap=true}={}){
 const common={nodes:1024,modes:224,step:.000035,stop:.2566,orders:224},settings=[[1024,224,.000035,0],[1024,224,.0000175,0],[2048,224,.000035,0],[1024,256,.000035,0],[2048,256,.0000175,0],[1024,224,.000035,112],[1024,224,.000035,160]];
 const data={},grids={},physical=inner(scales),fixed=fixedIntegrator();
 if(integration)for(const [nodes,modes,step,initialBits] of settings){const fn=initialBits?fixed:rawSystem.solve,ret=fn(curve,geo,{...common,nodes,modes,step,initialBits});data[[nodes,modes,step,initialBits].join(",")]=ret;}
 if(overlap){
   const records=rawSystem.solve(curve,geo,{...common,orders:192}).records;
   for(const b of [.2566,.265]){
     const r=knots(b,.0003875),edge=records.find(v=>v.r===b),v=dirichlet(curve,geo,physical,edge,{nr:r.length-1,nt:256,radii:r,field:true,maxOuter:192}),field=v.material;delete v.material;
     const radii=[.18,.24,.25,.2566,.260,.265].filter(t=>t<=b);
     grids[b]={physical:v,common_traces:radii.map(t=>trace(field,t)),rms:Math.hypot(...v.inner.signed.map((x,i)=>x*(i?Math.SQRT1_2:1)),...v.outer.signed.map((x,i)=>x*(i?Math.SQRT1_2:1)))};
   }
 }
 return {integrations:data,matched_grids:grids};
}
if(require.main===module){
 const [r,g,p,o,part="both"]=process.argv.slice(2);if(!["both","integration","overlap"].includes(part))throw Error("Unknown diagnostic");
 const c=read(p);if(sha(r)!==c.base_raw||sha(r)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(g)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5")throw Error("Wrong original physical inputs");
 const signed=path.resolve(path.dirname(p),c.shared_definition.file);if(sha(signed)!==c.shared_definition.sha256)throw Error("Wrong changed Cartesian words");
 const curve=install(read(r),c,read(signed)),id=hash(JSON.stringify(canonical(curve))+"\n");if(id!==c.complete_cartesian_words_sha256)throw Error("Wrong canonical curve");
 const data=compare(curve,read(g),c.polar_delta_hex.map(rawSystem.hex),{integration:part!=="overlap",overlap:part!=="integration"});
 Object.assign(data,{canonical_curve:id,controls:sha(p),source:sha(__filename),fixed_initial:sha(require.resolve("./shared_rim_fixed_initial.cjs"))});
 fs.writeFileSync(o,JSON.stringify(data)+"\n");
}
module.exports={fixedIntegrator,knots,trace,compare};
