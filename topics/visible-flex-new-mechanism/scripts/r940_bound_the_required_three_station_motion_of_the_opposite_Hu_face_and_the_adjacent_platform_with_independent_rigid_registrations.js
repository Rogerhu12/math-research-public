function certifyTwoSeparatelyRegisteredHuPieces(){
  function gcd(a,b){while(b!==0n){const r=a%b;a=b;b=r;}return a<0n?-a:a;}
  function rat(x,y=1n){x=BigInt(x);y=BigInt(y);if(y<0n){x=-x;y=-y;}const d=gcd(x,y);return [x/d,y/d];}
  const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]), div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
  const sub=(a,b)=>add(a,rat(-b[0],b[1])),le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
  const power=(a,n)=>rat(a[0]**BigInt(n),a[1]**BigInt(n)),factorial=n=>{let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return r;};

  const one=rat(1),zero=rat(0),piL=rat(314159,100000),piU=rat(314160,100000),r=rat(28,100),k=rat(997,310),a=rat(2,5);
  const wL=mul(rat(12,100),piL),wU=mul(rat(12,100),piU),al=mul(rat(3,14),piL),au=mul(rat(3,14),piU);
  function trig(x,j,d){
    let q=zero;
    for(let i=j,sign=1;i<=d;i+=2,sign*=-1)q=add(q,div(mul(rat(sign),power(x,i)),rat(factorial(i))));
    return q;
  }
  const cosA=trig(au,0,10),cosAUpper=trig(al,0,12),sinA=trig(al,1,11),ka=mul(k,a),sinKa=trig(ka,1,13),cosKa=trig(ka,0,12);
  const xLow=mul(sub(one,div(power(au,2),rat(6))),mul(div(power(wL,2),r),rat(9,68)));
  const plateauLow=mul(mul(rat(2),r),cosA),jP=add(one,mul(k,add(plateauLow,xLow)));
  const d=mul(div(jP,k),sub(one,cosKa)),baseLoss=sub(a,div(sinKa,k));
  const e=add(mul(add(one,mul(k,plateauLow)),baseLoss),mul(xLow,sub(mul(rat(2),ka),sinKa)));
  if(le(d,e))throw Error('lower sag is too small');
  // The basic bound max(e,(d^2+e^2)/(2d) if d>=e) increases separately in d and e.
  const delta=div(add(power(d,2),power(e,2)),mul(rat(2),d));
  const z=add(mul(r,sinA),mul(sub(wL,mul(r,au)),cosA)),x=mul(r,sub(one,cosAUpper));
  const sq=add(power(add(d,x),2),add(power(e,2),power(z,2))),w2=power(wU,2);
  const eps=(sq)=>div(sub(sq,w2),add(sq,w2));
  if(le(delta,rat(3935,10000))||le(eps(power(delta,2)),rat(428,10000))||le(sq,power(rat(7986,10000),2))||le(eps(sq),rat(635,1000)))throw Error('one of the rational bounds failed');
  return {independentRigidMotions:{requiredWidthLower:.3935,relativeMetricFloor:.0428},installedTerminalPair:{chordLower:.7986,relativeMetricFloor:.635}};
}
if(typeof module!=='undefined')module.exports=certifyTwoSeparatelyRegisteredHuPieces;
if(typeof module!=='undefined'&&require.main===module)console.log(certifyTwoSeparatelyRegisteredHuPieces());