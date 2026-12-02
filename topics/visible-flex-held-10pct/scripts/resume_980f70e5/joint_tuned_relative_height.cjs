"use strict";
const fs=require("node:fs"),rawKernel=require("./raw100_inward_height.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const common=require("./joint_common_positive_annulus.cjs"),cbb=require("./joint_cbb_positive_annulus.cjs"),later=require("./joint_988d_positive_annulus.cjs");
const g=require("./joint_positive_annulus_guard.cjs"),comp=require("./joint_positive_ports.cjs"),eq=require("./joint_quintic_equation.cjs");
const cases={
 cbb:{ids:cbb.ids,initial:"05a9041b59e652f3d6cc4cb079ba45736d91f786bfda30005c6fe8502e0131c4",steps:20,physical_mean_increments:[-1.7381957442057164e-9,3.1657223002026037e-13]},
 "988d":{ids:later.ids,initial:"d73591152cb7d32f6d80f84b0a6c71625689e4d3f30bcae2376f71b07be014a9",steps:18,physical_mean_increments:[-4.199151577721339e-11]}
};
function bisectTrial(v){
 const j=v.jets,r=v.rat,J=[],rr=[];
 for(let i=0;i<j.length-1;i++){
  const l=r[i][0]/r[i][1],h=r[i+1][0]/r[i+1][1]-l,L=j[i],H=j[i+1],mid=L.map(row=>Array(row.length).fill(0));
  for(let k=0;k<L[0].length;k++){
   const a=L[0][k],b=h*L[1][k],c=h*h*L[2][k]/2,D=(H[0][k]-a)-b-c,V=h*H[1][k]-b-2*c,A=h*h*H[2][k]-2*c;
   const d=10*D-4*V+A/2,e=-15*D+7*V-A,f=6*D-3*V+A/2,t=.5;
   mid[0][k]=a+t*(b+t*(c+t*(d+t*(e+t*f))));mid[1][k]=(b+t*(2*c+t*(3*d+t*(4*e+5*t*f))))/h;mid[2][k]=(2*c+t*(6*d+t*(12*e+20*t*f)))/(h*h);
  }J.push(L,mid);
 }
 J.push(j.at(-1));
 const cuts=[18000,30000,45000,50000,65000,70000,100000,120000,150000,160000,200000,220000,240000,250000,256600];
 const factor=2*(r.length-1)/313;for(let i=1;i<cuts.length;i++){const diff=cuts[i]-cuts[i-1],n=factor*Math.ceil(diff/775);for(let k=0;k<n;k++)rr.push([n*cuts[i-1]+k*diff,n*1000000]);}rr.push([1283,5000]);
 for(let i=0;i<r.length;i++)if(r[i][0]/r[i][1]!==rr[2*i][0]/rr[2*i][1])throw Error('Changed material knot');
 return {...v,jets:J,rat:rr};
}
function shiftTrial(v,dz){
 const a=v.rat[0][0]/v.rat[0][1],b=v.rat.at(-1)[0]/v.rat.at(-1)[1],den=Math.log(b/a);
 const J=v.jets.map((n,i)=>{const r=v.rat[i][0]/v.rat[i][1],u=n.map(x=>x.slice());
 u[0][0]+=dz*Math.log(b/r)/den;u[1][0]-=dz/(r*den);u[2][0]+=dz/(r*r*den);return u;});J[0][0][0]=v.jets[0][0][0]+dz;J.at(-1)[0][0]=v.jets.at(-1)[0][0];return {...v,jets:J};
}

function generate(w,raw,geo,choice){
 const c=cases[choice];if(!c||w.canonical!==c.ids.canonical||hash(words(w.jets.flat(2)))!==c.initial)throw Error("Different 313-cell field");
 const coarse={...w,rat:w.radial},fine=bisectTrial(coarse),old=eq.collocationTrial(fine,raw,geo,rawKernel,{angles:256,steps:22});
 fine.jets=old.jets;let field=fine;const history=[old.history];
 for(const dz of c.physical_mean_increments){
   field=shiftTrial(field,dz);const ret=eq.collocationTrial(field,raw,geo,rawKernel,{angles:256,steps:c.steps});field.jets=ret.jets;history.push(ret.history);
 }
 return {...w,radial:field.rat,jets:field.jets,relative_height:{physical_mean_increments:c.physical_mean_increments,history}};
}
function verify(w,raw,geo,choice){
 const c=cases[choice],id=c.ids,rat=w.radial,j=w.jets;
 if(w.raw!==id.raw||w.geometry!==id.geo||w.canonical!==id.canonical||w.control!==id.ctrl||JSON.stringify(rat)!==JSON.stringify(common.nested(2)))throw Error("Different material and grid");
 if(hash(words(w.inner.flat()))!==id.inner||hash(words([...w.outer.height,...w.outer.radial]))!==id.outer)throw Error("Different defining ports");
 if(j.length!==627||!j.every(n=>n.length===3&&n.every(r=>r.length===97&&r.every(Number.isFinite))))throw Error("Quintic shape");
 const mean=c.physical_mean_increments.reduce((a,x)=>a+x,0);
 if(j[0][0][0]!==mean||j[626][0][0]!==w.outer.height[0]-w.base)throw Error("Relative mean");
 for(let k=1;k<=96;k++)if(j[0][0][k]!==(w.inner[0][k]||0)||j[626][0][k]!==w.outer.height[k])throw Error("Nonconstant trace");
 const rows=g.measure(j,rat,raw,geo,rawKernel.hex,Array.from({length:626},(_,i)=>i));
 const Jmin=comp.estimate(w,raw,geo,rows).minimum_J,turn=g.endTurns(j,rat,raw,geo,rawKernel.hex,[[0,".000000000001"],[0,"-.000000000001"]]);
 if(turn[0].lo<=0||turn[1].hi>=0||Jmin<=0)throw Error("Signed inner comparisons");
 const positive=comp.general(rows,rat,".000000000001",".00000000000001"),negative=comp.general(rows,rat,"-.000000001",".00000000000001");
 if(-negative.area[1]<=positive.area[1]+4e-13)throw Error("Interior contact ordering");
 return {ids:id,relative_mean:mean,jet_sha256:hash(words(j.flat(2))),continuous_row_sha256:hash(words(rows.flat())),maximum_EF:Math.max(...rows.map(r=>r[1])),minimum_J:Jmin,turn,positive,negative,smoothed_area_tolerance:1e-13,physical_outer_minus_port_cosines:j.at(-1)[1].map((z,k)=>({frequency:2*k,central:z-w.outer.radial[k],uncertainty:(k?4/3.14159:1)*positive.final[1]+1e-20})),physical_slope_ranges:[cbb.slopeRange(j[0][1],w.inner[1],g),cbb.slopeRange(j[626][1],w.outer.radial,g)]};
}
module.exports={cases,generate,verify,bisectTrial};
if(require.main===module){
 const [action,choice,base,geometry,input,out]=process.argv.slice(2),c=cases[choice];
 const read=(p,id)=>{const b=fs.readFileSync(p);if(id&&hash(b)!==id)throw Error("Physical input "+p);return JSON.parse(b);};
 const raw=read(base,c.ids.raw),geo=read(geometry,c.ids.geo),w=read(input);
 const z=action==="generate"?generate(w,raw,geo,choice):action==="verify"?verify(w,raw,geo,choice):null;
 if(!z)throw Error("Expected generate or verify");fs.writeFileSync(out,JSON.stringify(z)+"\n");
}
