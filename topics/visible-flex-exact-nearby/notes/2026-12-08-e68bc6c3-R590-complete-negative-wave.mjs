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

// The current forward curvature labels and their symmetric physical boxes.
const old=[['.6395','1.262','13.665',5535],['.8583','1.134','9.635',3906]];
const cur=[['.65153486','1.23844405','10.335965','7752.265091'],['.87443078','1.11321189','6.964910','5525.569021']];
const rho=I('1.8'),factor=I('6.65');
const cz=w=>p(138,s(p(sq('1.724'),w),p('.40','1.724','1.217e-8')));
lt(s(cz(z[3]),p(9,xi,'2.32')),p(rho,'.0009'));
lt(s(cz(z[4]),p(9,xi,h,'.789')),p(rho,'.0009'));
lt(s(cz(z[5]),p(9,xi,sq(h),'3.14')),p(rho,'.0009'));
lt(p(rho,d(sqrt(I(93)),'2.646')),factor);
lt(p('.0008',d(4,35),'3.1',sub(factor,rho),'5.505'),'.008');
lt(p(sq('1.808'),d(1,p(...Array(4).fill('.989')))),factor);
const weights=[['199.392019','24.786253','335.923091','13.839406','2.389210','6.084562'],['1171.352359','4.101002','78.210935','.731171','10.643271','.387733']];
const ext=[],inner=[];
for(let i=0;i<2;i++){
 const terms=([m,M,b,c])=>[sub(d(sq(M),sq(m)),U),d(s(p(12,M,c),p(9,sq(b))),sq(m)),d(p(M,b),sq(m)),p(M,s(d(s(p(12,M,c),p(9,sq(b))),sq(sq(m))),sq('4.59')))];
 const oldTerms=terms(old[i]),newTerms=terms(cur[i]),gg=i?'1.326':'1.309',ff=i?'1.254':'1.238';
 for(let j=0;j<4;j++)lt(newTerms[j],p(oldTerms[j],j===3?ff:gg));
 const [rad,f,g,reg,body,face]=weights[i];ext.push(s(p(i?1:'.864',s(rad,p(f,factor),p(g,gg))),reg));inner.push(s(p(body,factor),p(face,ff)));
}
const minInvRay=p('.919527167','.89830158',exp(I('-.006101509'))),maxInvRay=p('.919527626','1.14360110',exp(I('.255926759')));
lt('.820988',minInvRay);lt(maxInvRay,'1.358273');lt(d(maxInvRay,minInvRay),d('1.38518','.80624'));lt(d(maxInvRay,d('1.0071','.6395')),'.864');
lt(s(ext[0],inner[0]),732);lt(s(ext[1],inner[1]),1375);lt(s(...ext,...inner),2107);
const HH=s(p(5,s(...ext)),p(10,s(...inner)));lt(HH,11005);
const hm='.014204046',dt=d('.0008',sub(U,I(hm))),t=d(dt,'.0072'),den=sub(U,sq(t));
lt(p(two,dt),'.00264056563');
const gr=d(p('.86','.739814705'),p('1.14','1.117977526',exp(I('.262029'))));
const dg0=d(p(two,sq(t)),den),hr=d(p(2,hm),sub(U,I(hm)));
lt('.27',sub(sub(gr,dg0),p(two,hr)));lt(p(two,s(1,hr)),'2.70');
const b0=d(p('.86',exp(I('-.255926759'))),'1.117977526');
const B0=d(p('1.14',exp(I('.255926759'))),'.739814705');
const bre=sub(sub(b0,d(p(B0,sq(t)),den)),p(B0,hm)),bim=s(d(p(B0,t),den),p(B0,hm));
lt('.54',bre);lt(d(bim,bre),'.48');lt('.17',d(bre,'2.70'));lt('.014',p(d(2,3),sqrt(I('.0017')),bre));
lt(d(1,'1.89'),d(p('.9926651','.86',exp(I('-.255926759'))),'1.117977526'));
lt(d(p('1.0073413','1.14',exp(I('.006101509'))),'.739814705'),d(1,'.59'));
const D=I('1.21582'),X=p(sq(D),2107),H=I(11005);
const prices=[];for(const [j,T] of [[26,'.06728'],[28,'.01532'],[30,'.00375'],[32,'.000932'],[36,'.00005810'],[42,'.000000908']]){
 const J=2n**BigInt(j),K1=27n*J/100n-2097152n,K2=27n*K1/100n-2097152n;
 const a=d(1,(3n*K1).toString()),b=d(1,(3n*K2).toString()),pow=(x,n)=>p(...Array(n).fill(x));
 const v=p(d(2,3),sq('1.000001'),s(d(p(sq(X),a),2),d(p(pow(X,3),sq(a)),6),d(p(pow(X,4),sq(a),b),24),d(p(pow(X,5),sq(a),sq(b)),120),p(130,sq(d(p(sq(X),a,b,D,H),2))),'1e-42'));lt(v,T);prices.push([j,toFloat(v)[1]]);
}console.log(JSON.stringify({real:[...ext,...inner,HH].map(a=>toFloat(a)[1]),ordered:prices}));

const leg=d(p(2107,s(1,d('1.358273','.820988'))),4);lt(leg,1400);lt(s(p(d(2,3),leg),p(2,'3.142','.708')),938);
lt(sub(s(log(I(2)),p(56,log(I(10))),p('-.00016',870000)),log(sub(U,exp(I('-.00016'))))),0);
