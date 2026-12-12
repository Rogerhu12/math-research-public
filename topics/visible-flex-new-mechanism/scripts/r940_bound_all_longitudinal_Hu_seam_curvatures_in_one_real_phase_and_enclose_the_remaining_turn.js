'use strict';
function verifyHuCurvatureContrast() {
  const gcd=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b];}return a;};
  function Q(n,d=1n) {n=BigInt(n);d=BigInt(d);if(d<=0n)throw Error('nonpositive denominator');const g=gcd(n,d);return [n/g,d/g];}
  const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const sub=(x,y)=>Q(x[0]*y[1]-y[0]*x[1],x[1]*y[1]);
  const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
  const div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]);
  const lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
  const square=x=>mul(x,x),one=Q(1),v=Q(3,10),R=Q(270259,1000000),L=Q(2,5),k=Q(997,310),D=Q(43,25);
  const A=Q(15911,1000),B=Q(5179,1000);
  if(!lt(div(D,mul(R,L)),A)||!lt(div(sub(square(D),one),square(R)),square(B)))throw Error('invalid outward coefficients');
  const du=div(v,Q(64));let C=Q(0),Jp=Q(0);
  for(let i=1;i<=64;i++){
    const z=mul(Q(i),du),x=div(mul(B,z),Q(2));
    if(!lt(x,Q(4,5)))throw Error('Taylor argument');
    // (exp(x)-1)/x has positive coefficients. Every term after order 13
    // is at most 4/75 times its predecessor on this interval.
    let term=one,sum=one;
    for(let m=1;m<=12;m++){term=div(mul(term,x),Q(m+1));sum=add(sum,term);}
    term=div(mul(term,x),Q(14));sum=add(sum,div(term,sub(one,Q(4,75))));
    const bound=div(mul(mul(A,z),sum),Q(2));
    C=add(C,mul(du,bound));Jp=add(Jp,mul(du,square(bound)));
  }
  if(!lt(C,Q(480384,1000000))||!lt(Jp,Q(1095410,1000000)))throw Error('right sums');
  if(!lt(add(square(Jp),square(div(C,L))),square(k)))throw Error('phase leaves the allowed range');
  const angle=Q(35,100),sinLower=sub(angle,div(mul(angle,square(angle)),Q(6)));
  if(!lt(Jp,mul(k,sinLower)))throw Error('initial turn');
  const final=add(angle,div(sub(div(Q(355,113),Q(5)),v),R));
  if(!lt(final,Q(1565,1000))||!lt(Q(1565,1000),div(Q(333,106),Q(2))))throw Error('remaining turn');
  return {contrast:'43/25',CUpper:'0.480384',JPrimeUpper:'1.095410',turnUpper:'1.565'};
}
if(typeof module!=='undefined')module.exports=verifyHuCurvatureContrast;
if(typeof require!=='undefined'&&require.main===module)console.log(verifyHuCurvatureContrast());
