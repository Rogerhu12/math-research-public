/* Exact 2x2 inverse-square-root residual adjoint; numerical fixture, not a surface certificate. */
'use strict';
const add=(a,b)=>a.map((x,i)=>x+b[i]);
const scale=(a,s)=>a.map(x=>s*x);
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const sym=a=>[a[0],(a[1]+a[2])/2,(a[1]+a[2])/2,a[3]];
const det=a=>a[0]*a[3]-a[1]*a[2];
const inv=a=>scale([a[3],-a[1],-a[2],a[0]],1/det(a));
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const I=[1,0,0,1];
const normalize=a=>scale(a,1/Math.sqrt(det(a)));
function normAdj(a,c){return scale(add(c,scale(inv(a),-.5*dot(c,a))),1/Math.sqrt(det(a)));}
function root(a){const d=Math.sqrt(det(a));return scale(add(a,scale(I,d)),1/Math.sqrt(a[0]+a[3]+2*d));}
function syl(w,c){
 const a=[[2*w[0],2*w[1],0,c[0]],[w[1],w[0]+w[3],w[1],c[1]],[0,2*w[1],2*w[3],c[3]]];
 for(let k=0;k<3;k++){let p=k;for(let j=k+1;j<3;j++)if(Math.abs(a[j][k])>Math.abs(a[p][k]))p=j;
  [a[p],a[k]]=[a[k],a[p]];const t=a[k][k];for(let j=k;j<4;j++)a[k][j]/=t;
  for(let i=0;i<3;i++)if(i!==k){const t=a[i][k];for(let j=k;j<4;j++)a[i][j]-=t*a[k][j];}}
 return [a[0][3],a[1][3],a[1][3],a[2][3]];
}
const E=[[1,0,0,0],[0,Math.SQRT1_2,Math.SQRT1_2,0],[0,0,0,1]];
function rows(h0,h1,norm=false){
 const a0=norm?normalize(h0):h0,a1=norm?normalize(h1):h1;
 const w=root(a0),q=inv(w),delta=add(a1,scale(a0,-1)),white=mul(mul(q,delta),q);
 return E.map(e=>{
  const ci=mul(mul(q,e),q);
  const cq=add(mul(mul(delta,q),e),mul(mul(e,q),delta));
  const cw=scale(mul(mul(q,cq),q),-1);
  let c0=add(scale(ci,-1),syl(w,cw)),c1=ci;
  if(norm){c0=normAdj(h0,c0);c1=normAdj(h1,c1);}
  return {value:dot(e,white),c0:sym(c0),c1:sym(c1)};
 });
}
function quadratic(h0,h1,norm=false){
 const a0=norm?normalize(h0):h0,a1=norm?normalize(h1):h1,b=inv(a0),d=add(a1,scale(a0,-1));
 let c1=scale(mul(mul(b,d),b),2);
 let c0=add(scale(c1,-1),scale(mul(mul(mul(mul(b,d),b),d),b),-2));
 if(norm){c0=normAdj(h0,c0);c1=normAdj(h1,c1);}
 return {c0,c1};
}
let seed=823713;
function rng(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296-.5;}
function spd(){const x=[rng(),rng(),rng(),rng()];return add(mul([x[0],x[2],x[1],x[3]],x),scale(I,.7));}
function direction(){const a=rng(),b=rng(),c=rng();return [a,b,b,c];}
function run(){
 let fd=0,scalar=0,count=0,repeat=0;
 for(const norm of [false,true])for(let n=0;n<80;n++){
  const h0=n%10===0?scale(I,.7+n/100):spd(),h1=spd(),d0=direction(),d1=direction(),rr=rows(h0,h1,norm),step=1e-5;
  const rp=rows(add(h0,scale(d0,step)),add(h1,scale(d1,step)),norm);
  const rm=rows(add(h0,scale(d0,-step)),add(h1,scale(d1,-step)),norm);
  for(let k=0;k<3;k++){fd=Math.max(fd,Math.abs((rp[k].value-rm[k].value)/(2*step)-dot(rr[k].c0,d0)-dot(rr[k].c1,d1)));count++;}
  const q=quadratic(h0,h1,norm);
  for(const [key,target]of [['c0',q.c0],['c1',q.c1]]){
   const c=rr.reduce((a,r)=>add(a,scale(r[key],2*r.value)),[0,0,0,0]);
   scalar=Math.max(scalar,...c.map((x,i)=>Math.abs(x-target[i])));
  }
  if(n%10===0)repeat++;
 }
 if(!(fd<2e-9&&scalar<3e-14))throw Error(JSON.stringify({fd,scalar}));
 return {fixture:'exact-period-residual-square-root-adjoint',matrix_directional_rows:count,repeated_initial_eigenvalue_pairs:repeat,
 maximum_central_difference_error:fd,maximum_quadratic_gradient_identity_error:scalar,
 actual_surface_run:false,continuous_enclosure:false};
}
if(typeof module!=='undefined')module.exports={rows,root,syl,run};
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run()));
