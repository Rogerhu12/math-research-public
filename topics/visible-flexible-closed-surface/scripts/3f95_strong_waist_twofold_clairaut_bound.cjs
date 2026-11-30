"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const cuffPath=path.join(__dirname,"3f95_r262_waist_dual_harmonic_cuff.cjs");
const rawPath=path.join(__dirname,"3f95_strong_waist_twofold_material_orbit.cjs");
const sha=f=>crypto.createHash("sha256").update(fs.readFileSync(f)).digest("hex");
if(sha(cuffPath)!=="13e5d4d034e4d96eda0391a9e1e3bd91ad0dd4d2bc76bbcc631b9cf4d70c48a7")
  throw Error("different analytic cuff");
const cuff=require(cuffPath);
if(sha(rawPath)!==cuff.PARENT_SHA)throw Error("different directed arithmetic");
const K=cuff.kernel(fs.readFileSync(rawPath,"utf8"));
const {S,q,add,sub,times,over,sqrt,sine,atanInv}=K;
const pi=sub(times(q(16),atanInv(5)),times(q(4),atanInv(239)));
const one=q(1),zero=q(0),half=over(pi,q(2)),delta=q(9,200);
const neg=a=>[-a[1],-a[0]];
const abs=a=>a[0]>=0n?a:a[1]<=0n?neg(a):[0n,(-a[0]>a[1]?-a[0]:a[1])];
const sq=a=>times(abs(a),abs(a));
const div=(a,b)=>times(a,over(one,b));
const fmt=a=>a.map(String);
function power(x,p){let y=one;for(let i=0;i<p;i++)y=times(y,x);return y;}
function sinOn(a) {
  const point=t=>t<0n?neg(sine([-t,-t])):sine([t,t]);
  if(a[0]>=-half[0] && a[1]<=half[0])return [point(a[0])[0],point(a[1])[1]];
  if(a[0]<-pi[1]||a[1]>pi[1])throw Error("outside sine reduction");
  if(a[1]<=-half[1])return [point(a[1])[0],point(a[0])[1]];
  if(a[0]>=half[1])return [point(a[1])[0],point(a[0])[1]];
  if(a[0]>=0n)return [point(a[0])[0]<point(a[1])[0]?point(a[0])[0]:point(a[1])[0],S];
  if(a[1]<=0n)return neg(sinOn(neg(a)));
  throw Error("unhandled trig interval");
}
function acosLower(z){
  let a=0n,b=pi[1];
  for(let i=0;i<70;i++){
    const m=(a+b)/2n;
    if(sinOn(sub(half,[m,m]))[0]>z[1])a=m;else b=m;
  }
  return [a,a];
}
function integrals(n){
  const panels=[];
  for(const [a,b,first] of [[zero,delta,true],[delta,one,false]]){
    const dt=div(sub(b,a),q(n));
    for(let i=0;i<n;i++){
      const v=[add(a,times(q(i),dt))[0],add(a,times(q(i+1),dt))[1]];
      const w=sqrt(sub(q(2),sq(v))),y=times(v,w);
      const rr=add(sub(one,times(q(3,4),y)),times(q(1,5),power(y,6)));
      const dy=div(times(q(2),sub(one,sq(v))),w);
      const dr=times(add(q(-3,4),times(q(6,5),power(y,5))),dy);
      let fp;
      if(first){
        const t=div(v,delta);fp=times(times(q(2),delta),times(power(t,4),add(sub(q(5,2),times(q(3),t)),sq(t))));
      }else fp=sub(times(q(2),v),delta);
      const speed=sqrt(add(sq(dr),sq(times(q(5,4),fp))));
      panels.push([sq(rr),times(times(q(2),dt),speed)]);
    }
  }
  return c=>{
    let L=zero,U=zero;
    for(const [g,ds] of panels){
      const dl=div(ds,sqrt(sub(one,div(sq(c),g))));
      L=add(L,dl);U=add(U,div(times(c,dl),g));
    }
    return [U,L];
  };
}
function shape(n,k){
  // Integrate one quadrant of gamma. For z the mean-centered basepoint is
  // minus half this increasing quarter excursion. Horizontal y(0)=0.
  let rho=zero,z=zero;
  const sn=Array.from({length:n+1},(_,i)=>sinOn(times(half,q(i,n))));
  const step=div(half,q(n));
  for(let i=0;i<n;i++){
    const cx=[sn[n-i-1][0],sn[n-i][1]],sx=[sn[i][0],sn[i+1][1]];
    const s=times(q(2),times(sx,cx)),c=sub(sq(cx),sq(sx));
    const v=times(s,sub(q(129,400),times(q(3,100),sq(s))));
    const d=times(c,add(q(93,200),times(q(9,50),sq(c))));
    const Z=sinOn(v),C=sqrt(sub(one,sq(Z))),w=sqrt(add(sq(C),sq(d)));
    rho=add(rho,times(step,times(cx,times(C,w))));
    z=add(z,times(step,times(Z,w)));
  }
  return [div(times(q(51,50),rho),k),div(times(q(51,100),z),k)];
}
function run(n=8192){
  const data=cuff.run(4096,K),k=data.mean_k.map(BigInt),lam=data.lambda.map(BigInt);
  const [rho,gz]=shape(n,k);
  const paths=integrals(n);
  // Angular advance is strictly increasing in positive Clairaut momentum.
  // Bracket its unique pi/2 value by rational endpoints.
  const lo=q(1294,10000), hi=q(1298,10000);
  const [ul]=paths(lo),[uh]=paths(hi);
  if(ul[1]>=half[0]||uh[0]<=half[1])throw Error("Clairaut angle bracket unresolved");
  const constant=[lo[0],hi[1]], [,L]=paths(constant);
  const d=q(129,200),den=times(k,sqrt(add(one,sq(d))));
  const er=div(sub(one,times(lam,d)),den),ez=div(add(lam,d),den);
  const r=sub(rho,times(q(1,50),er));
  const h=times(q(5,4),add(sub(one,delta),times(q(2,7),sq(delta))));
  const hh=sub(h,q(1,5));
  const z=sub(add(hh,times(q(1,50),ez)),gz);
  // w=(-1,-1,-8)/sqrt(66). True initial and final cosines agree by the
  // quarter-turn. cos(u)=0 gives material U=(-1,0,0) at the upper end.
  const k0=q(267,100),norm=sqrt(q(66)),rad=sqrt(sub(one,sq(constant)));
  const co=div(add(constant,times(rad,sub(er,times(q(8),ez)))),norm);
  const projection=div(add(times(q(2),r),times(q(16),z)),norm);
  const budget=times(q(2),sub(acosLower(co),sqrt(sub(one,sq(co)))));
  if(times(L,k0)[0]<=times(q(2),pi)[1])throw Error("overlapping endpoint layers");
  const slack=sub(sub(L,div(budget,k0)),projection);
  if(slack[1]>=0n)throw Error("inconclusive");
  const lower=div(budget,sub(L,projection));
  // Starting at -1/5, d(chord·w)/d(half-height)=16/sqrt(66).
  const hlimit=add(q(-1,5),div(times(slack,norm),q(16)));
  return {scale:String(S),panels:n,clairaut_momentum:fmt(constant),angular_brackets:[fmt(ul),fmt(uh)],
    length:fmt(L),gamma_y:fmt(rho),gamma_z:fmt(gz),projection:fmt(projection),end_cos:fmt(co),
    slack:fmt(slack),necessary_K_above:String(lower[0]),necessary_halfshift_below:String(hlimit[1])};
}
if(require.main===module) console.log(JSON.stringify(run(Number(process.argv[2]||8192))));
module.exports={run};
