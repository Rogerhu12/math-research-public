/* Expose the already solved linear field to an observer; no original equation or arithmetic is replaced. */
"use strict";
const fs=require("node:fs"),crypto=require("node:crypto");
let lifted;
function originalWithValues(){
 if(lifted)return lifted;
 const source=fs.readFileSync(require.resolve("./keep_positive_cap_dirichlet.cjs"),"utf8");
 if(crypto.createHash("sha256").update(source).digest("hex")!=="672ec345422b7e0d97adc9544f148b17c32486239ed45b81ebfc74fc11d19690")throw Error("Changed original cap linear solver");
 const marker='options.observeVariation({base:J.jets.der,radial:d,radii:r,nr,nt,metric,label:rhs.label})';
 if(source.split(marker).length!==2)throw Error("Missing unique original variation observer");
 const code=source.replace(marker,'options.observeVariation({base:J.jets.der,radial:d,radii:r,nr,nt,metric,label:rhs.label,base_value:z,value:set,base_shift:rhs.inner_height[0]||0})');
 lifted=new Function("require","module",code+"\nreturn dirichlet;")(require,{});return lifted;
}
function observe({base_value,value,base_shift,radii:r,nr,nt,metric}){
 function weights(j,d){const st=Math.max(0,Math.min(nr-4,j-2)),u=r.slice(st,st+5),x=r[j];return [st,u.map((a,k)=>{let c=[1];
  for(let m=0;m<5;m++)if(k!==m){const den=a-u[m],next=Array(c.length+1).fill(0);for(let h=0;h<c.length;h++){next[h]+=c[h]*(x-u[m])/den;next[h+1]+=c[h]/den;}c=next;}
  return c[d]*(d===2?2:1);
 })];}
 const axis=[0,0],base_axis=[0,0],second={},base_second={};
 for(let j=0;j<=nr;j++){
  const [st,w]=weights(j,1),E=metric[j][0],weight=j===0||j===nr?1:j%2?4:2;
  for(let k=0;k<2;k++){
   const slope=w.reduce((a,v,h)=>a+v*base_value[(st+h)*nt+k*nt/2],0),ds=w.reduce((a,v,h)=>a+v*(value[(st+h)*nt+k*nt/2]-base_shift),0),d=E-1-slope*slope;
   base_axis[k]+=weight*d/(1+Math.sqrt(1+d));axis[k]-=weight*slope*ds/Math.sqrt(1+d);
  }
  if(j===0||j===nr){
   const [start,q]=weights(j,2),b=Array.from({length:nt},(_,k)=>q.reduce((a,v,h)=>a+v*base_value[(start+h)*nt+k],0)),v=Array.from({length:nt},(_,k)=>q.reduce((a,t,h)=>a+t*(value[(start+h)*nt+k]-base_shift),0));
   for(const [target,values]of [[second,v],[base_second,b]])target[j?"outer":"inner"]=Array.from({length:nt/2},(_,k)=>values.reduce((a,x,l)=>a+x*Math.cos(2*k*l*Math.PI/nt),0)*(k?2:1)/nt);
  }
 }
 return {axis:axis.map(x=>x*(r[nr]-r[0])/(3*nr)),second,base:{axis:base_axis.map(x=>x*(r[nr]-r[0])/(3*nr)),second:base_second}};
}
module.exports={originalWithValues,observe};
