'use strict';
/* Checks for the thick Airy sphere with two simultaneous arithmetic gaps.
   node (no dependencies). Every assertion uses integer interval endpoints. */
const scale=1n<<224n;
function assert(b,msg='assertion') { if(!b)throw new Error(msg); }
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function floor(a,b){assert(b>0n);return a>=0n?a/b:-((-a+b-1n)/b);}
function frac(n,d=1){const a=BigInt(n)*scale,b=BigInt(d);return [floor(a,b),-floor(-a,b)];}
const zero=frac(0),one=frac(1);
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-b,-a];
const sub=(a,b)=>add(a,neg(b));
function mul([a,b],[c,d]){
 const e=a*c,f=a*d,g=b*c,h=b*d;
 return [min(min(e,f),min(g,h))>>224n,-((-max(max(e,f),max(g,h)))>>224n)];
}
function div(a,[b,c]){
 if(c<0n)return div(neg(a),[-c,-b]);
 assert(b>0n,'division by zero');return mul(a,[floor(scale*scale,c),-floor(-scale*scale,b)]);
}
const half=frac(1,2), pi=[frac(3141592653589793238462643383279n,10n**30n)[0],
                           frac(3141592653589793238462643383280n,10n**30n)[1]];
function arctan(n){
 let p=BigInt(n),ans=zero;
 for(let k=0;k<31;k++){ans=add(ans,frac(1-2*(k%2),p*BigInt(2*k+1)));p*=BigInt(n*n);}
 return [sub(ans,frac(1,p*63n))[0],ans[1]];
}
const checkpi=sub(mul(frac(16),arctan(5)),mul(frac(4),arctan(239)));
assert(pi[0]<=checkpi[0]&&pi[1]>=checkpi[1],'Machin');
function fmt([a,b],n=12){const S=10n**BigInt(n);return [floor(a*S,scale),-floor(-b*S,scale)].map(i=>i+'e-'+n).join(' .. ');}
const radius=([a,b])=>max(-a,b);
function check(x,a,b,d=1000000){
 assert(x[0]>frac(a,d)[1]&&x[1]<frac(b,d)[0],fmt(x)+' out');
}


function root([a,b],n=2){
  assert(a>=0n);
  let den=scale**BigInt(n-1);
  function floorRoot(z) {
    let lo=0n,hi=max(scale,z)+1n;
    while(hi-lo>1n){
      let v=(lo+hi)>>1n;
      if(v**BigInt(n)<=z*den)lo=v;else hi=v;
    }
    return lo;
  }
  return [floorRoot(a),floorRoot(b)+1n];
}
const square=x=>mul(x,x),alpha=mul(half,sub(root(frac(89)),frac(9))),gamma=mul(half,mul(pi,alpha));
const a=root(square(mul(frac(3,2),gamma)),3),sigma=frac(8,5);
const left=frac(8606005,10000000),right=frac(8606006,10000000),T=[left[0],right[1]];
check(a,639393,639394);check(gamma,340847,340849);
function fund(j,t,r) {
  assert(radius(t)<scale&&j>=1&&j<=38);
  // c_(n+3)=j^2 c_n/((n+3)(n+2)). Tail majorized at |t|=1.
  let c=one,p=one,prev=one,sum=zero,prime=zero;
  if(r===1)p=t;
  for(let n=r;;n+=3) {
    sum=add(sum,mul(c,p));
    if(n>0)prime=add(prime,mul(frac(n),mul(c,prev)));
    c=mul(c,frac(j*j,(n+3)*(n+2)));
    if(n>=240){
      assert(20*j*j<(n+3)*(n+2));
      let err=radius(c)*2n,errD=err*BigInt(n+3);
      return [add(sum,[-err,err]),add(prime,[-errD,errD])];
    }
    prev=mul(p,square(t));p=mul(prev,t);
  }
}
function shape(j,t) {
  let [u,v]=fund(j,neg(a),0),[w,z]=fund(j,neg(a),1);
  let [A,B]=fund(j,t,0),[C,D]=fund(j,t,1);
  // inverse initial matrix [z,-w;-v,u] by the Wronskian
  let F=sub(mul(A,z),mul(C,v)),P=sub(mul(B,z),mul(D,v)),G=sub(mul(C,u),mul(A,w));
  return {F,P,G};
}
function match(j,t){
  let {F,P}=shape(j,t);return add(P,mul(frac(j),mul(root(t),F)));
}
const low=match(2,left),high=match(2,right);
assert(low[1]<0n&&high[0]>0n);
console.log('mode two',fmt(low),fmt(high));
check(shape(2,T).F,1708,1709,10000);
for(let j=4;j<=38;j+=2){
  const m=match(j,T);
  assert(m[1]<0n||m[0]>0n,'mode '+j);
  console.log('nonzero',j,fmt(m,7));
}
let start=shape(1,zero),{F,P,G}=shape(1,T);
check(start.F,913,915,1000);check(start.P,-202,-200,1000);
check(F,830,831,1000);check(P,108,109,1000);
const Z=div(G,mul(sigma,F)),q=mul(sigma,root(T)),L=div(one,root(sub(square(F),div(square(P),T)))),M=div(square(L),q);
const zc=sub(Z,div(mul(P,M),mul(root(T),F)));
check(Z,1174,1175,1000);check(q,1484,1485,1000);check(L,1215,1216,1000);
check(M,995,996,1000);check(zc,1034,1035,1000);
console.log('meridian',fmt(F),fmt(P),fmt(Z),fmt(L),fmt(M),fmt(zc));
