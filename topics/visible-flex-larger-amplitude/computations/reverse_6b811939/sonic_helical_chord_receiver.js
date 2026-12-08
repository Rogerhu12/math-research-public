'use strict';
const dot=(a,b)=>a.reduce((d,v,j)=>d+v*b[j],0),lin=(a,b,k)=>a.map((v,j)=>v+k*b[j]),sc=(a,t)=>a.map(v=>t*v);
function point(s,q,t,B=1,tc=.5){
 const r=Math.hypot(B,s),l=(t-tc)/B,L=Math.sqrt(1-l*l);
 if(!(B>0&&s>0&&L>0))throw Error('real finite regular chart required');
 const angle=(q-l*Math.log(s/(r+B)))/L,er=[Math.cos(angle),Math.sin(angle),0],et=[-er[1],er[0],0],ez=[0,0,1],
 U=lin(lin(sc(er,L),et,-l*B/r),ez,l*s/r),T=lin(sc(et,s/r),ez,B/r),N=lin(lin(sc(er,-l),et,-L*B/r),ez,L*s/r),F=lin(sc(er,L*s),ez,B*q+l*r),
 K=-B*B/r**4,f=l/(L*r*r),ell=f*B*B/s,m=-B/(L*r*r),n=f*s,C=Math.abs(f*(B*B/s+s))/2+Math.sqrt((f*(B*B/s+s)/2)**2-K);
 return {F,U,T,N,r,K,ell,m,n,C,z:r*q-tc,p:1+(s*q/r)**2,support:L*B*s*q/r,chord0:s*s+B*B*q*q,lambda:l};}
function density(r,a){const A=(1+r*r)/(1-r*r),w=b=>2*Math.acosh(Math.max(1,(Math.SQRT2*A+b)/Math.sqrt(3*(1+b*b))));return w(a)+w(-a);}
function contact(r,g,a,side=1){
 const M=Math.sqrt(4/3),rt=Math.sqrt(8/9),k=M/rt,sl=2/(3*rt),sn=Math.sin(g),cs=Math.cos(g),P=M*sn,Q=M*cs,
 ell=(1+r*r-Math.SQRT2*(1-r*r)*a)/(3*M),d=side*Math.sqrt(r*r-ell*ell),x=sn*ell+cs*d,y=cs*ell-sn*d,
 xi=Math.asin(x+y)+Math.asin(x-y),eta=Math.asin(x+y)-Math.asin(x-y),S=.5-rt*Math.cos(eta),T=.5+rt*Math.cos(xi),B=(T-S)/2,tc=(T+S)/2,
 A=2*x+2/3*x*(x*x-3*y*y),H=2*y+2/3*y*(y*y-3*x*x),z=(Q*Q-P*P)/rt+k*(P*A-Q*H)/M-2*sl*(x*x-y*y)-.5,
 l=-.5/rt,ax=Math.sqrt((1+l)/(1-l)),ay=1/ax,v=ax*x*x+ay*y*y,W=1-(ax+ay)*v,
 F=[x*(2-2*r*r/3-4/3*ax*v)-P*(1-l),y*(2-2*r*r/3-4/3*ay*v)-Q*(1+l),4*W**1.5/(3*(ax+ay))],W2=dot(F,F)-z*z,
 s=Math.sqrt((W2+a*a*B*B)/(1-a*a)),q=a*Math.hypot(B,s)/s,res=z+tc-q*Math.hypot(B,s);
 return {g,r,x,y,a,S,T,B,tc,z,s,q,res,W2};}
function roots(r,a,side=1){const out=[];let old=contact(r,0,a,side);for(let j=1;j<=160;j++){
 const v=contact(r,Math.PI*2*j/160,a,side);if(old.res*v.res<0){let l=old.g,h=v.g;for(let k=0;k<50;k++){const c=(l+h)/2,m=contact(r,c,a,side);if(old.res*m.res>0)l=c;else h=c;}out.push(contact(r,(l+h)/2,a,side));}old=v;}return out;}
function check(ns,nq,nt,s0=.25,s1=1,qmax=.35,B=1,tc=.5){
 let gram=0,chord=0,shape=0,fold=0,support=0,C=0,fd=0;const ep=2e-5;
 for(let k=0;k<nt;k++)for(let i=0;i<=ns;i++)for(let j=0;j<=nq;j++){
 const s=s0+(s1-s0)*i/ns,q=qmax*(2*j/nq-1),t=k/(nt-1),v=point(s,q,t,B,tc),D=t-tc;C=Math.max(C,v.C);
 gram=Math.max(gram,Math.abs(dot(v.U,v.U)-1),Math.abs(dot(v.T,v.T)-1),Math.abs(dot(v.U,v.T)));
 chord=Math.max(chord,Math.abs(dot(v.F,v.F)-(v.chord0+2*D*v.r*q+D*D)));shape=Math.max(shape,Math.abs(v.ell*v.n-v.m*v.m-v.K));
 support=Math.max(support,Math.abs(dot(v.F,v.N)-v.support));if(q===0)fold=Math.max(fold,Math.abs(v.p-1),Math.abs(dot(v.F,v.N)));
 if(i%4===0&&j%4===0){const p=point(s+ep,q,t,B,tc),m=point(s-ep,q,t,B,tc),u=point(s,q+ep,t,B,tc),d=point(s,q-ep,t,B,tc);
 const ds=sc(lin(p.F,m.F,-1),.5/ep),dq=sc(lin(u.F,d.F,-1),.5/(ep*v.r)),dn=sc(lin(p.N,m.N,-1),.5/ep),en=sc(lin(u.N,d.N,-1),.5/(ep*v.r));
 fd=Math.max(fd,...lin(ds,v.U,-1).map(Math.abs),...lin(dq,v.T,-1).map(Math.abs),Math.abs(dot(dn,v.U)+v.ell),Math.abs(dot(dn,v.T)+v.m),Math.abs(dot(en,v.T)+v.n));}}
 return {ns,nq,nt,s0,s1,qmax,B,tc,gram,chord,shape,support,fold,C,fd};}
function run(){const r=.4020945485210813,rows=[0,.1,.25,.5,.75,1,1.25,1.5,1.75,2,2.15].map(a=>[a,density(r,a)]),
 gauges=[0,.005,.02,.05,.1].map(a=>({a,plus:roots(.4,a,1),minus:roots(.4,a,-1)}));return {rows,gauges,checks:[[32,64,9],[64,128,9],[96,192,9]].map(p=>check(...p))};}
module.exports={point,density,contact,roots,check,run};
if(require.main===module)console.log(JSON.stringify(run()));