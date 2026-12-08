import {readFileSync} from 'node:fs';
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,Z,U,add,sub,mul,div,sq,sqrt,scale,rat,toFloat}=Q;
const sum=(...z)=>z.reduce(add,Z),p=(...z)=>z.reduce(mul,U),up=z=>toFloat(z)[1];
const norm=(...z)=>sqrt(sum(...z.map(sq)));
const read=name=>readFileSync(new URL('./2026-12-07-e68bc6c3-'+name,import.meta.url),'utf8');
function supportUpper(){
 let src=read('R580-interior-physical-lock.mjs');
 src=src.slice(src.indexOf('function support(){'),src.indexOf('export function lockedTube'));
 const one=(a,b)=>{if(src.split(a).length!==2)throw Error(a);src=src.replace(a,b)};
 one('function support(){','function support(xiValue){');
 one('n=q(72)','n=q(138)');one("xi=q('1e-6')","xi=q(xiValue)");
 one("N=sum(q('1.882e-7'),m(J,q('1.885e-9')))","N=sum(m(q(2),J,q('1.885e-9')),m(q('.00494'),xi))");
 one("if(rt(sum(sq(op),sq(et)))>=q('.00000090')||strong>=q('6.5e-9'))throw Error('support failed');","");
 one('return {field:Number(op)/1e42,amplitude:Number(et)/1e42,strong:Number(strong)/1e42};',`
 const L3=m(L,L,L), dn=rt(d(m(q(4),L3),q(3))), hn=rt(d(m(q(23),L3,sq(L)),q(15)));
 const ap=sum(m(dd,A),d(dw,q('2.46'))),aq=m(ds,A1),bp=m(ds,A),bq=m(dg,A1),cp=d1,cq=sum(val,m(dp0,A));
 return {dd,ds,dg,dp0,et,dg1:rt(sum(sq(sum(m(dn,ap),m(hn,aq))),sq(sum(m(dn,bp),m(hn,bq))),sq(sum(m(dn,cp),m(hn,cq)))))};
 `);
 const f=Function(src+'\nreturn support;')();
 let cost=Z;const n=512n,u=21710001n,D=10n**42n;
 for(let i=1n;i<=n;i++)cost=add(cost,rat(f(((u*i+n-1n)/n)+'e-14').dg1,D));
 return {cost:mul(cost,rat(u,n*10n**14n)),q:Object.fromEntries(Object.entries(f(u+'e-14')).map(([k,z])=>[k,rat(z,D)]))};
}
const {cost,q}=supportUpper();
// Outwardly rounded complete Bernstein inputs from 48000102749, in
// left, middle-coefficient, right order. The middle correction is
// 2*c(0)-(c(-s)+c(s))/2 as required by a quadratic Bernstein hull.
const input=[
 ['9.35216e-18','7.20559e-19','2.05499e-15','1.431269e-11','9.66670e-12','7.70379e-16','1.53700e-13','7.75567e-13','4.57661e-14'],
 ['7.93623e-18','3.77416e-19','1.15716e-15','1.684833e-11','1.159031e-11','7.44750e-16','1.94037e-13','3.41361e-13','5.05783e-14'],
 ['1.001194e-17','7.20777e-19','2.05588e-15','1.942403e-11','1.351391e-11','7.28502e-16','2.34313e-13','6.78633e-13','5.62406e-14']
];
const triples=input.map(row=>{
 const [rn,b,w,h,eta,c,v,dt,da]=row.map(I);
 const local=add(norm(add(mul(dt,q.dd),mul(da,q.ds)),add(mul(dt,q.ds),mul(da,q.dg)),mul(v,q.dp0)),mul(eta,q.et));
 const residual=sum(p(I('1.000461'),rn),b,p(I('1.000461'),I('4.283e-8'),eta),
     p(I('1.02e-8'),add(h,w)),p(I('1.6032e-7'),eta),p(I('.000128'),w),
     p(I('.000130'),c),local,cost,I('9.491e-19'));
 const y=sum(w,I('4.954e-14'),mul(I(209199),residual));
 return [add(y,c),add(y,h)];
});
const high=(a,b)=>a[1]>b[1]?a:b;
function box(x,ys){
 if(sub(add(ys[0],ys[2]),scale(ys[1],2))[0]<=0n)throw Error('convexity');
 const t=scale(add(U,div(x,I('2.1709999999e-7'))),1,2),a=sub(U,t);
 const ev=(s,t)=>sum(p(ys[0],sq(s)),p(scale(ys[1],2),s,t),p(ys[2],sq(t)));
 return high(ev(a,t),ev(t,a));
}
let x=I('2.170102097e-7'),Y,E;
for(let k=0;k<8;k++){
 Y=box(x,triples.map(z=>z[0]));E=box(x,triples.map(z=>z[1]));
 x=div(add(I('2.535e-10'),mul(I('31.509222160'),E)),I('.00517906290'));
}
const eta=scale(sum(I('1.158981e-11'),mul(x,I('8.860658e-6')),Y),1,16);
const kw=sum(I('4.362e-14'),I('1.223e-17'),mul(x,I('9.551e-12')),Y);
console.log(JSON.stringify({vertices:triples.map(t=>t.map(up)),shellRemainder:up(cost),energy:up(E),oldTrialRemainder:up(Y),xi:up(x),eta:up(eta),kw:up(kw)}));
