'use strict';
const F=require('./c2_polarized_cubic_fit'),G=require('./c2_polarized_cubic_guard'),L=require('./c2_polarized_full_kernel');
const NEST=require('./c2_polarized_nested_basis');
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
function fit(w,n,j,u,seed,steps=8,nr=80,nq=32){
 const d=F.data(w,w.b,n,j,nr,nq,u,u===0,true),c=d.axis,N=d.N,cap=3.531,alpha=.28,area=d.samples.reduce((s,p)=>s+p.wt,0);
 let x=seed||Array(N).fill(0),hist=[],mu=.0005,ps=[];const base=d.samples.map(p=>p.wt);
 function obj(y,der=false){const v=F.evaluate(d.samples,y,der);let t=v.rms*v.rms*d.samples.reduce((a,p)=>a+p.wt,0),peak=0;for(let z of ps){const r=G.physical(z,y,der),k=der?r.v:r;peak=Math.max(peak,k);if(k<=cap-.20)continue;const e=Math.max(0,k-cap),fac=e>0?1:Math.max(.03,.3*(1+(k-cap)/.20));t+=alpha*e*e;
 if(der)for(let i=0;i<z.ids.length;i++){const id=z.ids[i],g=alpha*r.row[i];v.g[id]+=g*e;for(let k=0;k<=i;k++)v.H[id][z.ids[k]]+=fac*g*r.row[k];}}
 return {...v,t,peak};}
 for(let i=0;i<steps;i++){if(i%2===0){
 ps=G.collect(w,n,j,u,x,120,42);
 let max=0;const err=d.samples.map(p=>{const a=p.ex.slice(),b=p.ey.slice();for(let k=0;k<p.ids.length;k++){let t=x[p.ids[k]];for(let l=0;l<3;l++){a[l]+=t*p.dx[l][k];b[l]+=t*p.dx[l+3][k];}}const A=dot(a,a)-1,B=dot(a,b),C=dot(b,b)-1,e=Math.abs((A+C)/2)+Math.hypot((A-C)/2,B);max=Math.max(max,e);return e;});
 d.samples.forEach((p,k)=>{p.wt=base[k]*(1+8*(err[k]/Math.max(1e-7,max))**4);});
 }const v=obj(x,true);hist.push([v.rms,v.max,v.peak]);
 let next;for(let rep=0;rep<7&&!next;rep++){let H=v.H.map((t,k)=>{const y=t.slice();y[k]+=mu*(y[k]+1e-7);return y;}),solve=NEST.cholBand(H,4*(3*j+2)+1),step=solve(v.g).map(a=>-a),r=solve(c),corr=u===0?0:(dot(c,x)+dot(c,step))/dot(c,r);
 for(let f of [1,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,.0009765625]){const y=x.map((a,k)=>a+f*(step[k]-r[k]*corr));if(obj(y).t<v.t*(1-1e-9)){next=y;break;}}mu=next?Math.max(1e-8,mu*.65):mu*7;
 }if(!next)break;x=next;}
 return {x,hist};
}
module.exports={fit};