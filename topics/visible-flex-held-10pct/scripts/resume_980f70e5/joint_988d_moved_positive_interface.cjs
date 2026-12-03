"use strict";
const fs=require("node:fs"),kern=require("./raw100_inward_height.cjs"),{install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),{inner}=require("./keep_extended_taylor_port.cjs"),{dirichlet}=require("./keep_positive_cap_dirichlet.cjs"),{produce,hash,words}=require("./joint_positive_height.cjs"),{ids}=require("./joint_988d_positive_annulus.cjs"),{collocationTrial}=require("./joint_quintic_equation.cjs");
const edgeId="c93fea49271349a1d045ce869560d539acbdb4fe48441948a35f956005fc3267",cuts=[18000,30000,45000,50000,65000,70000,100000,120000,150000,160000,200000,220000,240000,250000,256600,265000];
function prepare(raw,geo,ctrl,signed,factor,external){
 const target=install(raw,ctrl,signed);if(hash(Buffer.from(JSON.stringify(canonical(target))+"\n"))!==ids.canonical)throw Error("Changed physical rim");
 const port=inner(ctrl.polar_delta_hex.map(kern.hex)),right=external||kern.solve(target,geo,{nodes:1024,modes:224,step:.000035,stop:.265,orders:256}).records.at(-1);
 if(![1,2,4].includes(factor)||right.r!==.265||right.height.length!==129||hash(words([...right.height,...right.radial]))!==edgeId||hash(words(port.flat()))!==ids.inner)throw Error("Material traces");
 const rat=[];for(let i=1;i<cuts.length;i++){const d=cuts[i]-cuts[i-1],n=factor*Math.ceil(d/775);for(let j=0;j<n;j++)rat.push([n*cuts[i-1]+j*d,n*1000000]);}rat.push([53,200]);const r=rat.map(([a,b])=>a/b),nt=512;
 const physical=dirichlet(target,geo,port,right,{radii:r,nr:r.length-1,nt,maxOuter:256,field:true}),T=physical.material;
 const jets=produce({nt,r,field:T.relative_height,base:T.base},port,right,kern.lattice,128);delete physical.material;
 return {canonical:ids.canonical,input:ids,rat,base:T.base,jets,port,right,physical};
}
function solveMean(w,raw,geo,dz){
 const a=w.rat[0][0]/w.rat[0][1],b=w.rat.at(-1)[0]/w.rat.at(-1)[1],den=Math.log(b/a),J=w.jets.map((n,i)=>{const r=w.rat[i][0]/w.rat[i][1],u=n.map(a=>a.slice());u[0][0]+=dz*Math.log(b/r)/den;u[1][0]-=dz/(r*den);u[2][0]+=dz/(r*r*den);return u;});
 J[0][0][0]=w.jets[0][0][0]+dz;J.at(-1)[0][0]=w.jets.at(-1)[0][0];const next=collocationTrial({jets:J,rat:w.rat},raw,geo,kern,{angles:512,steps:24});
 return {...w,jets:next.jets,history:next.history,mean_increment:dz};
}
module.exports={prepare,solveMean,edgeId};
if(require.main===module){const [action,r,g,c,s,input,out,last]=process.argv.slice(2),read=(p,h)=>{const b=fs.readFileSync(p);if(h&&hash(b)!==h)throw Error("Input "+p);return JSON.parse(b);},raw=read(r,ids.raw),geo=read(g,ids.geo),ctrl=read(c,ids.ctrl),signed=read(s,ids.signed);let ret;
 if(action==="prepare")ret=prepare(raw,geo,ctrl,signed,Number(input),last?read(last):null);
 else if(action==="mean")ret=solveMean(read(input),raw,geo,Number(last));
 else throw Error("Expected prepare or mean");
 fs.writeFileSync(out,JSON.stringify(ret)+"\n");
}
