"use strict";
// Run with Node.js. All numerical comparisons use outward-rounded dyadic intervals.
function certify() {
  const scale = 1n << 80n;
  function floor(a,b) { return a>=0n ? a/b : -((-a+b-1n)/b); }
  function ceil(a,b) { return -floor(-a,b); }
  function frac(n,d=1) { const a=BigInt(n)*scale, b=BigInt(d); return [floor(a,b),ceil(a,b)]; }
  function add(a,b) { return [a[0]+b[0],a[1]+b[1]]; }
  function neg(a) { return [-a[1],-a[0]]; }
  function sub(a,b) { return add(a,neg(b)); }
  function mul(a,b) {
    const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
    return [floor(v.reduce((x,y)=>x<y?x:y),scale),ceil(v.reduce((x,y)=>x>y?x:y),scale)];
  }
  function divideInt(a,n) { return [floor(a[0],BigInt(n)),ceil(a[1],BigInt(n))]; }
  const O=frac(0), I=frac(1), dt=frac(1,128), span=[0n,dt[1]];
  const beta=frac(65,64), alpha2=frac(81,64);
  function test(ok,msg) { if(!ok) throw Error(msg); }
  function gt(a,b) { return a[0]>b[1]; }
  function lt(a,b) { return a[1]<b[0]; }
  function pow(a,n) { let r=I;for(let j=0;j<n;j++)r=mul(r,a);return r; }
  function conv(a,b,j) { let v=O;for(let n=0;n<=j;n++)v=add(v,mul(a[n],b[j-n]));return v; }
  // Coordinates are tanh x, h, h', y, y', v=1/y, and z.
  function coeff(state,order) {
    const c=state.map(u=>[u]), sech=[], kY=[], v2=[];
    for(let j=0;j<order;j++) {
      sech.push(sub(j===0?I:O,conv(c[0],c[0],j)));
      kY.push(sub(j===0?I:O,mul(beta,sech[j])));
      v2.push(conv(c[5],c[5],j));
      const f=[sech[j],c[2][j],divideInt(conv(sech,c[1],j),4),c[4][j],
        conv(kY,c[3],j),neg(conv(c[4],v2,j)),v2[j]];
      for(let i=0;i<c.length;i++)c[i].push(divideInt(f[i],j+1));
    }
    return c;
  }
  function horner(a,x) { let v=a[a.length-1];for(let j=a.length-2;j>=0;j--)v=add(a[j],mul(x,v));return v; }
  const order=9, M=[3,1,2,20,20,40,4].map(v=>frac(v));
  let Y=[O,I,O,I,O,I,O], zOne, zThreeHalves;
  for(let step=0;step<512;step++) {
    const W=Y.map((y,i)=>add(y,[-mul(dt,M[i])[1],mul(dt,M[i])[1]]));
    const rhs=coeff(W,1).map(a=>a[1]);
    rhs.forEach((a,i)=>test(a[0]>-M[i][1] && a[1]<M[i][1],"Picard bound at "+step+"/"+i));
    const c=coeff(Y,order-1), rem=coeff(W,order);
    for(let i=0;i<c.length;i++)c[i].push(rem[i][order]);
    const B=c.map(a=>horner(a,span));
    const [t,h,H,y,Yp,v,z]=B;
    test(gt(y,O)&&gt(h,O)&&gt(v,O),"positivity");
    const q=sub(I,mul(alpha2,sub(I,pow(t,2))));
    const U=sub(mul(h,Yp),mul(H,y)), den=add(I,pow(U,2));
    test(gt(den,O),"positive denominator");
    test(lt(mul(h,v),frac(11,10)),"radius");
    test(lt(z,frac(181,100)),"compact height");
    test(lt(pow(y,2),mul(frac(36,25),mul(pow(h,2),den))),"parallel curvature");
    test(lt(mul(pow(q,2),mul(pow(h,2),pow(y,6))),mul(frac(49,16),pow(den,3))),"meridian curvature");
    if(step<192)test(lt(mul(frac(1936,2500),den),I),"central axial tangent");
    Y=c.map(a=>horner(a,dt));
    if(step+1===128) {
      zOne=Y[6];
      test(gt(sub(mul(Y[1],Y[4]),mul(Y[2],Y[3])),O),"positive Wronskian at one");
      test(gt(sub(I,mul(alpha2,sub(I,pow(Y[0],2)))),O),"positive q at one");
    }
    if(step+1===192)zThreeHalves=Y[6];
  }
  test(gt(sub(zThreeHalves,zOne),frac(37,100)),"height separation");
  const [t,h,H,y,Yp,v,z]=Y;
  test(gt(t,frac(99,100))&&gt(h,frac(9,5))&&gt(y,frac(10)),"tail initial values");
  test(gt(Yp,mul(frac(9,10),y))&&lt(H,mul(frac(1,5),h))&&gt(H,O),"tail slopes");
  test(lt(add(z,frac(1,180)),frac(181,100)),"whole height");
  return {ok:true,steps:512,order:9,denominatorBits:80,radiusMax:"11/10",
    absHeightMax:"181/100",parallelCurvatureMax:"6/5",meridianCurvatureMax:"7/4",
    centralAxialTangentMin:"22/25",heightSeparationMin:"37/100"};
}
console.log(JSON.stringify(certify()));
