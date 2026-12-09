// Complete physical cap graphs on separated angular bands, both directions.
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const {I,U,add,sub,mul,div,sqrt,exp,log,toFloat}=A;
const sum=(...x)=>x.map(I).reduce(add),prod=(...x)=>x.map(I).reduce(mul);
const quotient=(x,y)=>div(I(x),I(y)),square=x=>prod(x,x);
const power=(x,n,d=1)=>exp(prod(quotient(n,d),log(I(x))));
const min=(x,y)=>I(x)[1]<I(y)[1]?I(x):I(y);
const max=(x,y)=>I(x)[1]>I(y)[1]?I(x):I(y);
function lt(a,b,label){if(I(a)[1]>=I(b)[0])throw Error(label);}
function pinned(name,sha){
 const bytes=readFileSync(new URL('./'+name,import.meta.url));
 if(createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')!==sha)
  throw Error('pinned source '+name);
 return bytes.toString();
}
pinned('2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs','7f6bc48900087f2fd2fe174210849a15fe3d9ab9');
const original=pinned('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const start=original.indexOf('export function widerPort'),end=original.indexOf('function pinned',start);
if(start<0||end<=start)throw Error('full cap source boundaries');
const portSource=original.slice(start,end).replace('export ','')
 .replace("I(side?'.000281':'.000284')","I('.000250')");
if(!portSource.includes("s=I('.000250')"))throw Error('actual translated collar');
const port=Function('A',portSource+'\nreturn widerPort;')(A);
const caps=[0,1].map(side=>port(side,170000,0));
const rc=prod(power('1.5',2,3),'.72901113294712');
lt(quotient(1,sqrt(prod(rc,power(quotient(108,125),1,3)))),'1.05','every nonzero reference mode');
lt(quotient(1,sqrt(quotient(prod(rc,power(3,2,3)),prod(6,power(quotient(5,6),1,3))))),'1.69','actual reference mean');

export function capLift(side,j){
 if(![0,1].includes(side)||!Number.isSafeInteger(j)||j<0)throw Error('cap or angular order');
 const q=caps[side],n=3*j;
 if(!Number.isSafeInteger(n))throw Error('physical order');
 const r=j?quotient('1.05',power(n,1,3)):I('1.69');
 const ell=j?min(q.l,power(quotient(6,prod(q.kt,n,n)),1,3)):q.l;
 const energy=sum(quotient(1,ell),quotient(ell,3),quotient(prod(q.kt,n,n,square(ell)),12));
 const c=sum(prod(r,q.me,sqrt(energy)),prod(r,q.dmRoot,ell,sqrt(quotient(q.kt,12))));
 return {r,c,ell};
}

// D=max(1,|j|), all true cap modes retained internally. Both input/output
// orientations have this bound. The low band is m<=|j|<=M.
export function capRectangle(side,J,m,M){
 if(![0,1].includes(side)||![J,m,M].every(Number.isSafeInteger)
   ||J<667||m<0||m>M||M>=J)throw Error('separated cap bands');
 const q=caps[side],high=capLift(side,J),low=capLift(side,m);
 const lowC=m?low.c:max(low.c,capLift(side,1).c);
 const translated=prod(power('1.5',2,3),sum(prod(q.MU,high.c,lowC),
   prod(36000,square(q.me),high.r,low.r)));
 const normalized=prod(sqrt(prod(2,J,Math.max(1,M))),translated,
   exp(prod('-.00075',J-M)));
 return {translated,normalized};
}
export function capData(side){
 if(![0,1].includes(side))throw Error('side');
 const q=caps[side];
 return {MU:q.MU,me:q.me,dm:q.dmRoot,kt:q.kt,l:q.l};
}
if(process.argv[1]?.endsWith('R617-separated-physical-cap-bands.mjs')){
 const cases=[
  [68000,0,1023,['1.337e-13','5.293e-13']],
  [68000,1024,16383,['2.582e-9','1.203e-8']],
  [68000,16384,24575,['.000001157','.000006075']],
  [68000,24576,32767,['.000617259','.003256976']],
  [68000,32768,40959,['.320208','1.693605']],
  [71000,32768,40959,['.03447349','.18237418']],
  [71000,40960,49151,['17.54848','92.97868']],
  [49152,0,16383,['.06343743','.25043345']],
  [49152,16384,24575,['1.359019','7.124709']],
  [49152,24576,32767,['725.393591','3819.977555']]
 ];
 const rows=[];
 for(const [J,m,M,limits]of cases)for(const side of [0,1]){
  const result=capRectangle(side,J,m,M);
  lt(result.normalized,limits[side],'complete separated cap rectangle');
  rows.push({side,J,m,M,translated:toFloat(result.translated)[1],
   normalized:toFloat(result.normalized)[1],strictUpper:limits[side]});
 }
 console.log('R617_SEPARATED_PHYSICAL_CAPS '+JSON.stringify({
  referenceAllNonzero:'1.05 n^(-1/3)',referenceMean:'1.69',
  opticalShift:'.00075',physicalShift:'.000250',
  data:caps.map((_,side)=>Object.fromEntries(Object.entries(capData(side)).map(([k,v])=>[k,toFloat(v)[1]]))),
  gates:22,rows}));
}
