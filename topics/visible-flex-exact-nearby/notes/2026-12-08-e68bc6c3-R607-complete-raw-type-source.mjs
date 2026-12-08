import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {forcedOutput,canonicalPort} from './2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.mjs';
function pinned(name,sha){const b=readFileSync(new URL(name,import.meta.url));if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(name);return b.toString();}
function part(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<=i)throw Error(a);return s.slice(i,j);}
const four=pinned('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const full=pinned('2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.mjs','ff2804e50887f3438575510a05ac57cdfaa7b84d');
const addition="const X0=I('.898'),chiF=I(side?'.000159047':'.000278767'),wr=I('1.726'),Wf=sidePair('.6443','1.1245'),Cf=sidePair('.5506','.4723');\n const Fr=d(chiF,m(Cf,Wf,sqrt(Wf))),Fc=d('.79',m(sq(X0),'.242')),Jr=d(1,m(Wf,sqrt(Wf)));\n const ecoef=(x,f)=>p(2,d(2,x),d(f,x)),Mr=m(sq(wr),chiF,Jr,ecoef(Cf,'1.513')),Mc=m('.79',ecoef('.242','1.531'));\n function up3(a,b,t){return m(a,exp(d(m(log(d(b,a)),t),R)));}\n function deriv3(a,b,t){const g=min(d(R,log(d(b,a))),sub(R,I(t)));return d(up3(a,b,p(t,g)),g);}\n function generic(realBound,nearBound,low){\n   const local=length=>m(Jb,low?max(ga,m(sqrt(I(709)),exp(m(nmat,dist)))):I(1),low?I(1):sqrt(length),length,nearBound);\n   const far=m(low?I(1):sqrt(L),Cy,realBound),corr=p(far,m(sqrt(K0),local(l)));\n   return m(normal,p(local(nl),d(m(beta,sqrt(K0),corr),crc)));\n }\n const aR=m(wr,Fr),aC=m(wr,Fc),fs=generic(deriv3(aR,aC,0),deriv3(aR,aC,dist),false);\n const mt=generic(Mr,up3(Mr,Mc,dist),false);\n const fl=generic(p(deriv3(Fr,Fc,0),m(nmat,Fr)),p(deriv3(Fr,Fc,dist),m(nmat,up3(Fr,Fc,dist))),true);\n";
function replace(s,a,b){if(!s.includes(a))throw Error(a);return s.replace(a,b);}
let factory=part(full,'const pre=','export function complete');
factory=replace(factory,'const incoming=form(true),own=form(false);','return [form(true),form(false)];');
factory=replace(factory,'loads+extra+tail','loads+extra+addition+tail');
factory=replace(factory,'weak:m(trace,weak)','fs:m(trace,fs),mt:m(trace,mt),fl:m(trace,fl),weak:m(trace,weak)');
factory=replace(factory,'return {weak,cut:polar','return {fs,mt,fl,weak,cut:polar');
const [incoming,own]=Function('A','four','part','addition',factory)(A,four,part,addition);
const m=(...v)=>v.map(A.I).reduce(A.mul),p=(...v)=>v.map(A.I).reduce(A.add),d=(a,b)=>A.div(A.I(a),A.I(b));
const scale=(b,factor)=>{const n=BigInt(b.ceilQ160)*factor[1],den=1n<<(160n-BigInt(b.scale2));return [0n,(n+den-1n)/den];};
const w=A.I('1.726'),c=A.I('.242'),gap=A.sub(A.I('.0018'),m('2.353704','.000759')),FI=A.I('4.014875e-8');
const ratioS=d(1,m(w,c,gap)),ratioM=p(2,d(2,c),d('1.531',c)),ratioL=m(A.sqrt(d('.14',FI)),A.sqrt(A.I(709)),A.exp(m(1062,'2.353704','.000759')),d(p(d(1,gap),1062),m(A.sq(w),c)));
for(const J of [65536,81920,98304,114688,131072])for(const side of [0,1]){
 const g=forcedOutput(A,side,J,354,canonicalPort),seed=incoming(1-side,J,354),here=own(side,J,354),row={};
 for(const [k,b] of [['fs',ratioS],['mt',ratioM],['fl',ratioL]]){
  const z=[scale(g.incident,seed[k]),scale(g.actual,b),here[k]],bound=k==='fl'?A.sqrt(z.map(A.sq).reduce(A.add)):z.reduce(A.add);
  row[k]={upper:A.toFloat(bound)[1],q160:bound[1].toString()};
 }
 console.log(JSON.stringify({side,J,row}));
}