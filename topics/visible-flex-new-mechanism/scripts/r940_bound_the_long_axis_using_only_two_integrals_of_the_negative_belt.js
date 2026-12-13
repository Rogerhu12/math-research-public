'use strict';
// All arithmetic uses integers in units of 2^(-44).
// Each upper endpoint is rounded up, each lower endpoint down.
const S=1n<<44n, N=512n, D=128n;
const up=(a,b)=>(a+b-1n)/b;
const low=(a,b)=>a*b/S, high=(a,b)=>up(a*b,S);
const quot=(a,b)=>up(a*S,b);
function rt(a){
  let w=S*a,x=3n*S,y;
  while((y=(x+w/x)>>1n)<x)x=y;
  return x*x===w?x:x+1n
}
function B(i,j,upper){
  let u=2n*i*j;
  let v=(3n*N+i)**2n+i*i+u;
  return upper?up(S*u,v):S*u/v
}
let boxes=0n;
let best=-10n*S, index=[];
for(let i=0n;i<N;i++)for(let j=0n;j<N;j++){
  let y=i*S/N,Y=(i+1n)*S/N,x=3n*S+y,X=3n*S+Y;
  let L=16n*S-low(x,x), w=B(i,j,false), W=B(i+1n,j+1n,true);
  let H=X+high(S-j*S/N,Y);
  let z=quot(high(H,W),S-W),Q=high(z,z);
  if(Q>=S)throw Error('arcsine');
  let A=S+up(Q,6n)+quot(3n*high(Q,Q),40n*(S-Q));
  let U=S+up(20000n*high(H,A),31415n);
  function verify(u0,u1){
    // 1.112/(1 + 0.23 e) with endpoints e=u0/D,u1/D.
    let g=w*1112n*D/(1000n*D+230n*u1),G=up(W*1112n*D,1000n*D+230n*u0);
    let lam=S*(S-up(high(L,high(G,G)),6n))/(S+up(high(L,G),4n));
    let u=low(lam,g),v=S+low(x-2n*S,u)/2n;
    let V=rt(quot(L,low(x,low(u,u)+2n*u0*u/D)+low(v,v)));
    let t=high(G,V),T=high(t,t);
    if(V>=3n*S||T>=S||lam<=0n||high(U,t)>=S)throw Error('range');
    let F=S+quot(T,2n*(S-T));
    let C;
    if(2n*(D-u1)*V>5n*S*D)C=up(25n*D*high(F,F),4n*(D-u1));
    else C=high(5n*V,F)-low(V,V)*(D-u1)/D;
    let excess=U-x-S+high(high(U-lam,G),C);
    if(excess*1000n>=-12n*S&&u1-u0>1n){let h=(u0+u1)/2n;verify(u0,h);verify(h,u1);return}
    boxes++;
    if(excess>best){best=excess;index=[i,j,u0,u1].map(Number)}
  }
  verify(0n,D)
}
if(best*1000n>=-12n*S)throw Error('insufficient separation');
console.log({boxes:Number(boxes),index,bestUnits:best.toString(),scale:S.toString()});
