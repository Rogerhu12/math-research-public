// Use the original exact physical-cap machinery on the measured five true waves.
import {readFileSync} from 'node:fs';
const original=readFileSync(new URL('../2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.mjs',import.meta.url),'utf8');
const patch=readFileSync(new URL('r634_two_physical_rows_at_24576.mjs',import.meta.url),'utf8');
const i=patch.indexOf('function exact('),j=patch.indexOf('const bytes=readFileSync'),k=patch.indexOf('const io=s.indexOf'),m=patch.indexOf('const check=');
if(!(0<i&&i<j&&j<k&&k<m))throw Error('unrecognized earlier evaluator');
const base=new Function('p',patch.slice(i,j)+patch.slice(k,m)+'return s;')(original);
const middle=JSON.parse(readFileSync(process.argv[2]));
const source=middle;
const body=`
function area(r,M){
 const a=div(log(div('1.671',M)),'.00384893');
 return mul(M,div(sub(exp(mul(a,r)),1),a));
}
const halves=['south','north'],N=1<<23,K=65536;
function decimal(x){
 if(!Number.isFinite(x)||x<0)throw Error('nonnegative original upper required');
 // 17-digit round-trip followed by explicit guard on the positive bound.
 return add(mul(x.toPrecision(17),'1.000000000001'),'1e-70');
}
function fraction(s){let t=s.split('/');return div(BigInt(t[0]),BigInt(t[1]||'1'))}
const km=fraction(middle.physicalMiddleLower);
lt(0,km,'same physical middle signed curvature');
function tentK(p,n){const h=n?min(p.l,pow(div(mul(6,p.D),mul(9,p.c,sq(n))),div(1,3))):Q(p.l);
 return add(p.R,mul(p.J,add(div(p.D,h),div(mul(9,p.c,sq(n),sq(h)),12),mul(100,h))))}
function pressureSwitch(p,n){
 const A=add(mul(rt('4.7'),add(69000,mul(3,n,'19.7'))),mul(2,rt('19.7')));
 const ell=min('.00029',pow(div(rt(div('19.7',p.mu)),mul(2,A)),div(2,3)));
 return mul(p.g1,add(mul(ell,A),rt(div('19.7',mul(ell,p.mu)))));
}
function capHardy(e,n){
 const Ac=Q(e?'.00270':'.00288'),Ci=capBudget(e,Ac),A=Q('.00264'),reserve=sub(Ac,A);
 const input=mul(rt(2),exp(mul('.009',n)),rt(add(div(1,Ci.l),div(Ci.l,3),div(mul(Ci.kt,sq(Ci.l),sq(mul(3,'2.011',n))),12))));
 const grad=div(3,mul('2.71828',reserve));
 const l=min(Ci.l,pow(div(6,mul(Ci.kt,sq(grad))),div(1,3)));
 const lift=min(rt(add(div(1,l),div(l,3),div(mul(Ci.kt,sq(l),sq(grad)),12))),
  rt(add(div(1,Ci.l),div(Ci.l,3),mul('1.5',pow(mul(div(Ci.kt,6),sq(div(1,mul('2.71828',reserve)))),div(1,3))))));
 const rootDensity=mul(rt(2),Ci.mu,input,lift);
 const map=div('5.227','.91952');
 lt(mul(map,'.0004'),A,'whole pressure translation');
 return mul(rt(2),map,rt(mul('1.977','1.008')),rootDensity);
}
function universal(e){
 const p=physical(e),t=e?'.0000034':'.0000046',ell=div(1,2**(e?17:18));
 const kn=add(p.R,mul(p.J,add(div(p.D,t),div(mul(9,p.c,sq(2*N),sq(t)),12),mul(100,t))));
 const w=mul(p.g0,add(mul(ell,rt('19.7')),div(rt(52),mul(3,N,rt(mul(p.mu,ell))))));
 const series=div(mul(w,rt(kn)),sub(1,pow(2,div(-1,3))));
 lt(series,e?'.67':'1.47','all omitted dyads');
 const v=min(...p.weak.map((a,j)=>div(a,p.r[j])));
 lt(260,v,'published calibration ratios');
 lt(add(div(v,rt('1.1')),series),v,'unrestricted H1/3 test positive pressure');
}
universal(0);universal(1);
const strongAll=[];
for(const e of [0,1]){
 const p=physical(e),side=halves[e],rr=middle.literalMiddle[e],op=realNorm(e).weak,rows=[];
 if(rr.length!==3||rr.some(x=>x.length!==7))throw Error('middle RMS dimensions');
 for(let col=0;col<7;col++){
  const j=middle.physicalOrders[e][col];
  if(!Number.isInteger(j)||j<2||j>15)throw Error('unpriced input mode');
  const r=decimal(middle.sourceCosts[e][0][col]),b=decimal(middle.sourceCosts[e][1][col]),ph=capHardy(e,j);
  const datum=div(mul(2,exp(mul('.009',j))),rt(mul('.995','.612')));
  lt(mul(datum,'1.3'),64,'initial scaled height');
  lt(mul(datum,'.024495',3,'2.011',j),64,'initial scaled derivative');
  const aa=mul(p.g1,add(mul('.00029',add(mul(rt('4.7'),69000),mul(2,rt('19.7')))),rt(div('19.7',mul('.00029',p.mu)))));
  const bb=mul(p.g1,'.00029',rt('4.7'),3,'19.7');
  lt(aa,1500,'far switch intercept');lt(bb,1,'far switch slope');
  const ex=exp(neg(mul('.0004',K)));
  const tail=div(mul(ph,add(1500,2*K),ex),sub(1,mul(2,ex)));
  lt(tail,1,'every far homogeneous pressure impulse');
  const sig=[];
  for(const hi of [0,...Array.from({length:16},(_,i)=>2**(i+1)-1)]){
   sig.push(mul(sq(pressureSwitch(p,hi)),2,add(mul(sq(r),tentK(p,hi)),sq(b))));}
  const strongCap=add(rt(add(...sig)),tail);
  const DL=rt(add(sq(add(mul(r,rt(tentK(p,K-1))),b)),sq(mul(ph,ex))));
  const lit=rt(add(mul('4.7',sq(decimal(rr[1][col]))),div(mul('3.099',sq(decimal(rr[2][col]))),km),mul(40,sq(decimal(rr[0][col])))));
  const whole=add(lit,mul(p.g1,decimal(source.nearForcing[e][1][col])),strongCap);
  const cost=mul('.396',whole,op);
  const tr=traceNorm(e,j,cost);
  const ao=mul(sub('.00264','.00002'),exp(neg(e?'.100':'.168'))),C=sub(ao,'.00004');
  lt(mul(div('5.227','.91952'),'.00035'),C,'terminal full physical L2 translation');
  const recovered=min(...[2048,4096,8192,12288,16384,24576,32768].map(h=>
    rt(add(mul(pow(add(1,sq(h)),div(1,3)),sq(cost)),sq(div(tr.M1,exp(mul(C,h+1))))))));
  const raw=mul(rt(div('5.227','.91952')),recovered);
  const high=div(mul(rt(2),div('5.227','.91952'),rt(mul('1.977','1.008')),tr.M1),exp(mul('.00035',262145)));
  rows.push({mode:j,initialPressureHardy:at(ph),fullPressureErrorL2:at(DL),strongCapAtMiddle:at(strongCap),literalMiddle:at(lit),trueMiddleE1:at(whole),wholeReactionHminusThird:at(cost),
    wholeReactionPhysicalL2:at(raw),reactionAfter262144:at(high),lowArm:at(tr.low),restArm:at(tr.rest)});
 }
 strongAll.push(rows);
}
return strongAll;
`;
const rows=new Function('middle','source',base+body)(middle,source);
console.log(JSON.stringify(rows));

