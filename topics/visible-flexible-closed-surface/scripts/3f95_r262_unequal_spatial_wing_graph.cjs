"use strict";
// Keep the actual horizontal shear tied to the spatial transverse coordinate.
// The monotone inverse B_x below uses its physical first-coordinate graph.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
function start(nx=9,nt=7,ng=3,dx=.000012) {
 if(ng<3)throw Error("degree-five return requires three Gauss nodes");
 const filename="3f95_r262_unequal_marked_flat_return.cjs";
 const wrapper=fs.readFileSync(path.join(__dirname,filename),"utf8");
 if(crypto.createHash("sha256").update(wrapper).digest("hex")!=="88fd042befcd912b4db1295a3516406c9d0c1b3214404ec94a934ec31f0ea54c")throw Error("different clamped physical shear");
 const needle='const run=Function("require","module","__dirname",current+"\\nreturn start;")(require,{},__dirname);';
 if(wrapper.split(needle).length!==2)throw Error("clamped producer source hook");
 const old=Function("require","module","__dirname",wrapper.replace(needle,'const run=()=>current;')+"\nreturn main;")(require,{},__dirname)(nx,nt,ng,dx);
 const next=old.replace(' function actual(ref,eta){',' '+actualGraph.toString()+'\n function actual(ref,eta){\n  if(eta==="graph")return actualGraph(ref,1);').replace('const modes=[0,1,"half-shear","shear"]','const modes=["shear","graph"]');
 if(next===old||!next.includes('if(eta==="graph")'))throw Error("physical graph source hook");
 return Function("require","module","__dirname",next+"\nreturn start;")(require,{},__dirname)(nx,nt,ng,dx);
}
function actualGraph(ref,power){
  const {a,ap,ms,m2}=ref,k=a*T,ell=-power*a*ap*T*T;
  const rho=Float64Array.from(ms,(v,i)=>Math.sqrt(1+v+ap*ap*m2[i])),rhod=Float64Array.from(ms,(v,i)=>(v+ap*ap*m2[i])/(rho[i]+1));
  let maxClose=0,maxRoot=0;
  const result=timed.map(({t,c,g},time)=>{
   const gen=generators[time],hD=Float64Array.from(gen.slope,v=>(ell*v)**2/(1+Math.hypot(1,ell*v))),base=new Float64Array(intervals.length);
   let end=0;for(let j=0;j<intervals.length;j++){base[j]=end;const e=intervals[j];for(let i=0;i<ng;i++)end+=W*e.h*ws[i]*hD[e.n[i]];}
   const ey=(items.reduce((s,v,i)=>s+W*v.w*rhod[i],0)-end)/(W*k*k);
   const gl=[0,1].map(()=>[0,0]),mass=[0,0];
   for(let i=0;i<NN;i++){const it=items[i],w=it.w*rho[i];mass[it.k]+=w*it.bump;for(let r=0;r<2;r++)gl[it.k][r]+=w*g[r][i];}
   const adj=gl.map((row,j)=>row.map(v=>((j?1:-1)*3*c/194-v)/mass[j])),sc=Math.abs(k*c)<1e-10?1:Math.sin(k*c)/(k*c);
   const l=Float64Array.from(items,(v,i)=>sc*(g[0][i]+adj[v.k][0]*v.bump)),dl=Float64Array.from(items,(v,i)=>sc*(g[1][i]+adj[v.k][1]*v.bump)-l[i]);
   let lo=0,hi=1,tau=.5,gap=0;
   for(let j=0;j<48;j++){let e=0,d=0;for(let i=0;i<NN;i++){const v=l[i]+tau*dl[i],co=Math.sqrt(1-(k*v)**2),w=items[i].w*rho[i];e+=w*v*v/(1+co);d+=w*v*dl[i]/co;}
    gap=e-ey;if(Math.abs(gap)<2e-14)break;if(gap<0)lo=tau;else hi=tau;const trial=tau-gap/d;tau=trial>lo&&trial<hi?trial:(lo+hi)/2;}
   if(Math.abs(gap)>2e-11)throw Error("physical graph horizontal root");
   maxRoot=Math.max(maxRoot,Math.abs(gap));
   function value(y){
    let lo=0,hi=edges.length-1;while(hi-lo>1){const m=(hi+lo)>>1;if(W*edges[m]>y)hi=m;else lo=m;}const e=intervals[lo],s=Math.max(0,Math.min(1,(y/W-edges[lo])/e.h));let P=gen.primitive[e.l],S=0,B=base[lo];
    for(let j=0;j<ng;j++){const H=W*e.h*ip(j,s);P+=H*gen.slope[e.n[j]];B+=H*hD[e.n[j]];let L=1;for(let i=0;i<ng;i++)if(i!==j)L*=(s-gauss[i])/(gauss[j]-gauss[i]);S+=L*gen.slope[e.n[j]];}
    if(s===0||s===1)S=gen.slope[s===0?e.l:e.r];return [P,S,B];
   }
   let C=0,Z=0;const out=Array(NG);
   function keep(i){const j=mapIndex[i];if(j<0)return;
    const y=W*items[i].y,tot=y+C;let v=tot;for(let n=0;n<4;n++)v=tot-value(v)[2];
    const [P,S,B]=value(v),delta=ell*S,w=k*(l[i]+tau*dl[i]),vy=rho[i]*Math.sqrt(1-w*w)/Math.hypot(1,delta);
    out[j]=[ell*P,C-B,Z,delta*vy,vy,rho[i]*w];
   }
   keep(0);
   for(const it of intervals){for(let j=0;j<ng;j++){const i=it.n[j],w=W*it.h*ws[j],v=k*(l[i]+tau*dl[i]);C+=w*(rhod[i]-rho[i]*v*v/(1+Math.sqrt(1-v*v)));Z+=w*rho[i]*v;}keep(it.r);}
   maxClose=Math.max(maxClose,Math.abs(C-end),Math.abs(Z));return out;
  });return {result,maxClose,maxRoot};
 }
if(require.main===module)console.log(JSON.stringify(start(...process.argv.slice(2).map(Number))));
module.exports={start};
