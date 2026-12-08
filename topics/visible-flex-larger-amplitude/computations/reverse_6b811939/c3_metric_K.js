'use strict';
const {FFT}=require('./r389_receiver_core');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],minus=(a,b,t)=>a.map((v,i)=>v-t*b[i]);
function inspect(rows,q){const ft=new FFT(q);let result=[],worst={e:0},kmin=Infinity,kmax=-Infinity,crms=0,area=0;
 for(let i=0;i<rows.length;i++){const {s,w}=rows[i],V=[0,1,2].map(k=>ft.op(w.map(z=>z[0][k]),1)),W=V.map(x=>ft.op(x,1)),B=[0,1,2].map(k=>ft.op(w.map(z=>z[1][k]),1));let d=[0,0,0,0,0],vals=[];
 for(let j=0;j<q;j++){const [,U,A]=w[j],v=V.map(x=>x[j]),b=B.map(x=>x[j]),c=W.map(x=>x[j]),G=dot(v,v),sp=Math.sqrt(G),T=v.map(x=>x/sp),h=dot(U,T),H=dot(U,U)-h*h,vs=dot(b,T),vt=minus(b,T,vs).map(x=>x/sp),Tq=minus(c,T,dot(T,c)).map(x=>x/sp),Hs=2*(dot(U,A)-h*(dot(A,T)+dot(U,vt))),ra=(dot(b,b)-vs*vs)/sp-dot(Tq,A),n=cross(U,v),det=dot(n,n),ka=(dot(A,n)*dot(c,n)-dot(b,n)**2)/(det**2);
 [sp,vs,ra,H*sp,Hs*sp+H*vs].forEach((v,k)=>d[k]+=v/q);vals.push(ka);}
 const [R,Rp,Rss,T,Tp]=d,E=T/R,Ep=(Tp-E*Rp)/R,kg=-(Rss-Rp*Ep/(2*E))/(E*R),p=Rp/Math.sqrt(E);
 kmin=Math.min(kmin,kg);kmax=Math.max(kmax,kg);let mx=0,sm=0;for(let j=0;j<q;j++){let err=Math.abs(vals[j]-kg);sm+=err*err/q;mx=Math.max(mx,err);if(err>worst.e)worst={e:err,s,q:j,Kg:kg,Kx:vals[j]};}const ds=i?(s-rows[i-1].s):0;area+=R*Math.sqrt(E)*ds;crms+=R*Math.sqrt(E)*ds*sm;
 result.push({s,R,p,E,K:kg,max:mx});}
 return {kmin,kmax,worst,rms:Math.sqrt(crms/area),rows:result};}
module.exports={inspect};
