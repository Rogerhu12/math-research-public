'use strict';
const C=require('./3f95_short_waist_d2_finite_material_chart.cjs');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function signed(r,sign){
 const a=sign*r[0],d=sign*r[2],b=sign*r[1]/Math.SQRT2;
 const phi=Math.atan2(2*b,a-d)/2,x=Math.cos(phi),y=Math.sin(phi);
 return {v:[sign*x*x,sign*Math.SQRT2*x*y,sign*y*y],value:(a+d+Math.hypot(a-d,2*b))/2};
}
function rows(field,list,c){
 const bins=new Map();
 for(const [idx,s] of list.entries()){
   const q=C.actual(field,s,c,false);
   for(const sign of [1,-1]){
     const A=signed(q.res,sign),id=[Math.floor(s.x*24),Math.floor((s.u%(2*Math.PI))*24/(2*Math.PI)),sign].join(',');
     if(!bins.has(id)||A.value>bins.get(id).value)bins.set(id,{...A,idx});
   }
 }
 const selected=[...bins.values()].sort((a,b)=>b.value-a.value).slice(0,128);
 for(const a of selected){
   const J=C.actual(field,list[a.idx],c,true).jac;
   a.row=Float64Array.from(J,q=>dot(q,a.v));
 }
 return selected;
}
function metric(sites,j){
 const n=sites[0].phi.length,m=new Float64Array(n*n);
 for(const s of sites){
   const w=1/sites.length;
   for(let i=0;i<n;i++){
     const [a,,k,v,dx,du]=s.phi[i];
     for(let j=0;j<=i;j++){
       const [b,,,vj,xj,uj]=s.phi[j];if(a!==b)continue;
       m[i*n+j]+=w*(v*vj+.20*dx*xj+.25*du*uj);
     }
   }
 }
 for(let i=0;i<n;i++){
   m[i*n+i]+=.002*(1+(sites[0].phi[i][2]/7)**4);
   for(let j=0;j<=i;j++){let v=m[i*n+j];for(let k=0;k<j;k++)v-=m[i*n+k]*m[j*n+k];m[i*n+j]=j===i?Math.sqrt(v):v/m[j*n+j];}
 }
 return x=>{
   const y=Float64Array.from(x);
   for(let i=0;i<n;i++){let u=y[i];for(let j=0;j<i;j++)u-=m[i*n+j]*y[j];y[i]=u/m[i*n+i];}
   for(let i=n-1;i>=0;i--){let u=y[i];for(let j=i+1;j<n;j++)u-=m[j*n+i]*y[j];y[i]=u/m[i*n+i];}
   return y;
 };
}
function price(A,inv,size){
 const R=A.map(a=>inv(a.row)),n=A.length;
 const K=A.map(a=>Float64Array.from(R,x=>dot(a.row,x)));
 const med=K.map((x,i)=>x[i]).sort((a,b)=>a-b)[n>>1];
 const mu=size*A[0].value/Math.max(1e-14,med);
 const l=new Float64Array(n),g=Float64Array.from(A,(a,i)=>a.value-mu*K[i][0]);l[0]=1;
 for(let it=0;it<1600;it++){
   let p=0,m=-1;
   for(let j=0;j<n;j++){if(g[j]>g[p])p=j;if(l[j]>1e-13&&(m<0||g[j]<g[m]))m=j;}
   const gap=g[p]-g[m];if(gap<1e-11||p===m)break;
   const step=Math.min(l[m],gap/Math.max(1e-20,mu*(K[p][p]+K[m][m]-2*K[p][m])));
   l[p]+=step;l[m]-=step;for(let j=0;j<n;j++)g[j]-=mu*step*(K[j][p]-K[j][m]);
 }
 return Float64Array.from(R[0],(_,j)=>-mu*l.reduce((acc,w,i)=>acc+w*R[i][j],0));
}
function solve(field,j,initial,steps){
 const a=C.targets(field,j,29,56,.318,.227),b=C.targets(field,j,34,69,.711,.624),all=a.concat(b);
 const ctest=C.targets(field,j,63,121,.433,.728),inv=metric(C.targets(field,j,22,30,.41,.72),j);
 let c=Float64Array.from(initial),old=[C.observe(field,a,c),C.observe(field,b,c)],history=[];
 for(let it=0;it<steps;it++){
   const A=rows(field,all,c);let best=null;
   for(const size of [.04,.13,.40,1.20]){
     const d=price(A,inv,size);
     for(const f of [1,.6,.25,.1]){
       const z=c.map((v,i)=>v+f*d[i]),lc=C.closure(z,a[0].phi);
       if(Math.max(...lc)>=.85)continue;
       const q=C.observe(field,a,z);if(q.peak>=old[0].peak)continue;
       const r=C.observe(field,b,z);if(r.peak>=old[1].peak)continue;
       const v=Math.max(q.peak,r.peak);
       if(!best||v<best.v)best={q,r,z,size,f,v,lc};
     }
   }
   if(!best)break;
   c=best.z;old=[best.q,best.r];history.push({fits:old,size:best.size,f:best.f,bounds:best.lc});
 }
 return {c:[...c],history,independent:[C.observe(field,ctest,initial),C.observe(field,ctest,c)]};
}
module.exports={rows,price,metric,solve};