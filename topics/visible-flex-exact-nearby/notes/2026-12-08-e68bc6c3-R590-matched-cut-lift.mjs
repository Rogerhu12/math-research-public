import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,scale,toFloat}=Q;
const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),top=x=>toFloat(x)[1];
const read=n=>readFileSync(new URL('./2026-12-07-e68bc6c3-'+n,import.meta.url),'utf8');
const rows=JSON.parse(readFileSync(process.argv[2],'utf8'));
const mid=JSON.parse(read('R539-middle-radial-coefficient-receipt.json'));
const outer=JSON.parse(read('R539-outer-polar-coefficient-receipt.json'));
const e=div(U,I(4096)),J=mul(I('.082'),e),u=I('1.002'),a=exp(mul(u,e));
function correction(side){
 const c=I(side?'.009734':'.018316'),H=I(side?'9.401417e-11':'7.138424e-11'),H1=I(side?'1.326e-8':'1.010e-8');
 const H2=div(scale(H1,3),mul(exp(U),I('.005'))),p=mul(sq(c),H),ang=prod(J,sq(c),H1),v=mul(J,p);
 const frame=[v,prod(c,a,H),prod(c,a,J,H1),prod(sq(a),H,add(div(I(8),e),u)),prod(sq(a),H1,add(U,mul(u,J))),prod(sq(a),add(mul(J,H2),mul(u,H)))];
 return {frame,gradient:mul(e,add(sq(p),sq(ang))),value:mul(e,sq(v))};
}
const b=[correction(0),correction(1)];
const integral=sum(mul(I(7),sqrt(add(b[0].gradient,b[1].gradient))),mul(I('.01'),sqrt(add(b[0].value,b[1].value))));
const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);};
let s=read('R568-complete-positive-graphs.mjs');
s=s.slice(s.indexOf('const sum='),s.indexOf('export function'));
s=once(s,"I('1.681389e-9')","I('2.824e-11')");
s=once(s,"mul(I('1.25'),I(x))","I(x)");
s=once(s,"i===56,I('1.235')","false,I('1.235')");

function compare(side){
 const [v,p,a,x,m,cn]=b[side].frame,c=I(side?'.009734':'.018316'),w=mul(c,exp(mul(u,e))),W=I('4.4'),j=div(U,mul(W,sqrt(W)));
 const dW=sum(mul(I(2),v),prod(I(2),I('1.516'),p),sq(p),prod(I(2),I('.516'),a),sq(a));
 const dj=prod(I('1.5'),j,div(dW,W));
 const dA=sum(mul(j,add(x,m)),prod(I('2.97'),dj));
 const dF=sum(prod(I('2.881'),x),prod(I('2.95'),cn),prod(I('.022'),m),mul(x,cn),sq(m),prod(I('2.52'),dW));
 const dv=prod(sq(w),sum(prod(I('5.04'),dj),prod(I(3),div(j,W),dF),prod(I('7.5'),I('.000141'),div(j,sq(W)),dW)));
 const Ucut=I(side?'912349.314':'12255.772'),perp=I('8.108405'),zeta=I(side?'.006179':'.028177');
 const gi=div(sum(div(I(2),I('.045')),prod(I(4),sq(zeta),e,Ucut)),sub(U,prod(I(2),sq(zeta),sq(e))));
 const vi=sum(prod(I(2),e,Ucut),mul(sq(e),gi));
 const delta=sum(mul(dA,gi),mul(dv,vi)),old=I(side?'.000042963279':'.000003793837');
 const epsGrip=prod(I('1e-8'),add(Ucut,perp)),total=add(delta,epsGrip);
 const correction=t=>div(t,sub(U,t));
 return Object.fromEntries(Object.entries({dW,dA,dF,dv,gi,vi,delta,newMinusOldNatural:correction(delta),newMinusOldRaw:add(correction(delta),old),epsGrip,relativeToOldNaturalWithGrip:correction(total)}).map(([k,x])=>[k,top(x)]));
}

function solveLow(side){
 const c=I(side?'.009734':'.018316'),H=I(side?'9.401417e-11':'7.138424e-11'),H1=I(side?'1.326e-8':'1.010e-8');
 const cb=I(side?'1.398':'2.88'),ratio=I(side?'.0041':'.020'),twom=I(side?'.0010':'.0066');
 // On either original cut collar g'=0; only the north constant metric homothety remains.
 const f=I('1.00000000001'),bM=prod(f,cb,div(twom,I(2))),small=I('0.000001');
 const mixed=add(bM,small),mtheta=sum(prod(I(3),I('2.51'),I(97),bM),mul(I(138),small));
 const w=mul(c,exp(mul(u,e))),dw=prod(I(2),w,sum(prod(I('2.95'),I('1.516')),prod(I('.011'),I('.516'))));
 const ct=sum(mtheta,prod(u,sum(prod(f,ratio,cb),scale(small,2))),prod(I('2.52'),w,I('1.516')));
 const W=I('4.4'),jj=div(U,mul(W,sqrt(W)));
 const Dt=mul(jj,sum(ct,prod(I('1.5'),I('2.881'),div(dw,W))));
 const [v,p,angle,rr,m,cc]=b[side].frame;
 const Wchange=sum(scale(v,2),prod(I('3.032'),p),sq(p),prod(I('1.032'),angle),sq(angle));
 const Dlift=mul(jj,add(cc,prod(I('1.5'),I('2.881'),div(Wchange,W))));
 const CutW=sum(prod(I('3.032'),c,H),sq(mul(c,H)));
 const Davg=mul(jj,sum(mul(u,H),prod(I('1.5'),I('2.881'),div(CutW,W))));
 const mismatch=sum(mul(e,Dt),Dlift,Davg);
 const pp=prod(sq(c),H),aa=prod(J,sq(c),H1),value=mul(J,pp);
 const mid=mul(jj,add(mixed,m)),gg=mul(jj,I('2.95'));
 const fr=add(mul(mismatch,pp),mul(mid,aa)),fa=add(mul(mid,pp),mul(gg,aa)),fv=mul(I('.01'),value);
 return {Dt:top(Dt),diffD:top(mismatch),costSquare:mul(e,sum(sq(fr),sq(fa),sq(fv)))};
}

const low=[solveLow(0),solveLow(1)],lowFee=top(sqrt(add(low[0].costSquare,low[1].costSquare)));
const ground=Function(...Object.keys(Q),s+'\nreturn natural;')(...Object.values(Q))(mid,outer,{jets:rows.middle,s:rows.polar[0].jets,n:rows.polar[1].jets},{field:(_base,side,region)=>region==='near'?b[side].frame:Array(6).fill(Z),amplitude:div(I('2.824e-11'),I(16)),robin:[1.719,1.399],force:.000141});
if(ground.summary.some(r=>r.T>=.005)||top(integral)>=2.80e-15)throw Error('cut budget');
console.log(JSON.stringify({width:'1/4096',frame:b.map(r=>r.frame.map(top)),weakIncrement:top(integral),projectedFee:lowFee,Dt:low.map(r=>r.Dt),deltaD:low.map(r=>r.diffD),T:ground.summary.map(r=>r.T),form:[0,1].map(compare),positiveF:ground.summary.map(r=>r.F),robin:ground.robin}));