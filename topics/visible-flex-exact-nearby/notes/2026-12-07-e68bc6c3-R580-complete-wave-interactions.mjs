/* Complete P24 medium comparisons, in the R518/R530/R564 conventions. */
import {I,U,add,sub,mul,div,exp,log,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const p=(...a)=>a.map(I).reduce(mul),s=(...a)=>a.map(I).reduce(add),d=(a,b)=>div(I(a),I(b)),e=(...a)=>exp(p(...a)),pow=(a,n)=>p(...Array(n).fill(a)),top=v=>toFloat(v)[1];
const lt=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('failed comparison '+toFloat(I(a))+' vs '+toFloat(I(b)));};
const w='1.724',u='.40',sh='.00342',xi='2.483e-7',w2=pow(w,2),h2=pow(sh,2);
const z=['3.266e-10',p(w,'8.844e-9'),p(w,'1.4e-9'),s(p(w2,'1.37955e-6'),p(u,w,'8.844e-9')),s(p(w2,'3.42514e-7'),p(u,w,'1.4e-9')),s(p(w2,'7.3185e-8'),p(u,w,'8.844e-9'))];
const pulse=[p(h2,'2.32'),p(sh,'2.32'),p(h2,'.789'),I('2.32'),p(sh,'.789'),p(h2,'3.14')];
const incd=(r,k)=>z.map((v,j)=>s(p(v,e(24,'2.57',r),k?pow(72,k):1),p(xi,pulse[j],e(3,'2.57',r),k?pow(9,k):1)));
const broad=['1.36e-8','6.7e-7',p(9,'1.36e-8'),'.0001',p(9,'6.7e-7'),p(81,'1.36e-8')];
const ray=['1.34e-8',p(w,'3.46e-7'),p(w,'2.15e-8'),p(w2,'.00002018'),p(w2,'.00000190'),p(w2,'.000000224')];
incd('.008',0).forEach((v,i)=>{lt(v,p('1.08',broad[i]));lt(s(v,i?0:'9e-11'),p(ray[i],e(3,'2.57','.060')))});
const real=incd(0,0),real1=incd(0,1);
real.forEach((v,i)=>lt(v,['1.36e-8','6.7e-7','4.2e-8','.00010','.00010','.00010'][i]));
for(const i of [3,4,5])lt(real1[i],'.00090');
lt('2.82e-12','1.335e-10');lt(xi,'3.25e-6');
const sig='.0017',hvar='.045531';
lt(s(p('3.426294',d(sig,'.86')),'.00092'),'.008');
lt(s(p('2.883',sig),'.00004'),'.0055455');
lt('.00155',sub(p(sub(U,I(hvar)),sig),I('.00004')));
lt(s(p(s(1,hvar),'2.883',sig),'.00004'),'.0052');
lt(d(p(s(1,hvar),'1.14',e('.319')),'.723233'),'2.28');
lt(p(3,248,'2.28'),2000);
const gates=[[25,'1.4',-53],[46,'1.1',-52],[4096,'8.4',-38],[8192,'1.2',-27],[16384,'3.1',-8]];
for(const [k,m,n] of gates){const J=262144,t=s(log(I(8)),230,p(3,log(I(1+J))),p(3,log(I(1+k))),p('-.00155',J),p('.0052',k));
lt(sub(t,p('.5',log(p(sub(U,e('-.00306')),sub(U,e('-.0104')))))),s(log(I(m)),p(n,log(I(10)))));}

// Forward curvature jets used in the real geometric potential.
const comp=(f,g)=>[p(f[0],g[0]),p(f[1],g[1]),s(p(f[2],pow(g[1],2)),p(f[1],g[2])),s(p(f[3],pow(g[1],3)),p(3,f[2],g[1],g[2]),p(f[1],g[3]))];
const inv=([m,M,b,c])=>[d(1,M),d(1,m),d(b,pow(m,3)),s(d(c,pow(m,4)),d(p(3,pow(b,2)),pow(m,5)))];
const hs=inv(['.9999728693','1.0000271307','.054035','79.78924']);
const fw=[['.81348742','1.52339064','7.414657','1906.74791'],['.90493466','1.13516476','.474707','273.10714']].map((ps,j)=>{
 const dr=j?'.000002231':'.000007634',r=I('.013');
 const R=[sub(U,I(dr)),s(1,dr),d(dr,r),d(p(2,dr),pow(r,2))];
 const diff=j?[0,0,0,0].map(I):comp([0,d('1e-6','.014'),d('2e-6',pow('.014',2)),d('6e-6',pow('.014',3))],ps);
 const sm=[sub(hs[0],diff[1]),s(hs[1],diff[1]),s(hs[2],diff[2]),s(hs[3],diff[3])];
 const chi=j?['.88092939','1.10505216','.324526','164.11543']:['.65643044','1.22927531','2.097284','333.93424'];
 const q=comp(comp(['.989718','1.010295','4.31','2100'],sm),comp(chi,R));
 const bound=j?['.8583','1.134','9.635','3906']:['.6395','1.262','13.665','5535'];
 lt(bound[0],q[0]);for(const i of [1,2,3])lt(q[i],bound[i]);
 return q.map((v,i)=>toFloat(v)[i?1:0]);});

const c='2.646';lt(d(7,'2.646'),c);
const t='.0008',rate=sqrt(I(t)),hq=s('0',p('3.1','.4',60000,rate),p(d(4,35),'3.1',430));
lt(p(t,hq),2);lt(p(t,s(2,p('.4','11.1'))),'.0052');
lt(p(t,d(4,35),'3.1',sub(I(c),U),'5.505'),'.00258');
lt(p(pow('1.003',2),pow('1.006',4)),c);
const A0=s('582.415',p(sub(I(c),U),s('24.786253','2.389210')));
const A1=s('1265.427',p(sub(I(c),U),s('4.101002','10.643271')));
const H=s(9350,p(sub(I(c),U),s(p(5,s('24.786253','4.101002')),p(10,s('2.389210','10.643271')))));
lt(s(A0,A1),1918);lt(H,9810);
const h1='.015669',delta=d('.0008',sub(U,I(h1))),t0=d(delta,'.010'),rr=pow(t0,2),dr=d(p('2.883',rr),sub(U,rr));
const erat=d(p(2,h1),sub(U,I(h1))),loG=sub(I('.4179'),s(dr,p(erat,'2.883'))),mxG=p('2.883',s(1,erat));
lt('.30',loG);lt(mxG,'3.00');lt(p('2.883',delta),'.003643');
const br=sub(I('.6170'),s(d(p('2.168',rr),sub(U,rr)),p('2.168',h1)));
const bi=s(d(p('2.168',t0),sub(U,rr)),p('2.168',h1));
lt('.56',br);lt(d(bi,br),'.38');
const D=I('1.89'),X=p(D,D,1918),roots=[];
for(const j of [26,27,28,29,30]){const J=2**j,k1=Math.floor(3*J/10)-2**21,k2=Math.floor(3*k1/10)-2**21;
 if(k2<=0)throw Error('threshold');const t1=d(1,3*k1),t2=d(1,3*k2);
 const second=d(p(pow(X,2),t1),2),third=d(p(pow(X,3),pow(t1,2)),6),fourth=d(p(pow(X,4),pow(t1,2),t2),24),fifth=d(p(pow(X,5),pow(t1,2),pow(t2,2)),120);
 const rest=p(130,pow(d(p(pow(X,2),t1,t2,D,9810),2),2));
 roots.push([j,top(p(d(2,3),pow('1.000001',2),s(second,third,fourth,fifth,rest,'1e-42')))]);}
console.log(JSON.stringify({remote:gates,forward:fw,field:[top(A0),top(A1)],H:top(H),ordered:roots}));