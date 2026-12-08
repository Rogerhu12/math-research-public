import {I,add,sub,mul,div,sqrt,exp,log,neg,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const plus=(...x)=>x.map(I).reduce(add), prod=(...x)=>x.map(I).reduce(mul);
const ratio=(x,y)=>div(I(x),I(y));
const power=(x,p,q=1)=>exp(prod(ratio(p,q),log(I(x))));
const hyp=(x,y)=>sqrt(plus(prod(x,x),prod(y,y)));
const upper=k=>toFloat(I(k))[1];
const lower=k=>toFloat(I(k))[0];
export function portsAndImpulses(){
 const density=prod(ratio('.5',prod('1.73','4.5')),power('1.682',-2,3));
 const curve=prod('1.008','1.682',2);
 const r=I('.00048'),N=16384;
 const translated=prod(power('1.682',1,6),
   sqrt(ratio(prod('1.008',3),prod('.89','.56'))),sqrt(I(709)),exp(prod(354,curve,r)));
 const tail=j=>prod(sqrt(I(2)),135,exp(neg(prod(r,j))));
 const lowerGamma=prod(power(ratio(2,3),1,3),sqrt(prod('.72',power(5,-1,3),power(2,-2,3))));
 const gmin=prod('.44',power(N,-1,6));
 const headMin=prod(gmin,sqrt(sub(density,prod(tail(N),tail(N)))));
 const aMin=ratio(power('.627',3,2),'7.526');
 const strong=prod('6.088852',ratio(2,sqrt(aMin)));
 const weak=ratio('6.646967',sqrt(aMin));
 const drift=prod('1.726','4.427','1.976','1.292');
 const imp=prod('6.646967','1.56',sqrt(drift));
 const hh=prod('.3951',strong,weak);
 const hp=plus(prod('.3951',strong,imp),prod('.5',sqrt(I('3.1')),strong,sqrt(prod(17,'1.976','1.292'))));
 const pp=I('5543.577');
 const green=prod('.5',plus(hh,pp,hyp(sub(pp,hh),prod(2,hp))));
 const n=1062,a=25,ad=21000,c=3,cd=1275,d=53,dd=14400;
 const gh=hyp(a,plus(ad,prod(a,n))),gp=plus(cd,prod(c,n));
 const columns=[[gh,gp],[I(0),I(1)]];
 const tests=[[prod(16,gh),prod(16,gp)],
   [hyp(prod(c,n),plus(prod(cd,n),prod(c,n,n))),plus(prod(dd,n),prod(d,n,n),133)]];
 const matrix=tests.map(([h,p])=>columns.map(([g,b])=>
    plus(prod(h,plus(prod(485,g),prod(1133,b))),prod(p,plus(prod(1133,g),prod(5544,b))))));
 const row0=plus(matrix[0][0],prod(2200,matrix[0][1]));
 const row1=plus(ratio(matrix[1][0],2200),matrix[1][1]);
 return {trace:{curve:upper(curve),translated:upper(translated),rawMinimum:lower(sqrt(density)),
       gammaMinimum:lower(lowerGamma),headMinimum:lower(headMin),headInverse:upper(ratio(1,headMin)),
       high16384:upper(prod(2,tail(N))),high34816:upper(prod(2,tail(34816))),high245760:upper(prod(2,tail(245760)))},
     green:{hh:upper(hh),hp:upper(hp),pp:upper(pp),whole:upper(green),histories:matrix.map(r=>r.map(upper)),
       scaledRows:[upper(row0),upper(row1)]}};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('R615-trace-and-causal-coordinates.mjs'))
 console.log(JSON.stringify(portsAndImpulses()));
