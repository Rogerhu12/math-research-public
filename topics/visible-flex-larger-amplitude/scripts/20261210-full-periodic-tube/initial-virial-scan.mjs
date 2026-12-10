function scanGate(en,ed) {
  const S=1n<<62n,Z=[0n,0n],one=[S,S],K=1024;
  function fl(a,b){const q=a/b;return a<0n&&a%b!==0n?q-1n:q;}
  const ce=(a,b)=>-fl(-a,b);
  function rat(n,d=1){const a=BigInt(n)*S,b=BigInt(d);return [fl(a,b),ce(a,b)];}
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
  function mul(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
    return [fl(v.reduce((x,y)=>x<y?x:y),S),ce(v.reduce((x,y)=>x>y?x:y),S)];}
  function sq(a){let x=a[0]*a[0],y=a[1]*a[1];
    const up=x>y?x:y,lo=a[0]<=0n&&a[1]>=0n?0n:(x<y?x:y);return [fl(lo,S),ce(up,S)];}
  function div(a,b){if(b[0]<=0n)throw Error("nonpositive denominator");return mul(a,[fl(S*S,b[1]),ce(S*S,b[0])]);}
  function isqrt(n){if(n<0n)throw Error("negative sqrt");if(n<2n)return n;
    let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
    for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
  function sqrt(a){if(a[0]<0n)throw Error("unproved nonnegative");
    const z=isqrt(a[1]*S);return [isqrt(a[0]*S),z*z===a[1]*S?z:z+1n];}
  const mn=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]<b[1]?a[1]:b[1]],
    mx=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
  const E=rat(en,ed),e2=mul(rat(2),E),e4=mul(rat(4),E),W0=sqrt(add(one,sq(e2))),lambda=rat(5,2);
  function site(t){const W2=add(one,mul(sq(e2),sub(one,sq(t)))),W=sqrt(W2);
    const cp=sqrt(div(add(one,div(W,W0)),rat(2))),sp=div(mul(e2,t),mul(rat(2),mul(W0,cp)));
    const A=div(one,W2),amp=div(mul(e4,t),mul(W2,W));
    const x=add(mul(A,cp),mul(amp,sp)),y=sub(mul(A,sp),mul(amp,cp));
    const v=sub(lambda,x),aw=sqrt(add(sq(x),sq(y))),au=sqrt(add(sq(v),sq(y)));
    return [mn(aw,au),mx(div(sq(y),add(aw,x)),div(sq(y),add(au,v)))];
  }
  let amin=[10n*S,10n*S],dmax=Z;
  for(let j=0;j<K;j++){const [a,d]=site([rat(j,K)[0],rat(j+1,K)[1]]);amin=mn(amin,a);dmax=mx(dmax,d);}
  for(const t of [Z,one]){const [a,d]=site(t);amin=mn(amin,a);dmax=mx(dmax,d);}
  const thr=sqrt(div(mul(rat(9,8),amin),dmax));
  return {epsilon:[en,ed],boxes:K,scale:S.toString(),minCoefficient:amin.map(String),maxLoss:dmax.map(String),effectiveN:thr.map(String)};
}
const result=[[1,200],[1,50],[1,20],[1,10],[3,20],[1,5],[6,25]].map(([n,d])=>scanGate(n,d));
process.stdout.write(JSON.stringify(result)+"\n");
