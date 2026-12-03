"use strict";
// Forward derivatives of the original raw Frenet data, arclength label and cone.
// A pair [x,dx] represents x+epsilon*dx, epsilon^2=0. No differencing is used.
const {hex}=require('./shared_raw_shoulder.cjs');
const {lattice}=require('./raw100_inward_height.cjs');
const d=x=>Array.isArray(x)?x:[x,0];
function add(a,b){a=d(a);b=d(b);return [a[0]+b[0],a[1]+b[1]];}
function sub(a,b){a=d(a);b=d(b);return [a[0]-b[0],a[1]-b[1]];}
function mul(a,b){a=d(a);b=d(b);return [a[0]*b[0],a[1]*b[0]+a[0]*b[1]];}
function div(a,b){a=d(a);b=d(b);return [a[0]/b[0],(a[1]-a[0]/b[0]*b[1])/b[0]];}
function neg(a){a=d(a);return [-a[0],-a[1]];}
function sqrt(a){a=d(a);const s=Math.sqrt(a[0]);return [s,a[1]/(2*s)];}
function pow(a,k){a=d(a);return [a[0]**k,k*a[0]**(k-1)*a[1]];}
function log(a){a=d(a);return [Math.log(a[0]),a[1]/a[0]];}
function sin(a){a=d(a);return [Math.sin(a[0]),Math.cos(a[0])*a[1]];}
function cos(a){a=d(a);return [Math.cos(a[0]),-Math.sin(a[0])*a[1]];}
function atan2(y,x){y=d(y);x=d(x);return [Math.atan2(y[0],x[0]),(x[0]*y[1]-y[0]*x[1])/(x[0]*x[0]+y[0]*y[0])];}
const dot=(a,b)=>add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]));
const cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
const dual={add,sub,mul,div,neg,sqrt,pow,log,sin,cos,atan2,dot,cross};
function validateColumn(raw,column){
 if(column===null)return;
 if(!Array.isArray(column)||column.length!==2||!['p','z'].includes(column[0])||!Number.isInteger(column[1])||column[1]<2||column[1]%2)throw Error('Invalid raw direction');
 const [type,m]=column;
 if(type==='z'?!raw.even.includes(m):!raw.odd.includes(m-1)||!raw.odd.includes(m+1))throw Error('Missing original raw direction mode');
}
function directionCoefficient(column,axis,k){
 if(!column)return 0;
 const [type,m]=column;
 if(type==='z')return axis===2&&k===m?1:0;
 if(axis===2)return 0;
 if(k===m-1)return axis===0?.5:-.5;
 if(k===m+1)return .5;
 return 0;
}
// style='ports' retains the original phase evaluation; style='cauchy' retains
// the original sine/cosine recurrence. Their real formulas are identical.
function rawJets(raw,N,column=null,{style='ports',orders=4}={}){
 validateColumn(raw,column);
 const names=['x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'];
 const rr=Array.from({length:orders+1},()=>Array.from({length:3},()=>new Float64Array(N)));
 const drr=Array.from({length:orders+1},()=>Array.from({length:3},()=>new Float64Array(N)));
 for(let ax=0;ax<3;ax++){
  const modes=ax===2?raw.even:raw.odd,co=raw[names[ax]].map(hex);
  if(style==='cauchy'&&ax===2)rr[0][ax].fill(hex(raw.z_mean_hex));
  for(let i=0;i<N;i++){
   const t=2*Math.PI*i/N;
   for(let j=0;j<modes.length;j++){
    const k=modes[j],dc=directionCoefficient(column,ax,k);
    if(style==='cauchy'){
     const ct=Math.cos(k*t),st=Math.sin(k*t),f=ax===1?[st,ct,-st,-ct]:[ct,-st,-ct,st];
     let a=co[j],da=dc;
     for(let q=0;q<=orders;q++){rr[q][ax][i]+=a*f[q%4];drr[q][ax][i]+=da*f[q%4];a*=k;da*=k;}
    }else if(style==='ports'){
     for(let q=0;q<=orders;q++){
      const f=Math.cos(k*t+q*Math.PI/2-(ax===1?Math.PI/2:0));
      rr[q][ax][i]+=k**q*co[j]*f;drr[q][ax][i]+=k**q*dc*f;
     }
    }else throw Error('Invalid raw derivative convention');
   }
   if(style==='ports'&&ax===2)rr[0][ax][i]+=hex(raw.z_mean_hex);
  }
 }
 return {rr,drr};
}
function fft(x,y,back=false){
 const n=x.length;
 for(let i=1,j=0;i<n;i++){
  let t=n>>1;for(;j&t;t>>=1)j^=t;j^=t;
  if(i<j){[x[i],x[j]]=[x[j],x[i]];[y[i],y[j]]=[y[j],y[i]];}
 }
 for(let m=2;m<=n;m*=2){
  const h=m/2,ca=Math.cos((back?2:-2)*Math.PI/m),sa=Math.sin((back?2:-2)*Math.PI/m);
  for(let i=0;i<n;i+=m){let a=1,b=0;for(let j=i;j<i+h;j++){
   const k=j+h,p=a*x[k]-b*y[k],q=a*y[k]+b*x[k];
   x[k]=x[j]-p;y[k]=y[j]-q;x[j]+=p;y[j]+=q;
   [a,b]=[a*ca-b*sa,a*sa+b*ca];
  }}
 }
 if(back)for(let j=0;j<n;j++){x[j]/=n;y[j]/=n;}
}
function rightPortDirection(raw,K,r,column=null,count=1024,{spatial=true}={}){
 if((count&(count-1))||count<4)throw Error('Radix-two port grid required');
 const R=hex(raw.R_hex),W=hex(raw.W_hex),E=1+W*W,S=Math.sqrt(E),Z0=hex(raw.z_mean_hex);
 const {rr,drr}=rawJets(raw,count,column),h=new Float64Array(count),dh=new Float64Array(count),tab=[];
 for(let i=0;i<count;i++){
  const [X,p,q,j,f]=rr.map((a,e)=>a.map((v,z)=>[v[i],drr[e][z][i]]));
  const P=dot(p,p),Pt=mul(2,dot(p,q)),Ptt=mul(2,add(dot(q,q),dot(p,j))),D=cross(p,q),Dt=cross(p,j),dx=cross(q,j),dy=cross(p,f),Dtt=dx.map((v,k)=>add(v,dy[k]));
  const hh=sqrt(P);h[i]=hh[0];dh[i]=hh[1];
  tab.push([P,Pt,Ptt,dot(D,D),mul(2,dot(D,Dt)),mul(2,add(dot(Dt,Dt),dot(D,Dtt))),dot(D,j),dot(D,f),X,p,D]);
 }
 const mu=[h.reduce((a,b)=>a+b,0)/count,dh.reduce((a,b)=>a+b,0)/count];
 const re=h.slice(),im=new Float64Array(count),dre=dh.slice(),dim=new Float64Array(count);
 fft(re,im);fft(dre,dim);re[0]=im[0]=dre[0]=dim[0]=0;
 for(let j=1;j<count;j++){
  const k=j<count/2?j:j-count,den=mul(k,mu),a=div([im[j],dim[j]],den),b=div(neg([re[j],dre[j]]),den);
  re[j]=a[0];dre[j]=a[1];im[j]=b[0];dim[j]=b[1];
 }
 fft(re,im,true);fft(dre,dim,true);
 const M=new Float64Array(K),N=new Float64Array(K+1),dM=new Float64Array(K),dN=new Float64Array(K+1),values=[],dvalues=[];
 let Qmin=Infinity,Jmin=Infinity;
 for(let i=0;i<count;i++){
  const [P,Pt,Ptt,H,Ht,Htt,tr,trp,X,p,D]=tab[i],hh=[h[i],dh[i]];
  const A=sub(mul(mul(3,Pt),H),mul(P,Ht)),At=sub(add(mul(mul(3,Ptt),H),mul(mul(2,Pt),Ht)),mul(P,Htt));
  const Q=sub(mul(mul(mul(E,mu),mu),H),pow(P,3)),Qt=sub(mul(mul(mul(E,mu),mu),Ht),mul(mul(mul(3,P),P),Pt)),qs=sqrt(Q);
  const G=sub(div(tr,qs),div(A,mul(2,Q)));
  const Gt=sub(add(sub(div(trp,qs),div(mul(tr,Qt),mul(mul(2,Q),qs))),div(mul(A,Qt),mul(mul(2,Q),Q))),div(At,mul(2,Q)));
  const fac=div(mul(mul(mul(-S,mu),P),hh),H),b=mul(fac,G);
  const bt=mul(mul(div(mu,hh),fac),add(Gt,mul(G,sub(div(mul(1.5,Pt),P),div(Ht,H)))));
  const t=div(r*r-R*R,add(R,sqrt(add(r*r,mul(mul(b,b),r*r-R*R))))),cs=div(add(R,t),r),sn=div(mul(b,t),r);
  const J=add(1,div(mul(mul(S,bt),sub(1,div(R/r,sqrt(add(1,mul(mul(1-(R/r)**2,b),b)))))),add(1,mul(b,b))));
  const phi=add(sub(add(2*Math.PI*i/count,[re[i],dre[i]]),[re[0],dre[0]]),mul(S,atan2(mul(b,t),add(R,t))));
  const jac=div(mul(J,hh),mu),C=div(neg(qs),mul(mul(S,P),hh)),m=div(mul(C,sub(mul(b,cs),sn)),J),n=div(mul(mul(C,r),add(cs,mul(b,sn))),J);
  const row=[phi,m,n,jac];
  if(spatial){
   const Tp=p.map(v=>div(v,hh)),Bp=D.map(v=>div(v,sqrt(H))),NF=cross(Bp,Tp),aa=div(neg(mul(P,hh)),mul(mu,sqrt(H))),bb=neg(sqrt(sub(E,mul(aa,aa))));
   const norm=NF.map((v,z)=>div(sub(mul(bb,v),mul(aa,Bp[z])),S)),A0=NF.map((v,z)=>div(add(mul(aa,v),mul(bb,Bp[z])),S)),O=[0,0,Z0];
   const Y=O.map((v,z)=>add(add(v,mul(div(R,mu),sub(X[z],v))),mul(mul(S,t),add(A0[z],mul(b,Tp[z])))));
   const Al=A0.map((v,z)=>neg(add(mul(cs,v),mul(sn,Tp[z])))),Xu=A0.map((v,z)=>mul(r,add(mul(neg(sn),v),mul(cs,Tp[z])))),u0=add(cs,mul(b,sn)),v0=sub(mul(b,cs),sn);
   const Xll=norm.map(v=>div(mul(mul(mul(v,C),v0),v0),mul(mul(r,J),u0))),Xlu=norm.map((v,z)=>sub(mul(v,m),div(Xu[z],r*S))),Xuu=norm.map((v,z)=>add(mul(v,n),div(mul(r,Al[z]),S)));
   row.push(Y,Al,Xu,Xll,Xlu,Xuu);
  }
  values.push(row.map((x,j)=>j<4?x[0]:x.map(v=>v[0])));dvalues.push(row.map((x,j)=>j<4?x[1]:x.map(v=>v[1])));
  if(!(Q[0]>0&&J[0]>0))throw Error('cone lost positive branch');
  Qmin=Math.min(Qmin,Q[0]);Jmin=Math.min(Jmin,J[0]);
  const n0=div(mul(n,jac),count);N[0]+=n0[0];dN[0]+=n0[1];
  for(let k=1;k<=K;k++){
   const am=div(mul(mul(mul(2,m),jac),sin(mul(2*k,phi))),count),an=div(mul(mul(mul(2,n),jac),cos(mul(2*k,phi))),count);
   M[k-1]+=am[0];dM[k-1]+=am[1];N[k]+=an[0];dN[k]+=an[1];
  }
 }
 return {base:{M,N,Qmin,Jmin,mu:mu[0],values},derivative:{M:dM,N:dN,mu:mu[1],values:dvalues},column};
}
// Same Cauchy initial state and same filtering as raw100_inward_height.solve.
// rr[q][axis][node] includes q=0..3; frame and dframe have s,t,n entries.
function cauchyInitial(raw,N=1024,M=144,column=null){
 const {rr,drr}=rawJets(raw,N,column,{style:'cauchy',orders:3});
 const R=hex(raw.R_hex),W=hex(raw.W_hex),E=1+W*W,Z0=hex(raw.z_mean_hex),S=Math.sqrt(E),lat=lattice(N);
 const arr=()=>new Float64Array(N),speed=arr(),dspeed=arr(),c=arr(),dc=arr(),y=new Float64Array(6*N),dy=new Float64Array(6*N);
 const frame=Object.fromEntries(['s','t','n'].map(k=>[k,Array.from({length:3},arr)])),dframe=Object.fromEntries(['s','t','n'].map(k=>[k,Array.from({length:3},arr)]));
 for(let i=0;i<N;i++){
  const v=rr[1].map(a=>a[i]);speed[i]=Math.hypot(...v);dspeed[i]=v.reduce((s,x,k)=>s+x*drr[1][k][i],0)/speed[i];
 }
 const mu=speed.reduce((a,b)=>a+b,0)/N,dmu=dspeed.reduce((a,b)=>a+b,0)/N,mud=[mu,dmu];
 for(let i=0;i<N;i++){
  const [g,b,dd,e]=rr.map((a,q)=>a.map((v,z)=>[v[i],drr[q][z][i]])),h=cross(b,dd),H=dot(h,h),p=dot(b,b),J=dot(h,e),pd=mul(2,dot(b,dd)),hd=mul(2,dot(h,cross(b,e))),A=sub(mul(mul(3,pd),H),mul(p,hd));
  const Q=sub(mul(mul(E,pow(mud,2)),H),pow(p,3));if(!(Q[0]>0))throw Error('Initial Frenet discriminant');
  const ci=div(mud,[speed[i],dspeed[i]]);c[i]=ci[0];dc[i]=ci[1];
  const f=mul(.5,log(div(mul(256,Q),mul(E,pow(p,3))))),v=mul(div(mul(mul(E,mud),pow(p,1.5)),H),sub(div(J,sqrt(Q)),div(A,mul(2,Q))));
  const t=b.map(x=>div(x,[speed[i],dspeed[i]])),bin=h.map(x=>div(x,sqrt(H))),nf=cross(bin,t),kap=div(sqrt(H),pow(p,1.5)),a=div(-1,mul(mud,kap)),bb=neg(sqrt(sub(E,mul(a,a))));
  const s=nf.map((x,k)=>div(add(mul(a,x),mul(bb,bin[k])),S)),n=cross(s,t),height=add(Z0,mul(div(R,mud),sub(g[2],Z0)));
  const vals=[f,v,height,s[2],t[2],n[2]];
  for(let q=0;q<6;q++){y[q*N+i]=vals[q][0];dy[q*N+i]=vals[q][1];}
  for(const [key,vv]of [['s',s],['t',t],['n',n]])for(let q=0;q<3;q++){frame[key][q][i]=vv[q][0];dframe[key][q][i]=vv[q][1];}
 }
 const qarc=new Float64Array(N),darc=new Float64Array(N);
 for(let i=0;i<N;i++){const v=sub(div([speed[i],dspeed[i]],mud),1);qarc[i]=v[0];darc[i]=v[1];}
 const aa=lat.antiderivative(qarc),da=lat.antiderivative(darc),theta=aa.map((v,i)=>2*Math.PI*i/N+v),dtheta=da;
 const first=lat.packed(y.subarray(0,N),y.subarray(N,2*N),0,M),dfirst=lat.packed(dy.subarray(0,N),dy.subarray(N,2*N),0,M);
 y.set(first[0]);y.set(first[1],N);dy.set(dfirst[0]);dy.set(dfirst[1],N);
 return {rr,drr,speed,dspeed,mu,dmu,c,dc,y,dy,theta,dtheta,frame,dframe,column};
}
module.exports={dual,rawJets,rightPortDirection,cauchyInitial};
