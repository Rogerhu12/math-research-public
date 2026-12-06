"use strict";
const {solveBvp}=require("./larger_block_lobatto.js");
for(const L of [20,80]){
 const errors=[];
 for(const N of [40,80,160]){
  const x=Array.from({length:N+1},(_,i)=>i/N), cfg={field:(x,y,p)=>[L*y[0]],fieldJac:()=>[[L]],paramJac:()=>[[0]],left:(y,p)=>[y[0]-p[0]],right:y=>[y[0]-1]};
  const z=solveBvp(cfg,x,x.map(t=>[Math.exp(L*(t-1))]),[.001],{tolerance:1e-10});
  const error=Math.max(...z.Y.map((y,i)=>Math.abs(y[0]-Math.exp(L*(x[i]-1)))));errors.push(error);
  console.log(JSON.stringify({kind:"exponential-boundary",L,N,error,p:z.p[0],scaledDefect:z.score.max}));
  if(!(z.score.max<1e-10))throw Error("boundary solve did not converge");
 }
 if(!(errors[0]/errors[1]>10&&errors[1]/errors[2]>10))throw Error("fourth-order convergence lost");
}
const N=60,x=Array.from({length:N+1},(_,i)=>i/N),cfg={field:(x,y,p)=>[p[0]*y[0]**2],fieldJac:(x,y,p)=>[[2*p[0]*y[0]]],paramJac:(x,y,p)=>[[y[0]**2]],left:y=>[y[0]-1],right:y=>[y[0]-2]};
const z=solveBvp(cfg,x,x.map(t=>[1+t]),[.4],{tolerance:1e-10}),error=Math.max(...z.Y.map((y,i)=>Math.abs(y[0]-1/(1-x[i]/2))));
console.log(JSON.stringify({kind:"nonlinear-boundary",N,p:z.p[0],error,scaledDefect:z.score.max}));
if(!(error<1e-8&&Math.abs(z.p[0]-.5)<1e-8&&z.score.max<1e-10))throw Error("nonlinear boundary validation failed");
