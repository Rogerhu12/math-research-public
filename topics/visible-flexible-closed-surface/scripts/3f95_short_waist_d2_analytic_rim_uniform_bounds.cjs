'use strict';

const prefix=require('./3f95_root_material_margin_d2_prefix.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');
const bits=new DataView(new ArrayBuffer(8));
function up(x) {
  if(x===0)return Number.MIN_VALUE;
  bits.setFloat64(0,x);bits.setBigUint64(0,bits.getBigUint64(0)+(x>0?1n:-1n));return bits.getFloat64(0);
}
const dn=x=>-up(-x), pt=x=>[x,x], add=(a,b)=>[dn(a[0]+b[0]),up(a[1]+b[1])],
  neg=a=>[-a[1],-a[0]], sub=(a,b)=>add(a,neg(b)),abs=a=>Math.max(-a[0],a[1]);
function mul(a,b){
  const u=a[0]*b[0],v=a[0]*b[1],w=a[1]*b[0],x=a[1]*b[1];
  return [dn(Math.min(u,v,w,x)),up(Math.max(u,v,w,x))];
}
function div(a,b){if(!(b[0]>0))throw Error('nonpositive interval divisor');return mul(a,[dn(1/b[1]),up(1/b[0])]);}
const pi=[3.141592653589793,3.1415926535897936];
function trig(x) {
  const center=(x[0]+x[1])/2, q=Math.round(center/(Math.PI/2));
  const a=sub(pt(center),mul(pt(q/2),pi));
  if(abs(a)>.8)throw Error('argument reduction');
  const a2=mul(a,a);let s=pt(1),c=pt(1);
  // Degrees <=25 and <=24. The common absolute truncation error on
  // |a|<=0.8 is < 1/25! < 7e-26 by Taylor's theorem.
  for(let k=12;k>=1;k--){
    s=sub(pt(1),div(mul(a2,s),pt((2*k)*(2*k+1))));
    c=sub(pt(1),div(mul(a2,c),pt((2*k-1)*(2*k))));
  }
  s=mul(s,a);const rad=up(Math.max(up(center-x[0]),up(x[1]-center))+7e-26);
  const wrap=v=>add(v,[-rad,rad]);
  return [wrap([s,c,neg(s),neg(c)][(q%4+4)%4]),wrap([c,neg(s),neg(c),s][(q%4+4)%4])];
}
function series(order){
  const K=x=>[x,...Array.from({length:order},()=>pt(0))];
  const plus=(a,b)=>a.map((v,i)=>add(v,b[i])), minus=(a,b)=>a.map((v,i)=>sub(v,b[i]));
  const scale=(a,c)=>a.map(x=>mul(x,c));
  function prod(a,b){return a.map((_,k)=>{
    let v=pt(0);for(let i=0;i<=k;i++)v=add(v,mul(a[i],b[k-i]));return v;
  });}
  function ratio(a,b){const out=[];for(let k=0;k<=order;k++){
    let v=a[k];for(let i=1;i<=k;i++)v=sub(v,mul(b[i],out[k-i]));out.push(div(v,b[0]));
  }return out;}
  function sincos(a){
    const [s0,c0]=trig(a[0]),s=[s0],c=[c0];
    for(let k=1;k<=order;k++){
      let v=pt(0),w=pt(0);
      for(let j=1;j<=k;j++){const p=mul(pt(j),a[j]);v=add(v,mul(p,c[k-j]));w=sub(w,mul(p,s[k-j]));}
      s.push(div(v,pt(k)));c.push(div(w,pt(k)));
    }
    return [s,c];
  }
  return {K,plus,minus,scale,prod,ratio,sincos};
}
function difference(body, f, K, angle, half, order, second=false) {
  const {K:zero,plus,minus,scale,prod,ratio,sincos}=series(order);
  const theta=zero(angle);if(order)theta[1]=half;
  let u=theta,h=zero(pt(f)),hp=zero(pt(0)),rho=h,rp=hp,rpp=hp;
  body.c.forEach((v,i)=>{
    const k=2*i+2, [s,c]=sincos(scale(theta,pt(k)));
    const a=pt(v), g=div(neg(a),pt(k*k-1));
    u=plus(u,scale(s,div(a,mul(pt(k),pt(f)))));
    h=plus(h,scale(c,g));hp=minus(hp,scale(s,mul(pt(k),g)));
    rho=plus(rho,scale(c,a));rp=minus(rp,scale(s,mul(pt(k),a)));rpp=minus(rpp,scale(c,mul(pt(k*k),a)));
  });
  const [s,c]=sincos(theta);
  // W=391/160 is rational, while its JavaScript representation is rounded.
  const exactA=neg(mul(mul(div(pt(391),pt(160)),div(pt(391),pt(160))),pt(K)));
  const rpr=ratio(rp,rho),aF=mul(exactA,pt(f));
  const data=[
    [minus(prod(h,c),prod(hp,s)),plus(prod(h,s),prod(hp,c))],
    [scale(s,pt(-f)),scale(c,pt(f))],
    [scale(prod(rho,c),exactA),scale(prod(rho,s),exactA)],
    [scale(minus(prod(rpr,c),s),aF),scale(plus(prod(rpr,s),c),aF)]
  ];
  if (second) {
    const r2=prod(rho,rho),ar=scale(ratio(zero(pt(1)),rho),neg(mul(pt(f),pt(f))));
    data.push([prod(ar,c),prod(ar,s)]);
    const l=scale(ratio(minus(minus(rpp,rho),prod(rp,rpr)),r2),mul(aF,pt(f)));
    const t=scale(ratio(rp,r2),mul(aF,pt(f)));
    data.push([minus(prod(l,c),prod(t,s)),plus(prod(l,s),prod(t,c))]);
  }
  for(let k=1;k<body.rows[0][0][0].length;k+=2) {
    const [sk,ck]=sincos(scale(u,pt(k)));
    for(const [l,r] of [[0,0],[2,2]]){
      const cx=pt(body.rows[0][0][r][k]),cy=pt(body.rows[0][1][r][k]);
      data[l][0]=minus(data[l][0],scale(ck,cx));data[l][1]=minus(data[l][1],scale(sk,cy));
      data[l+1][0]=plus(data[l+1][0],scale(sk,mul(pt(k),cx)));
      data[l+1][1]=minus(data[l+1][1],scale(ck,mul(pt(k),cy)));
      if(second){const q=r===0?4:5;data[q][0]=plus(data[q][0],scale(ck,mul(pt(k*k),cx)));data[q][1]=plus(data[q][1],scale(sk,mul(pt(k*k),cy)));}
    }
  }
  return data;
}
function bound(body,N=512,order=4,second=false) {
  if(!Number.isSafeInteger(N)||N<16||!Number.isSafeInteger(order)||order<2)throw Error('angular mesh');
  const f=1.4946461230302153,K=-.6032701818743864;
  const half=div(pi,pt(4*N)), maxima=Array(second?6:4).fill(0);
  for(let i=0;i<N;i++){
    const center=mul(pt(2*i+1),half),box=add(center,[-half[1],half[1]]);
    const val=difference(body,f,K,center,half,order-1,second),rem=difference(body,f,K,box,half,order,second);
    for(let j=0;j<maxima.length;j++){
      const m=val[j].map((a,k)=>a.reduce((s,c)=>up(s+abs(c)),abs(rem[j][k][order])));
      const sq=add(mul(pt(m[0]),pt(m[0])),mul(pt(m[1]),pt(m[1])));
      maxima[j]=Math.max(maxima[j],up(Math.sqrt(sq[1])));
    }
  }
  return {f,K,N,order,quarter:[0,'pi/2'],maxima};
}

function gramBound(body,N=256,order=4) {
  const out=bound(body,N,order),[p,u,a,au]=out.maxima;
  // Smoothstep H0 has peak derivative 15/8. The right second-trace
  // polynomial h2=x^3(1-x)^2/2 has h2<=.01728; its derivative
  // is x^2(1-x)(3-5x)/2. Bound the latter over 1024 closed cells.
  let b2=0,d2=0,d1=0;
  for(let i=0;i<1024;i++){
    const x=[i/1024,(i+1)/1024],y=sub(pt(1),x),x2=mul(x,x),x3=mul(x2,x);
    b2=Math.max(b2,abs(mul(pt(.5),mul(x3,mul(y,y)))));
    d2=Math.max(d2,abs(mul(pt(.5),mul(mul(x2,y),sub(pt(3),mul(pt(5),x))))));
    // h1=-4x^3+7x^4-3x^5 is the first-trace polynomial at the right.
    d1=Math.max(d1,abs(mul(x2,sub(mul(pt(28),x),add(pt(12),mul(pt(15),x2))))));
  }
  const width=5/16;
  // The stored rational seam W and its binary approximation differ
  // by < 5e-16. This first-trace discrepancy is constant in angle.
  const dv=add(add(mul(div(pt(15/8),pt(width)),pt(p)),mul(mul(pt(width),pt(d2)),pt(a))),mul(pt(d1),pt(5e-16)))[1];
  const du=add(pt(u),mul(mul(pt(width*width),pt(b2)),pt(au)))[1];
  const wmin=div(pt(133),pt(80)); // 1.25*(2*(1-5/16)-9/200)
  const fmin=div(pt(28),pt(25)); // r=1.12+.75y+b y^6, y>=0, b>-.39
  const v=div(pt(dv),wmin),w=div(pt(du),fmin);
  const norm=up(Math.sqrt(add(mul(v,v),mul(w,w))[1]));
  const prior=5.987502e-7; // upward of the registered original R443 bound.
  const cross=mul(pt(2*norm),pt(up(Math.sqrt(add(pt(1),pt(prior))[1]))));
  const combined=add(add(pt(prior),cross),mul(pt(norm),pt(norm)))[1];
  return {...out,width,b2,d2,d1,radialError:dv,angularError:du,frameError:norm,
    originalR443Upper:prior,repairedWholeAnnulusUpper:combined};
}

module.exports={bound,gramBound, fp:{up,dn,pt,add,sub,neg,mul,div,abs,trig}};
if(require.main===module){
 const body=prefix.build(), coeff=observer.coefficientDigest(body);
 if(coeff!==prefix.registered)throw Error('archive SHA');
 console.log(JSON.stringify({coeff,...gramBound(body,Number(process.argv[2]||256),Number(process.argv[3]||4))}));
}
