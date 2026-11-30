"use strict";
// Run with Node.js. All numerical comparisons use outward-rounded dyadic intervals.
function certify(profile) {
  const {degree, alphaNumerator:an, alphaDenominator:ad, lambda, ball, curvature, cutoffY, tailHeight, height, waistSeparation} = profile;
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
  const alpha2=frac(an*an,ad*ad), beta=sub(alpha2,frac(1,4));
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
  const order=9, M=[3,1,2,20,20,12,6].map(v=>frac(v));
  let Y=[O,I,O,I,O,I,O];
  const lam=frac(...lambda), inverseLam=frac(lambda[1],lambda[0]);
  const halfD=frac(...ball), K=frac(...curvature), waistHeight=frac(...waistSeparation);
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
    const U=sub(mul(h,Yp),mul(H,y)), den=add(I,pow(mul(inverseLam,U),2));
    test(gt(den,O),"positive denominator");
    test(lt(add(pow(mul(h,v),2),pow(mul(lam,z),2)),pow(halfD,2)),"compact ball");
    test(lt(pow(y,2),mul(pow(K,2),mul(pow(h,2),den))),"parallel curvature");
    test(lt(mul(pow(q,2),mul(pow(h,2),pow(y,6))),mul(pow(lam,4),mul(pow(K,2),pow(den,3)))),"meridian curvature");
    Y=c.map(a=>horner(a,dt));
    if(step+1===128) {
      test(lt(sub(mul(Y[1],Y[4]),mul(Y[2],Y[3])),O),"radius still increasing at one");
      test(gt(mul(lam,Y[6]),waistHeight),"height separating opposite polar halves");
    }
  }
  const [t,h,H,y,Yp,v,z]=Y;
  test(gt(t,frac(99,100))&&gt(h,frac(9,5))&&gt(y,frac(...cutoffY)),"tail initial values");
  test(gt(Yp,mul(frac(9,10),y))&&lt(H,mul(frac(1,5),h))&&gt(H,O),"tail slopes");
  test(lt(add(z,frac(...tailHeight)),frac(...height)),"whole height");
  test(gt(mul(frac(9,5),mul(pow(frac(...cutoffY),2),frac(...tailHeight))),I),"tail height budget");
  test(gt(mul(frac(343,1000),mul(pow(frac(9,5),2),K)),lam),"tail meridian curvature");
  test(gt(mul(frac(7,10),mul(pow(frac(9,5),2),K)),lam),"tail parallel curvature");
  test(lt(add(pow(mul(h,v),2),pow(mul(lam,frac(...height)),2)),pow(halfD,2)),"tail ball");
  test(gt(mul(K,waistHeight),frac(2))&&gt(K,frac(2)),"critical chords clear the curvature bound");
  return {degree,lambda,ok:true,steps:512,order:9,denominatorBits:80,ball,curvature,waistSeparation};
}
const profiles = [
  {degree:6,alphaNumerator:17,alphaDenominator:12,lambda:[1,2],ball:[17,5],curvature:[41,10],waistSeparation:[3,5],cutoffY:[47,20],tailHeight:[11,100],height:[13,2]},
  {degree:8,alphaNumerator:21,alphaDenominator:16,lambda:[2,5],ball:[42,25],curvature:[23,5],waistSeparation:[9,20],cutoffY:[53,10],tailHeight:[1,50],height:[313,100]},
  {degree:8,alphaNumerator:21,alphaDenominator:16,lambda:[1,3],ball:[8,5],curvature:[33,5],waistSeparation:[37,100],cutoffY:[53,10],tailHeight:[1,50],height:[313,100]}
];
console.log(JSON.stringify(profiles.map(certify)));
