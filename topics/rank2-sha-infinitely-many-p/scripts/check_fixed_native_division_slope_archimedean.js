// Exact rational interval certificate. Run with Node.js.
"use strict";
const scaleDenominator=1n<<150n;
function floorDiv(a,b){
  if(b<0n)return floorDiv(-a,-b);
  const v=a/b;
  return a<0n&&a%b!==0n?v-1n:v;
}
function ceilDiv(a,b){
  return -floorDiv(-a,b);
}
function frac(n,d=1n){
  return [floorDiv(n*scaleDenominator,d),ceilDiv(n*scaleDenominator,d)];
}
const one=frac(1n),zero=frac(0n);
function add(a,b){
  return [a[0]+b[0],a[1]+b[1]];
}
function neg(a){
  return [-a[1],-a[0]];
}
function sub(a,b){
  return add(a,neg(b));
}
function scale(a,n,d=1n){
  if(n<0n)return neg(scale(a,-n,d));
  return[floorDiv(a[0]*n,d),ceilDiv(a[1]*n,d)];
}
function mul(a,b){
  const ar=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return[floorDiv(ar.reduce((s,t)=>s<t?s:t),scaleDenominator),ceilDiv(ar.reduce((s,t)=>s>t?s:t),scaleDenominator)];
}
function inv(a){
  if(a[0]<=0n&&a[1]>=0n)throw Error("unseparated denominator");
  return[floorDiv(scaleDenominator*scaleDenominator,a[1]),ceilDiv(scaleDenominator*scaleDenominator,a[0])];
}
function div(a,b){
  return mul(a,inv(b));
}
function radius(a,k){
  return[a[0]-k,a[1]+k];
}
function pow(a,n){
  let t=one;
  for(let m=n;m;m>>=1){
    if(m&1)t=mul(t,a);
    a=mul(a,a);
  }
  return t;
}
function rootFloor(n){
  let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  for(;;){
    const y=(x+n/x)/2n;
    if(y>=x)return x;
    x=y;
  }
}
const root=rootFloor(3n*scaleDenominator*scaleDenominator),sqrt3=[root,root+1n];
function atanInv(q){
  const x=frac(1n,q),xx=neg(mul(x,x));
  let v=x,s=zero;
  for(let k=0;k<64;k++){
    s=add(s,scale(v,1n,BigInt(2*k+1)));
    v=mul(v,xx);
  }
  return radius(s,1n);
}
const pi=sub(scale(atanInv(5n),16n),scale(atanInv(239n),4n)),area=scale(sqrt3,1n,2n),c=div(pi,area);
// For |x|<=16 the exp Taylor tail after degree 140 is <2^-150.
function sineCosine(x,hyperbolic){
  if(x[0]<-16n*scaleDenominator||x[1]>16n*scaleDenominator)throw Error("Taylor range");
  let cos=one,sin=zero,term=one;
  for(let n=1;n<=140;n++){
    term=scale(mul(term,x),1n,BigInt(n));
    const a=hyperbolic||!(n&2)?term:neg(term);
    if(n&1)sin=add(sin,a);
    else cos=add(cos,a);
  }
  return[radius(sin,2n),radius(cos,2n)];
}
function logReduced(x){
  const t=div(sub(x,one),add(x,one)),tt=mul(t,t);
  let p=t,s=zero;
  for(let k=0;k<60;k++){
    s=add(s,scale(p,1n,BigInt(2*k+1)));
    p=mul(p,tt);
  }
  return radius(scale(s,2n),2n);
}
const log2=logReduced(frac(2n));
function logPoint(z){
  if(z<=0n)throw Error("nonpositive log");
  let n=0;
  let a=[z,z];
  while(a[0]<scaleDenominator){
    a=scale(a,2n);
    n--;
  }
  while(a[0]>=2n*scaleDenominator){
    a=scale(a,1n,2n);
    n++;
  }
  return add(logReduced(a),scale(log2,BigInt(n)));
}
function logI(a){
  return[logPoint(a[0])[0],logPoint(a[1])[1]];
}
const complex=(re,im=zero)=>[re,im];
const conjugate=(z)=>complex(z[0],neg(z[1]));
const complexAdd=(z,w)=>complex(add(z[0],w[0]),add(z[1],w[1]));
const complexSubtract=(z,w)=>complex(sub(z[0],w[0]),sub(z[1],w[1]));
const complexMultiply=(z,w)=>complex(sub(mul(z[0],w[0]),mul(z[1],w[1])),add(mul(z[0],w[1]),mul(z[1],w[0])));
const realScale=(a,z)=>complex(mul(a,z[0]),mul(a,z[1]));
const abs2=z=>add(mul(z[0],z[0]),mul(z[1],z[1]));
const complexDivide=(z,w)=>realScale(inv(abs2(w)),complexMultiply(z,conjugate(w)));
const harg=neg(mul(pi,area)),hc=sineCosine(harg,true),r=add(hc[0],hc[1]);
const coeff=[],frequencies=[];
let derivativeAtZero=zero;
for(let n=0;n<=4;n++){
  const sign=(n+n*(n+1)/2)%2?-1n:1n;
  const v=scale(pow(r,n*(n+1)),sign),h=scale(pi,BigInt(2*n+1));
  coeff.push(v);
  frequencies.push(h);
  derivativeAtZero=add(derivativeAtZero,mul(v,h));
}
// The tails of Phi, Phi', Phi'' each have absolute value <=10^-23.
// Bound term n>=5 by 15^(-n(n+1))*5^(2n+1)*(4(2n+1))^2; the tail is <2 times its initial term.
const tail=ceilDiv(scaleDenominator,10n**23n);
derivativeAtZero=radius(derivativeAtZero,tail);
const quadraticResidues=new Set(Array.from({
  length:36
},(_,j)=>(j+1)**2%37));
const realAngleCache=new Map(),imaginaryAngleCache=new Map();
const signs=[[1,1],[1,-1],[-1,1],[-1,-1]];
const logarithms=new Map();
let g=1;
for(let k=0;k<36;k++){
  logarithms.set(g,k);
  g=2*g%37;
}
if(logarithms.size!==36)throw Error("generator");
const z6=complex(frac(1n,2n),scale(sqrt3,1n,2n));
const powers=[complex(one)];
for(let i=1;i<6;i++)powers.push(complexMultiply(powers[i-1],z6));
const pairs=[[1,2],[1,6],[1,8],[1,12],[2,1],[6,1],[8,1],[12,1]];
const [sine36,cosine36]=sineCosine(scale(pi,1n,18n),false),z36=complex(cosine36,sine36),angles=[complex(one)];
for(let j=1;j<36;j++)angles.push(complexMultiply(angles[j-1],z36));
const fourier=pairs.map(()=>complex(zero));
let total=complex(zero),sexticForms=signs.map(()=>complex(zero)),count=0;
for(let b=-18;b<=18;b++)for(let a=0;a<37;a++){
  const A=1+2*a-4*b,B=4*a-2*b,norm=((A*A-A*B+B*B)%37+37)%37;
  if(norm===0)continue;
  const X=(((2*a-b+37)%74+74)%74)-37,Y=3*b-1;
  const x=frac(BigInt(X),74n),y=scale(sqrt3,BigInt(Y),222n);
  let f=complex(zero),f1=complex(zero),f2=complex(zero);
  for(let n=0;n<=4;n++){
    const h=frequencies[n],v=coeff[n],xk=n+","+X,yk=n+","+Y;
    if(!realAngleCache.has(xk))realAngleCache.set(xk,sineCosine(mul(h,x),false));
    if(!imaginaryAngleCache.has(yk))imaginaryAngleCache.set(yk,sineCosine(mul(h,y),true));
    const [sx,cx]=realAngleCache.get(xk),[sy,cy]=imaginaryAngleCache.get(yk),s=complex(mul(sx,cy),mul(cx,sy)),co=complex(mul(cx,cy),neg(mul(sx,sy)));
    f=complexAdd(f,realScale(v,s));
    f1=complexAdd(f1,realScale(mul(h,v),co));
    f2=complexSubtract(f2,realScale(mul(mul(h,h),v),s));
  }
  f=f.map(x=>radius(x,tail));
  f1=f1.map(x=>radius(x,tail));
  f2=f2.map(x=>radius(x,tail));
  const logDerivative=complexDivide(f1,f),completedZeta=complexAdd(logDerivative,complex(zero,scale(mul(c,y),2n))),weierstrassP=complexSubtract(complexSubtract(complexMultiply(logDerivative,logDerivative),complexDivide(f2,f)),complex(c));
  const logXi=add(sub(scale(logI(derivativeAtZero),2n),logI(abs2(f))),sub(scale(mul(c,mul(y,y)),2n),scale(logI(abs2(weierstrassP)),1n,2n)));
  const sign=quadraticResidues.has(norm)?-1n:1n;
  total=complexAdd(total,realScale(scale(logXi,sign),complexMultiply(completedZeta,conjugate(weierstrassP))));
  const residue=x=>((x%37)+37)%37;
  const u=logarithms.get(residue(A+10*B)),v=logarithms.get(residue(A+26*B));
  const term=realScale(neg(logXi),complexMultiply(completedZeta,conjugate(weierstrassP)));
  signs.forEach(([s,t],i)=>{
    const angle=((s*u+t*v)%6+6)%6;
    sexticForms[i]=complexAdd(sexticForms[i],complexMultiply(powers[angle],term));
  });
  pairs.forEach(([m,n],i)=>{
    const h=(m*u+n*v)%36;
    fourier[i]=complexAdd(fourier[i],realScale(logXi,angles[h]));
  });
  count++;
}
if(count!==1296||total[1][0]<=9n*scaleDenominator||total[1][1]>=10n*scaleDenominator)throw Error("archimedean certificate failed");
for(const value of sexticForms){
  if(value[1][0]<=0n && value[1][1]>=0n)throw Error("unseparated sextic component");
}
for(const value of fourier){
  if(value[0][0]<=0n && value[0][1]>=0n)throw Error("unseparated Fourier component");
}
const compact=a=>[floorDiv(a[0]*1000000n,scaleDenominator).toString(),ceilDiv(a[1]*1000000n,scaleDenominator).toString()];
console.log(JSON.stringify({
  count,real_times_1e6:compact(total[0]),imaginary_times_1e6:compact(total[1]),sextic_forms_times_1e6:sexticForms.map(z=>z.map(compact)),fourier_times_1e6:fourier.map(z=>z.map(compact))
}));
