"use strict";
// Interval certificate for the first-order artificial-return angular Jacobians.
function certify(degree,an,ad) {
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
  const O=frac(0), I=frac(1), dt=frac(1,2048), span=[0n,dt[1]];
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

  const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
  const absolute=a=>max(-a[0],a[1]);
  const symmetric=r=>[-r,r];
  function isqrt(n) {
    if(n<=1n)return n;
    let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
    for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}
  }
  function squareRootNonnegative(a) {
    const l=max(a[0],0n)*scale,h=max(a[1],0n)*scale;
    const v=isqrt(h);return [isqrt(l),v*v===h?v:v+1n];
  }
  function trig(a,sine) {
    const mid=(a[0]+a[1])>>1n,rad=max(mid-a[0],a[1]-mid);
    const v=[mid,mid];test(absolute(a)<=frac(4)[1],"phase range");
    let term=sine?v:I,sum=term;
    for(let j=1;j<=16;j++){
      const k=2*j+(sine?1:0);
      term=neg(divideInt(mul(mul(term,v),v),k*(k-1)));sum=add(sum,term);
    }
    // Alternating scalar Taylor terms decrease by the last included term;
    // first omitted absolute term is below 4^34/34! < 2^-58.
    return add(sum,symmetric(rad+(1n<<22n)));
  }
  const M=[3,1,2,20,20,12,6].map(v=>frac(v));
  const order=7;
  let Y=[O,I,O,I,O,I,O],angle=O,A=O,B=O;
  const centralBound=degree===6?frac(29,1000):frac(13,1000);
  const endpointBound=degree===6?frac(-16,100):frac(-7,100);
  for(let step=0;step<2048;step++) {
    const box=Y.map((y,i)=>add(y,symmetric(mul(dt,M[i])[1])));
    const rhs=coeff(box,1).map(a=>a[1]);
    rhs.forEach((a,i)=>test(absolute(a)<M[i][0],"ODE box "+step+"/"+i));
    const co=coeff(Y,order-1),rem=coeff(box,order);
    for(let i=0;i<co.length;i++)co[i].push(rem[i][order]);
    const [t,h,hp,y,yp]=co.map(a=>horner(a,span));
    const sech=sub(I,pow(t,2)),q=sub(I,mul(alpha2,sech));
    const qneg=[min(q[0],0n),min(q[1],0n)];
    const speed=mul(frac(degree),squareRootNonnegative(neg(qneg)));
    const stepAngle=add(angle,mul(span,speed));
    const lowMode=mul(pow(sech,degree/2),sub(I,mul(frac(2*degree+3),pow(t,2))));
    const U=sub(mul(h,yp),mul(hp,y));
    const W=mul(frac(-2),mul(mul(U,qneg),mul(y,lowMode)));
    const ra=mul(W,trig(stepAngle,false)), rb=mul(W,trig(stepAngle,true));
    const aBox=add(A,mul(span,ra)),bBox=add(B,mul(span,rb));
    if(stepAngle[1]>=frac(117,100)[0]&&stepAngle[0]<=frac(197,100)[1]){
      test(absolute(aBox)<centralBound[0]&&absolute(bBox)<centralBound[0],"central primitives "+step);
    }
    angle=add(angle,mul(dt,speed));A=add(A,mul(dt,ra));B=add(B,mul(dt,rb));
    Y=co.map(a=>horner(a,dt));
  }
  test(gt(sub(I,mul(alpha2,sub(I,pow(Y[0],2)))),O),"true turn passed");
  test(lt(sub(A,B),endpointBound),"endpoint primitive");
  return {degree,dyadicBits:80,intervals:2048,taylorOrder:7,centralAbsAB:degree===6?"29/1000":"13/1000",endpointABUpper:degree===6?"-16/100":"-7/100"};
}
console.log(JSON.stringify([certify(6,17,12),certify(8,21,16)]));
