'use strict';
const W=require('./c2_exact_caps_r1436_arc_world'),U=require('./c2_exact_caps_r1436_unit_bridge'),D=require('./c2_exact_caps_r1436_donor');
const pi=Math.PI,mean=a=>a.reduce((s,v)=>s+v,0)/a.length,dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),add=(a,b,c=1)=>a.map((v,i)=>v+c*b[i]),sc=(a,c)=>a.map(x=>x*c);
function station(jets,n,o,base){const z=W.rawSlice(jets,n,o),b=base||z,Q=z.p.length,l=b.r/z.r,ls=(b.rp-l*z.rp)/z.r,lss=(b.rpp-l*z.rpp-2*ls*z.rp)/z.r;
 function prim(a){const out=a.map((_,i)=>a.reduce((v,w,j)=>v+w*o.prim[(i-j+Q)%Q],0)),f=out[0];return out.map(v=>v-f);}
 const f=z.p.map(s=>s.speed/z.r),fs=z.p.map((s,i)=>(s.vs-f[i]*z.rp)/z.r),fss=z.p.map((s,i)=>{
  const bq=[0,0,0];for(let j=0;j<Q;j++)for(let k=0;k<3;k++)bq[k]+=o.d1[(i+Q-j)%Q]*z.p[j].b[k];const vss=(dot(s.t,s.t)-s.vs*s.vs+dot(s.v,bq))/s.speed;
  return (vss-f[i]*z.rpp-2*fs[i]*z.rp)/z.r;});
 const a=prim(f.map(v=>v-1)).map((v,i)=>v+2*pi*i/Q),as=prim(fs),ass=prim(fss);
 const result=z.p.map((s,i)=>{
  const mid=[z.mx,0,0],mp=[z.mp,0,0],mpp=[z.mpp,0,0],x=add(mid,add(s.x,mid,-1),l),u=add(add(mp,add(s.u,mp,-1),l),add(s.x,mid,-1),ls),b=add(add(add(mpp,add(s.b,mpp,-1),l),add(s.u,mp,-1),2*ls),add(s.x,mid,-1),lss),
   v=sc(s.v,l),t=add(sc(s.t,l),s.v,ls),c=sc(s.c,l),qA=1/f[i],qS=-as[i]*qA,aqq=dot(s.v,s.c)/(s.speed*z.r),
   qAA=-aqq*qA**3,qSA=-(fs[i]+aqq*qS)*qA*qA,qSS=-(ass[i]+2*fs[i]*qS+aqq*qS*qS)*qA;
  return [x,add(u,v,qS),sc(v,qA),add(add(add(b,t,2*qS),c,qS*qS),v,qSS),add(sc(add(t,c,qS),qA),v,qSA),add(sc(c,qA*qA),v,qAA)];});
 return {z:{r:z.r,rp:z.rp,rpp:z.rpp},a,result};}
function interpolate(r,p){const N=r.a.length,q=2*pi;let l=0,h=N;while(l+1<h){let m=(l+h)>>1;if(r.a[m]<=p)l=m;else h=m;}
 function node(j){return r.a[(j+N)%N]+(j<0?-q:j>=N?q:0);}const s=Array.from({length:6},()=>[0,0,0]);
 for(let i=l-2;i<=l+3;i++){let c=1;for(let j=l-2;j<=l+3;j++)if(i!==j)c*=(p-node(j))/(node(i)-node(j));const w=r.result[(i+N)%N];for(let j=0;j<6;j++)for(let k=0;k<3;k++)s[j][k]+=c*w[j][k];}
 return s;}
function prepare(y,opt,spec,times,Q,N,A,all=false){const hard=D.central({Q,times}),o=W.ops(Q),base=[],stations=[];
 for(const [h,item] of hard.result.entries()){const raw=W.sample(y,item,spec,opt,Q,N);
  for(let n=0;n<=N;n++){const z=station(raw,n,o,base[n]);if(!h)base[n]=z.z;const count=all?A:A/4+1;for(let j=0;j<count;j++){const a=2*pi*j/A;stations.push({x:n/N,q:a,t:item.phase,jet:interpolate(z,a)});}}}
 return stations;}
module.exports={station,interpolate,prepare};