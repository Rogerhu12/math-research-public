import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const {I,U,add,sub,mul,div,exp,log,sq,sqrt,scale,toFloat}=A;
const n=x=>Array.isArray(x)?x:I(String(x)),p=(...x)=>x.map(n).reduce(add),m=(...x)=>x.map(n).reduce(mul),d=(x,y)=>div(n(x),n(y)),upper=x=>toFloat(x)[1],L=170000;
function file(name,sha){const b=readFileSync(new URL('./2026-12-08-e68bc6c3-'+name+'.mjs',import.meta.url));
if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(name);return b.toString();}
function part(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<=i)throw Error(a);return s.slice(i,j);}
function change(s,a,b){if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);}
const four=file('R607-four-head-conjugacy-and-positive-ports','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const full=file('R607-complete-forced-shooting-ports','ff2804e50887f3438575510a05ac57cdfaa7b84d');
const pc=change(part(four,'export function widerPort','function pinned').replace('export ',''),"I(side?'.000281':'.000284')","I('.000250')");
const port=Function('A',pc+'\nreturn widerPort;')(A);
function capShift(A,port){
 const {I,U,add,div,mul,sq,exp,log,sqrt,toFloat}=A,n=x=>Array.isArray(x)?x:I(String(x)),p=(...x)=>x.map(n).reduce(add),m=(...x)=>x.map(n).reduce(mul),d=(a,b)=>div(n(a),n(b)),pow=(x,a,b)=>exp(d(m(a,log(n(x))),b));
 const Jmin=170000,N=3*Jmin,out=[];
 for(const i of [0,1]){
 const q=port(i,Jmin,0);
 const lk=pow(d(6,m(q.kt,N,N)),1,3),r=d('1.05',pow(N,1,3));
 const c=p(m('1.05',q.me,sqrt(p(m('1.5',pow(d(q.kt,6),1,3)),d(lk,m(3,pow(N,2,3)))))),
 m(r,q.dmRoot,lk,sqrt(d(q.kt,12))));
 const shift=m(sq(m(r,q.me)),2,'1.8',10000);
 const norm=p(1,m(pow('1.5',2,3),p(m(q.MU,sq(c)),shift)));
 out.push({tent:toFloat(c)[1],shift:toFloat(shift)[1],operator:toFloat(norm)[1]});}
 return out;}
const complex=capShift(A,port),real=d(19,L),rad=n('.00075'),cap=[];
for(const [side,c] of complex.entries()){if(c.operator>=[2710.564,14480.213][side])throw Error('complex translated graph');
 const a=log(d(['2710.564','14480.213'][side],real)),z=[];
 for(const k of [4,5]){let v=real,bin=1,fac=1;
  for(let i=1;i<=k;i++){bin=bin*(k+1-i)/i;fac*=i;let q=I(1);
   for(let j=0;j<i;j++)q=m(q,d(a,m(i,L,rad)));
   v=p(v,m(real,bin,fac,q,exp(I(i))));}
  z.push(v);
 }cap.push({h4:upper(z[0]),h5:upper(z[1]),h45:upper(sqrt(m(...z)))});
}
if(cap.some(x=>x.h45>=.001))throw Error('same-end polar loss');
// R619 uses the full actual cap on the opposite wing. Rescale before the
// exponentially small high read so that numbers below 2^-160 survive.
const two80=I(2n**80n),b=131072;
const scaled=change(four,'const normal=m(canon,small)','const normal=m(canon,exp(sub(m(80,log(I(2))),nrad)))');
const fsource=change(part(full,'const pre=','export function complete'),'const incoming=form(true),own=form(false);','return form(false);');
const own=Function('A','four','part',fsource)(A,scaled,part);
const remote=[0,1].map(i=>{const x=own(i,b,354),f=m(d(L,b),exp(m(-3,i?'.000281':'.000284',L-b)));
 const field=p(x.jac,m('1.146',i?'.144':'.226',x.cut));
 // Scale again inside the Euclidean norm to keep the last-bit fee small.
 const ys=[field,x.eta,x.kap].map(a=>m('1e18',a,f));
 return {C:d(sqrt(p(...ys.map(sq))),'1e18'),F:m(f,x.gauss)};
});
const max=(a,b)=>a[1]>b[1]?a:b,top=sq(sq(I(L))),R=I('25.3'),farJ=m(L,R),a=m(L,sub(m('.000060',R),I('.000795')));
const cone=m('1.408e39',d(p(2,farJ),170001),sq(p(1,L)),sqrt(p(1,2*L)));
// Compute large prefactor times tiny exponential as one scaled exponential.
const extra=m(exp(sub(log(cone),a)),sqrt(d(8,sub(m(2,a),I(14)))));
const transfer=m(sq(sq(R)),p(20,extra));
if(upper(transfer)>=8385150)throw Error('physical far transfer');
const rem=(k)=>d(m('1.001',2,top,transfer,max(remote[0][k],remote[1][k])),two80);
const C=p(m('1.001',top,'3.183e-38'),rem('C')),F=p(m('1.001',top,'3.011e-47'),rem('F'));
const B=d(p(m('5.034e10','3.183e-38'),m('231.464','8.629e21')),top),drive=p(F,m('5.859e-8',C)),feedback=m(C,B);
console.log(JSON.stringify({cap,scaledRemote:remote.map(x=>({C:upper(x.C),F:upper(x.F)})),transfer:upper(transfer),C:upper(C),F:upper(F),B:upper(B),drive:upper(drive),feedback:upper(feedback)}));