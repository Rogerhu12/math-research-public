import assert from "node:assert/strict";
// Outward rational arithmetic at scale 10^18. Upper bounds are used throughout.
const D=10n**18n;
function dec(s){const [a,b=""]=String(s).split(".");return BigInt((a||"0")+b.padEnd(18,"0"));}
const up=(a,b)=>(a+b-1n)/b;
const mul=(a,b)=>up(a*b,D), div=(a,b)=>up(a*D,b);
const r=div(D,1024n*D), r2=mul(r,r), r3=mul(r2,r);
const hi=dec("1.16"),lo=dec("1.14"),v=dec(".58"),curv=dec(".004");
const drift=div(v,lo),w0=mul(hi,mul(dec("32"),curv))+2n*v;
assert(w0<dec("1.32"));
const sim=dec("52.784"),wFirst=div(mul(hi,mul(sim,sim)),16n*D);
assert(wFirst<dec("203"));
const lin1=div(dec("205")+mul(dec("9.28"),r2),lo);
assert(lin1<dec("181")&&2n*D+mul(lin1,r)<dec("2.181"));
assert(mul(hi,mul(sim,dec("4.2")))<dec("258"));
const lin2=div(dec("1.32")+mul(dec("258"),r)+mul(dec("9.28"),r2),lo);
assert(lin2<dec("1.39"));
assert(mul(hi,lin2)+mul(dec("18.56"),r2)<dec("1.62"));
const d=[0,1,2,3,4].map(k=>dec(".000001")*6n*12n**BigInt(k));
const kc=div(d[2]+mul(curv,mul(d[0],r2)),lo);
assert(kc<dec(".00087"));
const bc=div(d[1]+mul(drift,mul(d[0],r)),lo);
assert(bc<dec(".000073"));
const kp=div(d[3]+mul(dec("2.01"),mul(d[0],r3)),lo)+mul(drift,mul(kc,r))+mul(curv,mul(bc,r2));
assert(kp<dec(".011"));
const deltaLap=div(d[4]+mul(dec("2.2"),mul(d[0],mul(r2,r2))),lo)
 +mul(drift,mul(kp,r))+mul(mul(bc,r3),dec("2.01"))+mul(dec(".009"),mul(kc,r2));
assert(deltaLap<dec(".111"));
const dA=mul(mul(hi,hi),kc)+mul(mul(dec("2.32"),curv),mul(d[0],r2));
assert(dA<dec(".0012"));
const dpSource=mul(dec("7.1"),mul(2n*d[0],r2))+mul(dec("2.55"),dA+mul(dec(".057"),mul(2n*d[0],r2)))+
 mul(dec(".31"),mul(bc,r));
const dtSource=mul(10n*d[0],r2);
assert(dpSource+2n*dtSource<dec(".0033"));
assert(div(mul(dec("1.07"),dec("2.14")),mul(dec(".152"),dec(".152")))<100n*D);
let term=D,expo=D;for(let i=1;i<=50;i++){term=div(mul(term,dec("10.5")),BigInt(i)*D);expo+=term;}
expo+=div(mul(term,dec(".21")),dec(".79"));assert(expo<37000n*D);
const E=mul(37000n*D,mul(dec(".0033"),2n*r3));assert(E<dec(".00000024"));
const gain=mul(mul(13n*D,dec(".21")),mul(25n*D,E))+dec(".00000000002");
assert(gain<dec(".000020"));
console.log(JSON.stringify({scale:String(D),r0:String(r),necessary: {coarseW:String(wFirst),coarseSlope:String(lin1),sharpSlope:String(lin2)},
constructed:{deltaKoverR2:String(kc),deltaKpoverR:String(kp),deltaLaplacian:String(deltaLap),upperBarrierDistance:String(E),gainLoss:String(gain)}}));
