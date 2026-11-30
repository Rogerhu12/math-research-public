"use strict";
// Integer interval certificate for d=4 single-winding rays and the fourth-harmonic return derivative.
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
    const c=state.map(u=>[u]), sech=[], kY=[], v2=[], kmode=[];
    for(let j=0;j<order;j++) {
      sech.push(sub(j===0?I:O,conv(c[0],c[0],j)));
      kY.push(sub(j===0?I:O,mul(beta,sech[j])));
      v2.push(conv(c[5],c[5],j));
      kmode.push(sub(j===0?frac(256):O,mul(sub(mul(frac(256),alpha2),frac(1,4)),sech[j])));
      const f=[sech[j],c[2][j],divideInt(conv(sech,c[1],j),4),c[4][j],
        conv(kY,c[3],j),neg(conv(c[4],v2,j)),v2[j],c[8][j],conv(kmode,c[7],j)];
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

  function div(a,b){
    if(b[0]<=0n && b[1]>=0n)throw Error("interval denominator zero");
    if(b[1]<0n)return div(neg(a),neg(b));
    const lows=[],highs=[];
    for(const aa of a)for(const bb of b){lows.push(floor(aa*scale,bb));highs.push(ceil(aa*scale,bb));}
    return [lows.reduce(min),highs.reduce(max)];
  }
  const freq=16,nu2=35;
  let term=I,F=I,Fp=O;
  for(let j=1;j<=90;j++){
    const ratio=frac((2*j-2-nu2)*(2*j+nu2),8*j*(freq+j));
    term=mul(term,ratio);F=add(F,term);Fp=add(Fp,mul(frac(2*j),term));
  }
  const remainder=absolute(term);
  F=add(F,symmetric(remainder));Fp=add(Fp,symmetric(400n*remainder));
  const slope=sub(frac(-freq),divideInt(div(Fp,F),2));

  const M=[3,1,2,20,20,12,6,50,300].map(v=>frac(v));
  const order=8;
  let Y=[O,I,O,I,O,I,O,I,slope],angle=O,A=O,B=O,B16=O;
  const cells=[];
  for(let step=0;step<1024;step++){
    const box=Y.map((y,i)=>add(y,symmetric(mul(dt,M[i])[1])));
    const rhs=coeff(box,1).map(a=>a[1]);
    rhs.forEach((a,i)=>test(absolute(a)<M[i][0],"ODE box "+step+"/"+i));
    const co=coeff(Y,order-1),rem=coeff(box,order);
    for(let i=0;i<co.length;i++)co[i].push(rem[i][order]);
    const [t,h,hp,y,yp,v,z,Y16]=co.map(a=>horner(a,span));
    const sech=sub(I,pow(t,2)),q=sub(I,mul(alpha2,sech));
    const qneg=[min(q[0],0n),min(q[1],0n)];
    const speed=mul(frac(degree),squareRootNonnegative(neg(qneg)));
    const stepAngle=add(angle,mul(span,speed));
    const U=sub(mul(h,yp),mul(hp,y)),W0=mul(frac(-2),mul(U,mul(qneg,y)));
    const W=mul(W0,pow(sech,2));
    const ra=mul(W,trig(stepAngle,false)),rb=mul(W,trig(stepAngle,true));
    const aBox=add(A,mul(span,ra)),bBox=add(B,mul(span,rb));
    if(stepAngle[1]>=frac(313,1000)[0]&&stepAngle[0]<=frac(708,1000)[1]){
      cells.push([stepAngle,aBox,bBox]);
    }
    B16=add(B16,mul(dt,mul(mul(W0,Y16),trig(mul(frac(4),stepAngle),true))));
    angle=add(angle,mul(dt,speed));A=add(A,mul(dt,ra));B=add(B,mul(dt,rb));
    Y=co.map(a=>horner(a,dt));
  }
  test(gt(sub(I,mul(alpha2,sub(I,pow(Y[0],2)))),O),"true turn passed");
  const Q=sub(A,B);
  test(gt(slope,frac(-8362,1000))&&lt(slope,frac(-8361,1000)),"pole mode slope");
  test(gt(B16,frac(553,100000))&&lt(B16,frac(562,100000)),"fourth mode action");
  test(cells.length>0,"selected action cells");
  for(const [t,a,b] of cells){
    const rho=add(mul(b,trig(t,false)),mul(sub(Q,a),trig(t,true)));
    test(lt(rho,frac(-21,100000)),"radial gain");
    const v=[frac(628318,1000000)[0],frac(628319,1000000)[1]],minus=sub(t,v),plus=add(t,v);
    const so=trig(minus,true),co=trig(minus,false);
    const sp=trig(plus,true),cp=trig(plus,false);
    for(const competitor of [so,neg(so),neg(co),sp,neg(sp),cp,neg(cp)]){
      test(gt(sub(co,competitor),frac(19,1000)),"eight-orbit gap");
    }
  }
  test(gt(trig([frac(2513273,1000000)[0],frac(2513275,1000000)[1]],true),frac(1,2)),"phase sine");
  return {degree:4,frequency:16,steps:1024,turnPassed:true,selected:cells.length,
    regularWaistSlope:["-8362/1000","-8361/1000"],
    fourthModeImaginaryIntegral:["553/100000","562/100000"],
    radialGainUpper:"-21/100000",eightVisitSineGapLower:"19/1000"};
}
console.log(JSON.stringify(certify(4,9,8)));
