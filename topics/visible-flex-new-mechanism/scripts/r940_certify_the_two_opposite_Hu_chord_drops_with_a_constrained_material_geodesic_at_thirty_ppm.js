function certifyThirtyPpmHuEndFaceSeparation(){
  const unit=1n<<64n;
  const fl=(a,b)=>{if(b<0n){a=-a;b=-b;}const q=a/b;return a<0n&&a%b!==0n?q-1n:q;};
  const ce=(a,b)=>-fl(-a,b),rat=(a,b=1)=>[fl(BigInt(a)*unit,BigInt(b)),ce(BigInt(a)*unit,BigInt(b))];
  const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[1],x[1]-y[0]];
  const mul=(x,y)=>{const q=[x[0]*y[0],x[1]*y[0],x[0]*y[1],x[1]*y[1]],lo=q.reduce((a,b)=>a<b?a:b),hi=q.reduce((a,b)=>a>b?a:b);return [fl(lo,unit),ce(hi,unit)];};
  const div=(x,y)=>{if(y[0]<=0n&&y[1]>=0n)throw Error('unseparated division');return mul(x,[fl(unit*unit,y[1]),ce(unit*unit,y[0])]);};
  const square=x=>{const a=x[0]*x[0],b=x[1]*x[1];return [x[0]<=0n&&x[1]>=0n?0n:fl(a<b?a:b,unit),ce(a>b?a:b,unit)];};
  function isqrt(q){if(q<0n)throw Error('negative radicand');if(q===0n)return 0n;let x=1n<<BigInt((q.toString(2).length+1)>>1);for(;;){const y=(x+q/x)>>1n;if(y>=x)return x;x=y;}}
  const root=x=>[isqrt(x[0]*unit),isqrt(x[1]*unit)+1n],ab=x=>x[1]>-x[0]?x[1]:-x[0];
  function split(lo,hi,count){return Array.from({length:count},(_,i)=>[lo[0]+fl((hi[1]-lo[0])*BigInt(i),BigInt(count)),lo[0]+ce((hi[1]-lo[0])*BigInt(i+1),BigInt(count))]);}
  const ONE=rat(1),TWO=rat(2),ZERO=rat(0),k=rat(997,310),d=mul(k,rat(28,100)),rad=rat(270259,1000000),Kmax=rat(100,28);

  const C=[rat(1901,1000)[0],rat(1923,1000)[1]],p=rat(55,100),s=rat(392,1000),gap=sub(rat(4,10),s),eta=rat(6,100),zNear=rat(32,1000);
  const lower=rat(43,1000),upper=rat(48,1000),z=[lower[0],upper[1]],pi=[rat(314159,100000)[0],rat(314160,100000)[1]];
  function eq(c){const j=sub(C,mul(d,c));return sub(mul(c,mul(j,sub(square(j),square(p)))),mul(d,mul(square(p),sub(ONE,square(c)))));}
  if(eq(lower)[1]>=0n||eq(upper)[0]<=0n)throw Error('positive stationary-root bracket');
  const J=sub(mul(TWO,C),ONE),w=mul(k,root(add(ONE,sub(div(mul(C,z),d),mul(TWO,square(z)))))),r=div(root(sub(square(J),square(p))),w);
  function trig(x,parity){
    if(ab(x)>2n*unit)throw Error('argument');
    let term=ONE,ans=parity===0?ONE:ZERO;
    for(let j=1;j<=22;j++){term=div(mul(term,x),rat(j));if(j%2===parity)ans=(j%4<2?add:sub)(ans,term);}
    const rem=rat(8388608n,25852016738884976640000n); // 2^23 / 23!
    return [ans[0]-rem[1],ans[1]+rem[1]];
  }
  const ang=rat(3,10),drop=add(zNear,add(mul(trig(ang,1),mul(r,trig(mul(s,w),1))),mul(trig(ang,0),mul(p,s))));
  const e=rat(30,1000000),lo=root(div(sub(ONE,e),add(ONE,e))),hi=div(ONE,lo),bend=mul(rat(4,10),pi),L=add(bend,zNear),D=add(L,eta);
  const upperLength=mul(hi,D);
  function checkPositive(x){if(x[0]<=0n)throw Error('interior path or orientation failed');}
  checkPositive(sub(mul(lo,root(add(square(D),mul(rat(4),square(gap))))),upperLength));
  for(const delta of [rat(4,1000),rat(5,1000)])checkPositive(sub(mul(lo,add(D,mul(TWO,delta))),upperLength));
  const maxStraight=add(mul(hi,eta),mul(sub(hi,lo),L)),angleBound=rat(52,1000);
  checkPositive(sub(div(eta,maxStraight),trig(angleBound,0)));
  const rest=sub(upperLength,eta),cap=sub(rest,mul(rad,sub(pi,mul(TWO,angleBound))));
  checkPositive(sub(rest,mul(rad,pi)));checkPositive(cap);checkPositive(sub(drop,cap));
  if(drop[0]<=rat(469,1000)[1]||cap[1]>=rat(468,1000)[0])throw Error('missed millimetric claims');
  return {commonRelativeTolerance:.000030,untranslatedDropLower:Number(drop[0])/Number(unit),greatestPermittedDropUpper:Number(cap[1])/Number(unit),angleUpper:.052};
}
module.exports=certifyThirtyPpmHuEndFaceSeparation;
if(require.main===module)console.log(certifyThirtyPpmHuEndFaceSeparation());
