'use strict';
/* Checks for the quarter-turn/reflection waist resonance on the thick Airy sphere.
   node (no dependencies). Every assertion uses integer interval endpoints. */
const scale=1n<<608n;
function assert(b,msg='assertion') { if(!b)throw new Error(msg); }
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function floor(a,b){assert(b>0n);return a>=0n?a/b:-((-a+b-1n)/b);}
function frac(n,d=1){const a=BigInt(n)*scale,b=BigInt(d);return [floor(a,b),-floor(-a,b)];}
const zero=frac(0),one=frac(1);
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-b,-a];
const sub=(a,b)=>add(a,neg(b));
function mul([a,b],[c,d]){
 const e=a*c,f=a*d,g=b*c,h=b*d;
 return [min(min(e,f),min(g,h))>>608n,-((-max(max(e,f),max(g,h)))>>608n)];
}
function div(a,[b,c]){
 if(c<0n)return div(neg(a),[-c,-b]);
 assert(b>0n,'division by zero');return mul(a,[floor(scale*scale,c),-floor(-scale*scale,b)]);
}

function arctan(n) {
 let p=BigInt(n),ans=zero;
 for(let k=0;k<145;k++){ans=add(ans,frac(1-2*(k%2),p*BigInt(2*k+1)));p*=BigInt(n*n);}
 return [sub(ans,frac(1,p*291n))[0],ans[1]];
}
const pi=sub(mul(frac(16),arctan(5)),mul(frac(4),arctan(239)));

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

const square=x=>mul(x,x),gamma=div(pi,root(frac(8))),sigma=frac(3,10);
const a=root(square(mul(frac(3,2),gamma)),3);
const left=frac(2811082600,10000000000),right=frac(2811082602,10000000000),T=[left[0],right[1]];
check(a,1405391,1405392);check(gamma,1110720,1110721);
function fund(j,t,r) {
  assert(radius(t)*2n<3n*scale&&j>=1&&j<100);
  // Full terms c_n t^n and derivatives. Both tails decrease geometrically.
  const w=square(t);
  let v=r?t:one,d=r?one:zero,sum=zero,prime=zero;
  for(let n=r;;n+=3){
    sum=add(sum,v);prime=add(prime,d);
    let h=mul(mul(w,v),frac(j*j,(n+3)*(n+2)));
    v=mul(t,h);d=mul(frac(n+3),h);
    if(n>=(j===1?45:720)){
      assert(8*27*j*j<8*n*n);
      const e=radius(v)*2n,f=radius(d)*2n;
      return [add(sum,[-e,e]),add(prime,[-f,f])];
    }
  }
}
function shape(j,t) {
  let [u,v]=fund(j,neg(a),0),[w,z]=fund(j,neg(a),1);
  let [A,B]=fund(j,t,0),[C,D]=fund(j,t,1);
  const L=add(frac(1),mul(frac(2),add(t,a)));
  // inverse initial matrix [z,-w;-v,u] from Wronskian
  let F=sub(mul(A,z),mul(C,v)),P=sub(mul(B,z),mul(D,v));
  let G=sub(mul(C,u),mul(A,w)),Q=sub(mul(D,u),mul(B,w));
  let Y=add(F,mul(frac(2),G)),W=add(P,mul(frac(2),Q));
  if(j%4===2){Y=G;W=Q;}
  return {Y,W,G,L};
}
function match(j,t){
  let {Y,W,L}=shape(j,t);
  return add(W,mul(sub(mul(frac(j),root(t)),div(frac(2),L)),Y));
}
const lo=match(2,left),hi=match(2,right);
assert(lo[1]<0n&&hi[0]>0n);
console.log('crossing',fmt(lo,15),fmt(hi,15));
check(shape(2,T).Y,3409,3410,10000);
let gap=scale;
for(let j=4;j<100;j+=2){
  const m=match(j,T);
  assert(m[1]<0n||m[0]>0n,'mode '+j);
  gap=min(gap,max(m[0],-m[1]));
}
console.log('absolute lower bound in finite test',fmt([gap,gap]));
function arch(t){
 const {Y,W,G,L}=shape(1,t),f=div(Y,L),p=mul(sigma,sub(mul(L,W),mul(frac(2),Y))),Z=div(G,mul(sigma,Y));
 check(Y,90,260,100);
 check(f,54,105,100);
 check(Z,-2,173,100);
 let p2=square(p);p2[0]=max(p2[0],0n);
 const A=root(add(one,p2));
 let k=div(mul(square(sigma),mul(mul(t,L),mul(Y,square(Y)))),mul(square(A),A));
 check(k,-106,106,100);
 return {L,p,Z,f};
}
for(let i=0;i<384;i++){
 let start=add(neg(a),mul(add(a,T),frac(i,384))),stop=add(neg(a),mul(add(a,T),frac(i+1,384)));
 arch([start[0],stop[1]]);
}
const {L,p,Z,f}=arch(T),q=mul(mul(sigma,square(L)),root(T));
const A=div(one,root(sub(square(f),square(div(p,q))))),B=div(square(A),q),C=sub(Z,div(mul(p,B),mul(q,f)));
check(q,3041,3042,1000);check(A,2074,2075,1000);check(B,1415,1416,1000);
check(C,2450,2451,1000);check(p,-916,-915,1000);
console.log('cap',fmt(q),fmt(A),fmt(B),fmt(C));
