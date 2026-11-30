"use strict";
// Finite actual profiles of the cooriented field. Quadrature and central differences are independent observations.
function observe(P,model,amplitude,nx=13,nt=9,ng=4,dx=1e-5) {
 const W=.0097,T=.0406,R=.673,S=64,Q=2**30,ays=model.materialGrid(S),gen=model.smoothWingFactory(P,ays,model.angularWing,{order:5});
 const cs=Array.from({length:33},(_,i)=>gen.templates(-1+i/16).map(t=>t.map(v=>v.map(c=>Math.round(c*Q)/Q))));
 const ticks=new Map(),id=y=>Math.round(y*1e13),push=y=>ticks.set(id(y),y);push(-4);push(4);
 const shapes=y=>{const j0=Math.min(3.999999999999,Math.abs(y)),j=Math.floor(j0),u=j0-j,[p]=P.packet(u,.048,.015);return {p,q:4*p*(1-p),j,sg:y<0?-1:1};};
 const knots=[0,.00714,.46886,.476,.524,.53114,.99286,1];
 const obs=[];
 for(let j=0;j<8;j++)for(let i=0;i<knots.length-1;i++)for(let f of [0,.5]){const y=j-4+knots[i]+f*(knots[i+1]-knots[i]);obs.push(y);push(y);}
 for(const y of [-4,4,.0001/W,.0096/W,.005/W,.5,0]){push(y);obs.push(y);}
 for(const [k,Y] of ays.y.entries()){const d=k?1:-1;for(let i=0;i<Y.length-1;i++){const h=Y[i+1]-Y[i];for(const a of [0,.004,.996,1])push(.5+d*(Y[i]+h*a));}}
 const edges=[...ticks.values()].sort((a,b)=>a-b),sampleSet=new Set(obs.map(id));
 const absc=P.gauss(ng),gauss=absc[0].map(x=>(1+x)/2),ws=absc[1].map(x=>x/2);
 function ip(i,z){let p=[1],d=1;for(let j=0;j<ng;j++)if(j!==i){const c=Array(p.length+1).fill(0);p.forEach((v,k)=>{c[k]-=gauss[j]*v;c[k+1]+=v;});p=c;d*=gauss[i]-gauss[j];}
  return p.reduce((a,v,k)=>a+v*z**(k+1)/(k+1)/d,0);}
 const iw=gauss.map(x=>gauss.map((_,i)=>ip(i,x)));
 const items=[],intervals=[],obsKeys=[],obsY=[];
 function item(y,w=0){const k=y>.5?1:0,side=gen.XX[k],s=Math.abs(y-.5),v=side.at(s),z=shapes(y),u=Math.abs(y)-Math.min(3,Math.floor(Math.abs(y))),nu=2*u-1;
  const bump=z.j>=2&&u>.5?16*nu*nu*(1-nu)**2:0;
  const e={...z,y,w,k,i:v.i,H:v.H,bi:v.bias,bump};return items.push(e)-1;}
 let left=item(edges[0]);if(sampleSet.has(id(edges[0]))){obsKeys.push(left);obsY.push(edges[0]);}
 for(let i=1;i<edges.length;i++){const l=edges[i-1],r=edges[i],h=r-l,n=gauss.map((v,j)=>item(l+h*v,ws[j]*h)),end=item(r);
  intervals.push({l:left,n,r:end,h});left=end;if(sampleSet.has(id(r))){obsKeys.push(end);obsY.push(r);}}
 const NN=items.length,NG=obsKeys.length,mapIndex=new Int32Array(NN).fill(-1);obsKeys.forEach((p,i)=>mapIndex[p]=i);
 const timed=Array.from({length:nt},(_,j)=>{const t=Math.PI*j/(nt-1),c=Math.cos(t),ci=Math.min(31,Math.floor((c+1)*16)),v=(c+1)*16-ci;
  const cv=[0,1].map(k=>[0,1].map(r=>cs[ci][k][r].map((a,i)=>a+v*(cs[ci+1][k][r][i]-a))));
  return {c,t,g:[0,1].map(r=>Float64Array.from(items,it=>{const a=cv[it.k][r];return a[it.i]+(a[it.i+1]-a[it.i])*it.H+.0025*it.bi;}))};});
 const nativeTimes=Array.from({length:48},(_,i)=>{const c=Math.cos(Math.PI*i/48),s=Math.sin(Math.PI*i/48);return [c,s,-R*s,-R*c];});
 const quad=[];const [gg,ww]=P.gauss(12);for(let j=0;j<7;j++){const l=knots[j],h=knots[j+1]-l;for(let i=0;i<gg.length;i++){const p=P.packet(l+(gg[i]+1)*h/2,.048,.015)[0];quad.push([p,4*p*(1-p),ww[i]*h/2]);}}
 const bqq=quad.reduce((s,z)=>s+z[1]*z[2],0),mm2=quad.reduce((s,z)=>s+z[0]*z[0]*z[2],0),
 b2=(1+R*R)*mm2/(8*bqq),lim=.0003/(5.387*T*T);
 const generators=timed.map(row=>{
  const mass=[0,0],ints=[[0,0],[0,0]];for(let i=0;i<NN;i++){const {w,k,bump}=items[i];mass[k]+=w*bump;for(let r=0;r<2;r++)ints[k][r]+=w*row.g[r][i];}
  const adj=ints.map((p,j)=>p.map(v=>((j?1:-1)*3*row.c/194-v)/mass[j]));
  const low=Float64Array.from(items,(v,i)=>row.g[0][i]+adj[v.k][0]*v.bump),
     diff=Float64Array.from(items,(v,i)=>row.g[1][i]+adj[v.k][1]*v.bump-low[i]);
  let lo=0,hi=1;for(let z=0;z<48;z++){const mid=(hi+lo)/2;let v=0;for(let i=0;i<NN;i++)v+=items[i].w*(low[i]+mid*diff[i])**2/2;if(v<8*b2*bqq)lo=mid;else hi=mid;}
  const tau=(lo+hi)/2,k0=Float64Array.from(low,(v,i)=>v+tau*diff[i]),dY=Float64Array.from(items,(v,i)=>b2*v.q-k0[i]**2/2);
  const slope=new Float64Array(NN),primitive=new Float64Array(NN);let Y=0,Z=0,avg=0;
  function get(i,y,z){const d=2*y+z*k0[i];return d/Math.sqrt(1+(d/lim)**2);}
  slope[0]=get(0,0,0);for(const {n,r,h} of intervals){
   const w=W*h;for(let j=0;j<ng;j++){let py=Y,pz=Z;for(let k=0;k<ng;k++){py+=w*iw[j][k]*dY[n[k]];pz+=w*iw[j][k]*k0[n[k]];}slope[n[j]]=get(n[j],py,pz);avg+=h*ws[j]*slope[n[j]]/8;}
   for(let j=0;j<ng;j++){Y+=w*ws[j]*dY[n[j]];Z+=w*ws[j]*k0[n[j]];}slope[r]=get(r,Y,Z);
  }
  for(let i=0;i<NN;i++){const y=(items[i].y+4)/8;slope[i]-=avg*30*y*y*(1-y)**2;}
  let u=0;for(const {n,r,h} of intervals){const w=W*h;for(let j=0;j<ng;j++){let v=u;for(let k=0;k<ng;k++)v+=w*iw[j][k]*slope[n[k]];primitive[n[j]]=v;}for(let j=0;j<ng;j++)u+=w*ws[j]*slope[n[j]];primitive[r]=u;}
  if(Math.abs(u)>1e-12||Math.abs(slope[0])>1e-12||Math.abs(slope.at(-1))>1e-9)throw Error("longitudinal clamped primitive");
  return {slope,primitive,avg};
 });
 function ref(x){
  const [a,ap]=amplitude(x),B=x=>new Float64Array(x);
  const ms=B(NN),mu=B(NN),m2=B(NN),ux=B(NN),phase=[];
  for(const cf of nativeTimes){
   let N=0,D=0,Nd=0,Dd=0;
   for(const c of cf)for(const [p,q,w] of quad){const v=T*c*p,h=a*v,si=Math.sin(h),co=Math.cos(h);N+=w*2*Math.sin(h/2)**2;D+=w*q*co;Nd+=w*si*v;Dd-=w*q*si*v;}
   const b=N/D,ba=(Nd-b*Dd)/D,rows=Array(NN),old=Array(NG);let py=0,pz=0,Ay=0,Az=0,U=0;
   for(let j=0;j<NN;j++){const h=items[j],v=T*cf[h.j]*h.p*h.sg,k=a*v,si=Math.sin(k),co=Math.cos(k),lam=1+b*h.q,dl=ba*h.q;
    rows[j]=[b*h.q*co-2*Math.sin(k/2)**2,lam*si,dl*co-lam*si*v,dl*si+lam*co*v];ms[j]+=b*h.q*(2+b*h.q)/48;}
   function record(i,Y,Z,A0,A1,U0){
    const f=rows[i],uy=A0*(1+f[0])+A1*f[1];mu[i]+=uy/48;m2[i]+=uy*uy/48;ux[i]+=U0/48;if(mapIndex[i]>=0)old[mapIndex[i]]=[-ap*U0,Y,Z,-ap*uy,1+f[0],f[1]];return uy;
   }
   record(0,0,0,0,0,0);
   for(const {n,r,h} of intervals){
    const w=W*h;
    const vals=n.map((ix,j)=>{let ay=Ay,az=Az;for(let k=0;k<ng;k++){ay+=w*iw[j][k]*rows[n[k]][2];az+=w*iw[j][k]*rows[n[k]][3];}
     const v=rows[ix],uy=ay*(1+v[0])+az*v[1];mu[ix]+=uy/48;m2[ix]+=uy*uy/48;return uy;});
    for(let j=0;j<ng;j++){const q=w*ws[j],v=rows[n[j]];py+=q*v[0];pz+=q*v[1];Ay+=q*v[2];Az+=q*v[3];U+=q*vals[j];}
    record(r,py,pz,Ay,Az,U);
   }
   phase.push(old);
  }
  return {a,ap,ms,mu,m2,ux,phase};
 }
 function actual(ref,eta){
  const {a,ap,ms,mu,m2,ux}=ref,k=a*T;let maxClose=0,maxRoot=0;
  const result=timed.map(({t,c,g},time)=>{
   const gen=generators[time],isShear=typeof eta==="string",power=eta==="half-shear"?.5:1;
   const sy=Float64Array.from(ms,(_,i)=>isShear?-power*a*ap*T*T*gen.slope[i]:-eta*ap*mu[i]),
    sx=Float64Array.from(ms,(_,i)=>isShear?-power*a*ap*T*T*gen.primitive[i]:-eta*ap*ux[i]);
   const gt=Float64Array.from(ms,(m,i)=>m+ap**2*m2[i]-sy[i]**2);
   const rho=Float64Array.from(gt,v=>Math.sqrt(1+v)),rhodel=Float64Array.from(gt,(m,i)=>m/(rho[i]+1));
   const ey=items.reduce((s,v,i)=>s+v.w*rhodel[i],0)/(k*k);
   const gl=[0,1].map(()=>[0,0]),mass=[0,0];
   for(let i=0;i<NN;i++){const v=items[i],d=v.w*rho[i];mass[v.k]+=d*v.bump;for(let r=0;r<2;r++)gl[v.k][r]+=d*g[r][i];}
   const adj=gl.map((v,j)=>v.map(m=>((j?1:-1)*3*c/194-m)/mass[j])),sc=Math.abs(k*c)<1e-10?1:Math.sin(k*c)/(k*c);
   const l=Float64Array.from(items,(v,i)=>sc*(g[0][i]+adj[v.k][0]*v.bump)),
     dl=Float64Array.from(items,(v,i)=>sc*(g[1][i]+adj[v.k][1]*v.bump)-l[i]);
   let lo=0,hi=1,tau=.5,gap=0;
   for(let z=0;z<45;z++){let e=0,der=0;
    for(let i=0;i<NN;i++){const v=items[i],f=l[i]+tau*dl[i],h=Math.sqrt(1-k*k*f*f),w=v.w*rho[i];e+=w*f*f/(1+h);der+=w*f*dl[i]/h;}
    gap=e-ey;if(Math.abs(gap)<2e-14)break;if(gap<0)lo=tau;else hi=tau;const t=tau-gap/der;tau=t>lo&&t<hi?t:(lo+hi)/2;
   }
   if(Math.abs(gap)>2e-11)throw Error("transverse actual closure");maxRoot=Math.max(maxRoot,Math.abs(gap));
   const vz=Float64Array.from(l,(v,i)=>rho[i]*k*(v+tau*dl[i])),vy=Float64Array.from(l,(v,i)=>{const q=k*(v+tau*dl[i]);return rhodel[i]-rho[i]*q*q/(1+Math.sqrt(1-q*q));});
   const out=Array(NG);let Y=0,Z=0;
   function cap(i){if(mapIndex[i]>=0)out[mapIndex[i]]=[sx[i],Y,Z,sy[i],1+vy[i],vz[i]];}
   cap(0);for(const {n,r,h} of intervals){for(let j=0;j<ng;j++){const w=W*h*ws[j];Y+=w*vy[n[j]];Z+=w*vz[n[j]];}cap(r);}
   maxClose=Math.max(maxClose,Math.abs(Y),Math.abs(Z));return out;
  });
  return {result,maxClose,maxRoot};
 }
 const norms=(E,F,G,g)=>{const [e,f,z]=g,r=f/e,L=z-f*r,ee=(E-e)/e,ff=((F-f)-r*(E-e))/Math.sqrt(e*L),gg=((G-z)-2*r*(F-f)+r*r*(E-e))/L;
  return [(Math.abs(ee+gg)+Math.hypot(ee-gg,2*ff))/2,Math.abs(ee),Math.abs(ff),Math.abs(gg),Math.abs(G-z)/z];};
 const dots=(l,m,r)=>{const V=[1+(r[0]-l[0])/(2*dx),(r[1]-l[1])/(2*dx),(r[2]-l[2])/(2*dx)],U=m.slice(3);return [V.reduce((a,v)=>a+v*v,0),V.reduce((a,v,i)=>a+v*U[i],0),U.reduce((a,v)=>a+v*v,0)];};
 const modes=[0,1,"half-shear","shear"],obsEta=modes.map(eta=>({eta,top:[0,0,0,0,0],site:[],maxClose:0,maxRoot:0}));let refGram=0;
 for(let ix=0;ix<nx;ix++){
  const x=.111+.309*(ix+.37)/nx,refD=[-1,0,1].map(z=>ref(x+dx*z)),g=Array.from({length:NG},()=>[0,0,0]);
  for(let j=0;j<48;j++)for(let i=0;i<NG;i++){const z=dots(...refD.map(v=>v.phase[j][i]));for(let k=0;k<3;k++)g[i][k]+=z[k]/48;}
  for(let i=0;i<NG;i++)refGram=Math.max(refGram,Math.abs(g[i][2]-(1+refD[1].ms[obsKeys[i]]+refD[1].ap**2*refD[1].m2[obsKeys[i]])));
  for(const o of obsEta){
   const aa=refD.map(v=>actual(v,o.eta));o.maxClose=Math.max(o.maxClose,...aa.map(v=>v.maxClose));o.maxRoot=Math.max(o.maxRoot,...aa.map(v=>v.maxRoot));
   for(let j=0;j<nt;j++)for(let i=0;i<NG;i++){const z=dots(...aa.map(v=>v.result[j][i])),obs=norms(...z,g[i]);obs.forEach((v,k)=>{if(v>o.top[k]){o.top[k]=v;o.site[k]=[x,W*obsY[i],timed[j].t];}});}
  }
 }
 return {nx,nt,ng,dx,material:NG,integrationIntervals:intervals.length,referenceGCheck:refGram,rows:obsEta};
}
function start(nx,nt,ng,dx){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=(n,h)=>{const s=fs.readFileSync(path.join(__dirname,n),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==h)throw Error("different physical source "+n);return s;};
 const strip=read("3f95_strong_packet_strip.cjs","823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1"),co=read("3f95_strong_unequal_packet_cooriented_first_moment.cjs","4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2");
 const P=Function("module","require",strip+"\nreturn {gauss,packet};")({},{}),model=Function("module","require",co.replaceAll(".275+.285*c","3*c/194")+"\nreturn {materialGrid,angularWing,smoothWingFactory};")({},{});
 const four=read("3f95_strong_unequal_packet_fourth.cjs","c7e5ca068694f2c90af76240aafad37631b3d94cb85baeceb3681f0dc4489b21"),line='return Function("module","require",body+"\\nreturn fourth;")({},undefined)(core);';
 if(four.split(line).length!==2)throw Error("native taper hook");
 const core=Function("require","module","__dirname",four.replace(line,"return core;")+"\nreturn build;")(require,{},__dirname)();
 const M=Function("module","require",core+"\nreturn x=>ajet(q(BigInt(Math.round(x*1e12)),10n**12n)).map(v=>bigN(v[0]));")({},{});
 return observe(P,model,M,nx,nt,ng,dx);
}
if(typeof module!=="undefined")module.exports={start,observe};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(start(...process.argv.slice(2).map(Number))));
