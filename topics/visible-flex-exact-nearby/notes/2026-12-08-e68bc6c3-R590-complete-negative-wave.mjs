import {I,U,add,sub,mul,div,exp,log,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const p=(...v)=>v.map(I).reduce(mul),s=(...v)=>v.map(I).reduce(add),d=(a,b)=>div(I(a),I(b)),sq=a=>p(a,a);
const lt=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('failed enclosure '+JSON.stringify([toFloat(I(a)),toFloat(I(b))]));};
const w='1.724', iw2=d(1,sq('.99')), u='.4', du='1.4e-8', dw='1.02e-11';
const xi='2.308e-7',h='.00342',pb='2.137',ab='1.891', B='.385',W='.627',M='4.3',S=8;
const z=['3.673e-10','1.217e-8','2.151e-9','3.834e-6','9.743e-7','2.128e-7'];
const pulse=[p(sq(h),'2.32'),p(h,'2.32'),p(sq(h),'.789'),'2.32',p(h,'.789'),p(sq(h),'3.14')];
function box(ez,ep,cm) {
 const dp=s(p(w,z[1],ez),p(xi,pulse[1],ep)),da=s(p(w,z[2],ez),p(xi,pulse[2],ep)),dv=s(p(z[0],ez),p(xi,pulse[0],ep));
 const df=(i,j,P,T)=>s(p(z[i],ez),p(xi,ep,iw2,s(pulse[i],p(u,pulse[j]))),p(du,iw2,P),p(2,dw,T));
 const P=cm?'4.92':pb,A=cm?'4.35':ab;
 return {dp,da,dv,ds:df(3,1,P,cm?16:9),dm:df(4,2,A,cm?10:M),db:df(5,1,P,cm?115:52),
 dW:s(p(2,dv),p(iw2,s(p(2,P,dp),p(2,A,da),p(2,dw,s(sq(P),sq(A))))))};
}
const r=box(1,1,false),c=box(exp(p(46,'2.57','.008')),exp(p(3,'2.57','.008')),true);
const L=s(S,d(sq(M),B)),dL=s(r.ds,d(p(2,M,r.dm),B),d(p(sq(M),r.db),sq(B)));
const dg=s(du,p(2,s(d(p(r.dp,L),W),d(p(pb,dL),W),d(p(pb,L,r.dW),sq(W)))));
lt(dg,'.0011');lt(r.dp,'6.23e-7');lt(r.da,'3.72e-8');lt(r.dW,'3.43e-6');lt(r.dm,'5.81e-6');lt(r.db,'1.3e-6');
function res(b,SS,MM,CC,WW,base){
 return s(base,p(CC,b.ds),p(SS,b.db),p(2,MM,b.dm),p(iw2,s(p('3.281e-6',WW),p('.93',b.dW),p(2,dw,'.93',WW))));
}
lt(res(r,8,'4.3',51,'7.04','2.4e-9'),'.00061');
lt(res(c,15,'9.58',114,52,'1e-8'),'.03');
const f=(j,a)=>s(p('2.3',a),j);
const v=f(c.dv,'1.621'),vv=f(c.dp,'2.136'),aa=f(c.da,'1.890');
lt(vv,'4.92');lt(aa,'4.35');lt(s(p(2,v),p(iw2,s(sq(vv),sq(aa)))),52);
const oldp=p('2.3','2.136'),olda=p('2.3','1.890');
lt(s(1,p(iw2,s(p('2.3','3.368'),p('1.1',oldp))),c.ds),15);
lt(s(1,p(iw2,s(p('2.3','45.55'),p('1.1',oldp))),c.db),114);
lt(s(p(iw2,s(p('2.3','2.003'),p('1.1',olda))),c.dm),'9.58');
const sig=I('.001525'),two=p('1.963846524',d('1.14','.86')),y=p(two,sig);
lt(s(y,'.00004'),'.00401975552');lt(s(d(p('3.417419',sig),'.86'),'.00092'),'.008');
const r1=I('.00073816383'),r2=I('.00264056563'),r3=I('.00347439830');
const d1='.007341249',d2='.014204046',d3='.023453533',d4='.042495611';
const inc=sub(sub(sig,s(p(r1,d1),p(sub(sig,r1),d2))),I('.00004'));
const test=s(y,p(r1,d1),p(sub(r2,r1),d2),p(sub(r3,r2),d3),p(sub(y,r3),d4),'.00004');
lt('.0014683',inc);lt(test,'.004085');lt(d(p('1.042496','1.14',exp(I('.256'))),'.739814705'),'2.28');
const targets=[[25,'3.1',-44],[46,2,-43],[4096,'2.1',-30],[8192,3,-22],[16384,'8.1',-7]];
for(const [k,m,n] of targets){const J=262144;
 const t=s(log(I(8)),230,p(3,log(I(J+1))),p(3,log(I(k+1))),p('-.0014683',J),p('.004085',k));
 const tails=p(sub(U,exp(I('-.0028966'))),sub(U,exp(I('-.00817'))));
 lt(sub(t,p('.5',log(tails))),s(log(I(m)),p(n,log(I(10)))));
}
console.log(JSON.stringify({r:toFloat(r.dW)[1],g:toFloat(dg)[1],truePhase:[toFloat(inc)[0],toFloat(test)[1]],remote:targets}));
