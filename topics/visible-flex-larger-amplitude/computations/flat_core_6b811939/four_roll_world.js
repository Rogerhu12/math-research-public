'use strict';
/* Spatial embedding and metric of the period-reconstructed annulus. Each
 * longitude is an actual curve in R^3. The horizontal tangent integration
 * enforces qq for the continuum circle; remaining components are measured.
 * This audit reports the open bridge and its limiting jets separately.
 */
const I=require('./four_roll_receiver'),P=require('./four_roll_positive_port'),
 B=require('./four_roll_bridge');
function heightProvider(cap,input,coeff,nrad,J,physical){
 const rho=input.span||input.rho,inner=input.rho,coll=I.collar(input),old=I.oldPolar(input);
 function geo(r){let lo=0,hi=.2;for(let j=0;j<54;j++){let mid=(lo+hi)/2;if(old(mid).r<r)lo=mid;else hi=mid;}return old((lo+hi)/2);}
 return function(r){let t=(r-inner)/rho,G=coll(r),o=geo(r),h=B.poly(t,[0,0,0,0,35,-84,70,-20]),u=r/rho;
   let H=B.gauss(x=>coll(x).w,inner,r),H0=B.gauss(x=>{let a=geo(x);return a.sin/a.p;},0,r);
   let base=[H,G.w,0,G.w?G.Er/(2*G.w):0,0,0],oldv=[H0,o.sin/o.p,0,r*o.K/(o.sin*o.p**3),0,0],port=P.wrap(cap,r,48);
   const sc=[rho*rho,rho,rho*rho,1,rho,rho*rho];
   return q=>{let p=port(q),dif=[p.z,p.zr,p.zq,p.zrr,p.zrq,p.zqq].map((z,i)=>(z-oldv[i])/sc[i]);
     let roll=B.rollJet(r,q,input).map((z,i)=>z/sc[i]),right=B.lift(h,dif),left=B.lift([1-h[0],-h[1],-h[2]],roll);
     const bs=B.features(t,q,nrad,J);if(physical)for(let axis of physical.axes)for(let j=0;j<=physical.deg;j++)
       bs.push(B.lift([1-h[0],-h[1],-h[2]],B.rollBasisJet(r,q,input,axis,j,physical.deg).map((v,i)=>v/sc[i])));
     let val=base.map((v,i)=>v+sc[i]*(left[i]+right[i]));for(let b=0;b<bs.length;b++)for(let j=0;j<6;j++)val[j]+=sc[j]*bs[b][j]*coeff[b];
     return val;
   };
 };
}
// A real Fourier primitive of the sampled periodic field, with zero mean.
// For r=constant the two horizontal derivatives have half-turn antisymmetry.
function fourier(Q){let co=[],si=[];for(let j=0;j<Q;j++){co.push(Math.cos(2*Math.PI*j/Q));si.push(Math.sin(2*Math.PI*j/Q));}
 return function primitive(v){let f=new Float64Array(Q);for(let k=1;k<Q/2;k++){let a=0,b=0;
  for(let j=0;j<Q;j++){let i=j*k%Q;a+=v[j]*co[i];b+=v[j]*si[i];}
  a*=2/(Q*k);b*=2/(Q*k);for(let j=0;j<Q;j++){let i=j*k%Q;f[j]+=a*si[i]-b*co[i];}}
  return f;};}
function ring(height,r,Q,primitive){
 let z=Array.from({length:Q},(_,j)=>height(j*2*Math.PI/Q)),a=z.map(v=>{let k=v[1],p=v[2]/r,u=v[5]/r,d=1-p*p,B=d+k*u;
   if(!(d>0&&B>0))throw Error('nonpositive connection numerator');return {k,p,d,B};});
 function dangle(e){return a.map(b=>b.B/(b.d*Math.sqrt(e*b.d-b.k*b.k)));}
 let lo=Math.max(...a.map(b=>b.k*b.k/b.d))+1e-14,hi=2;
 function f(e){return dangle(e).reduce((v,w)=>v+w,0)/Q-1;}
 if(!(f(lo)>0))throw Error('period lower bracket');while(f(hi)>0)hi*=2;
 for(let j=0;j<50;j++){let m=(lo+hi)/2;if(f(m)>0)lo=m;else hi=m;}
 let E=(hi+lo)/2,ph=primitive(dangle(E)),vx=[],vy=[];
 for(let j=0;j<Q;j++){let angle=ph[j]+j*2*Math.PI/Q,s=r*Math.sqrt(a[j].d);vx.push(-s*Math.sin(angle));vy.push(s*Math.cos(angle));}
 let X=primitive(vx),Y=primitive(vy);return {E,F:z.map((v,i)=>[X[i],Y[i],v[0]])};
}
// Actual physical end charts. Each correction vanishes identically at the
// opposite boundary through three radial derivatives. Subtracting the same
// discrete reconstruction of the reference guarantees C^2 welding for every
// material angle, including angles between quadrature nodes.
function correctedRing(cap,input,coeff,nr,J,p,r,Q,primitive,values,steps=48){
 const rho=input.rho,span=input.span||rho,t=(r-rho)/span,h=t**4*(35+t*(-84+t*(70-20*t)));
 if(input.kx||input.ky||p.axes.join(',')!=='x')throw Error('single x-roll correction');
 const boundary=nr*(J+1)+1,k=coeff.slice(boundary),cut=p.cut,deg=p.deg;
 const half=x=>k.reduce((s,v,i)=>s+v*B.integralRoll(x,rho,cut,i,deg)[1],0);
 function cx(x){
  let b=rho*(1-cut),a=rho*cut,hi=Math.abs(x),s=0,l=0;
  for(let u of [a,a+b*.025,a+b*.975,a+b*1.025,hi]){
   u=Math.min(u,hi);if(u>l)s+=B.gauss(f=>{let v=half(f);if(!(Math.abs(v)<1))throw Error('core slope');return Math.sqrt(1-v*v);},l,u);
   l=u;if(l===hi)break;
  }return Math.sign(x)*s;
 }
 const port=P.wrap(cap,r,steps,true),qs=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),
  cc=qs.map(q=>{let z=[0,0,0,0,0,0];for(let i=0;i<k.length;i++){
    let a=B.rollBasisJet(r,q,input,'x',i,deg);for(let j=0;j<6;j++)z[j]+=k[i]*a[j];}
    return {z,xy:[cx(r*Math.cos(q)),r*Math.sin(q)]};}),
  pc=qs.map(q=>port(q)),old=pc.map(z=>[z.z,z.zr,z.zq,z.zrr,z.zrq,z.zqq]);
 function sampled(v){return q=>v[Math.round(q*Q/(2*Math.PI))%Q];}
 const raw=ring(values,r,Q,primitive),hcore=ring(sampled(cc.map(x=>x.z)),r,Q,primitive),
   hout=ring(sampled(old),r,Q,primitive);let correction=0,rawEdge=0,coreEdge=0;
 for(let i=0;i<Q;i++)for(let j=0;j<2;j++){
  let dc=cc[i].xy[j]-hcore.F[i][j],do_=pc[i].cart[j][0]-hout.F[i][j],v=(1-h)*dc+h*do_;
  correction=Math.max(correction,Math.abs(v));rawEdge=Math.max(rawEdge,Math.abs(do_));
  coreEdge=Math.max(coreEdge,Math.abs(dc));raw.F[i][j]+=v;
 }
 return {...raw,correction,rawEdge,coreEdge,
   edgeJac:pc[0].cart.map(x=>x.slice(1)),translation:raw.F[0][2]-pc[0].z};
}
// Freeze ONE literal radial profile E from ONE supplied height family.
 // The numerical angular quadrature can be refined while keeping its integrand.
function freeze(cap,input,coef,m,j,p,Q=160){
 const get=heightProvider(cap,input,coef,m,j,p),cache=new Map();
 return function(r){
  if(cache.has(r))return cache.get(r);const h=get(r),a=[];
  for(let k=0;k<Q;k++){let z=h((k+.5)*Math.PI/(2*Q)),v=z[2]/r,d=1-v*v,b=d+z[1]*z[5]/r;
   if(!(d>0&&b>0))throw Error('frozen target rank');a.push([d,b/d,z[1]*z[1]]);}
  const f=E=>a.reduce((v,[d,b,kk])=>v+b/Math.sqrt(E*d-kk),0)/Q-1;
  let lo=Math.max(...a.map(v=>v[2]/v[0]))+1e-14,hi=Math.max(2,lo*2);
  if(!(f(lo)>0))throw Error('frozen lower bracket');while(f(hi)>0)hi*=2;
  for(let k=0;k<58;k++){let md=(lo+hi)/2;if(f(md)>0)lo=md;else hi=md;}
  let e=(lo+hi)/2;cache.set(r,e);return e;
 };
}
function dot(a,b){return a.reduce((v,z,i)=>v+z*b[i],0);}
function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
function audit(cap,input,coef,nrad,J,physical,Q=128,N=72,correct=true){
 let get=heightProvider(cap,input,coef,nrad,J,physical),primitive=fourier(Q),rho=input.rho,dr=(input.span||rho)/N,dq=2*Math.PI/Q,body=[];
 for(let i=0;i<=N;i++){let r=rho+i*dr;body.push(correct?correctedRing(cap,input,coef,nrad,J,physical,r,Q,primitive,get(r)):ring(get(r),r,Q,primitive));}
 let gram=0,curvature=0,minCross=Infinity,rows=[0,0,0];
 for(let i=2;i<=N-2;i++){let r=rho+i*dr,E=physical.frozenE?physical.frozenE(r):body[i].E;
 for(let j=0;j<Q;j++){
  function F(a,b){return body[i+a].F[(j+b+Q)%Q];}
  let f=F(0,0),drf=[],dqf=[],rr=[],qq=[],rq=[];
  for(let k=0;k<3;k++){drf[k]=(F(-2,0)[k]-8*F(-1,0)[k]+8*F(1,0)[k]-F(2,0)[k])/(12*dr);
   dqf[k]=(F(0,-2)[k]-8*F(0,-1)[k]+8*F(0,1)[k]-F(0,2)[k])/(12*dq);
   rr[k]=(-F(-2,0)[k]+16*F(-1,0)[k]-30*f[k]+16*F(1,0)[k]-F(2,0)[k])/(12*dr*dr);
   qq[k]=(-F(0,-2)[k]+16*F(0,-1)[k]-30*f[k]+16*F(0,1)[k]-F(0,2)[k])/(12*dq*dq);
   let cc=[1,-8,0,8,-1],s=0;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)s+=cc[a+2]*cc[b+2]*F(a,b)[k];rq[k]=s/(144*dr*dq);}
  let ee=dot(drf,drf),ff=dot(drf,dqf),gg=dot(dqf,dqf),d=ee*gg-ff*ff,raw=cross(drf,dqf),nu=raw.map(e=>e/Math.sqrt(d));
  let er=ee/E-1,fg=ff/(r*Math.sqrt(E)),gr=gg/(r*r)-1,l=dot(rr,nu),m=dot(rq,nu),n=dot(qq,nu),
    h=(gg*l+ee*n-2*ff*m)/(2*d),k=(l*n-m*m)/d;
  gram=Math.max(gram,Math.abs((er+gr)/2)+Math.hypot((er-gr)/2,fg));
  rows[0]=Math.max(rows[0],Math.abs(er));rows[1]=Math.max(rows[1],Math.abs(fg));rows[2]=Math.max(rows[2],Math.abs(gr));
  curvature=Math.max(curvature,Math.abs(h)+Math.sqrt(Math.max(0,h*h-k)));minCross=Math.min(minCross,Math.sqrt(d)/r);}}
 return {Q,N,corrected:correct,maxWorldCorrection:Math.max(...body.map(v=>v.correction||0)),outerChartCorrection:body[N].rawEdge||0,coreChartCorrection:body[0].coreEdge||0,exteriorVerticalShift:body[N].translation,interiorStations:N-3,gram,rows,curvature,minCross,angularClosure:'separate mean-zero periodic primitives',edges:[body[0].E,body[N].E]};
}
if(typeof module!=='undefined')module.exports={heightProvider,fourier,ring,correctedRing,freeze,audit};
