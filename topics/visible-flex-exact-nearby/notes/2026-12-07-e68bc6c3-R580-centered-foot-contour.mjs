import {I,U,Z,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...x)=>x.map(I).reduce(add),P=(...x)=>x.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0];
const d=I('1e-9'),s=S(d),sq=x=>P(x,x);
const dates=[0,2,3,4];function prod(x,y){
 const z=[Z,Z,Z,Z];for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const k=dates[i]+dates[j],n=k===0?0:k===2?1:k===3?2:3;
  z[n]=A(z[n],P(x[i],y[j],...(k>4?Array(k-4).fill(s):[])));}return z;}
const sum=(...t)=>dates.map((_,i)=>A(...t.map(x=>x[i])));
const sc=(t,k)=>t.map(x=>P(x,k)),iv=(f,c)=>{
 const m=D(1,c),v=P(m,m),b=A(f[1],P(s,f[2]));
 return [m,P(v,f[1]),P(v,f[2]),P(m,A(P(f[3],m),P(v,b,A(b,P(d,f[3])))))];};
const r=[10,'1e7','2e8','1.2e14'].map(I),z=[6,50,0,2000].map(I),q=[22,36000,0,19].map(I);
const a=prod(z,r).map((t,i)=>P(t,[D(2,3),D(2,5),D(1,3),D(2,7)][i]));
const rz=iv(z,S(2)),ar=iv(a,'.40'),rt=iv(r,'.13');
const q2=prod(q,q),q3=prod(rz,prod(rz,rz)),q5=prod(prod(rz,rz),q3);
const H=[I('1e6'),I('5.2e12'),Z,Z],hq=prod(H,q);
const tterm=[Z,A(36000,hq[0]),Z,A(38,hq[1],P(s,hq[2]),P(d,hq[3]))];
const main=prod(rt,sum(sc(prod(q2,q5),D(5,16)),sc(prod(tterm,q3),D(1,4)),[Z,Z,Z,P('5.83e12',rz[0])]));
const pst=prod(prod(r,z),sum(sc(prod(ar,ar),D(5,36)),[Z,Z,Z,P(100,d)]));
const remainder=A(main[3],pst[3]);
const e=(...x)=>exp(P(...x)),w=I('1.724'),uu=I('.40'),ww=sq(w),sh=I('.00342'),sz=sq(sh),amp='2.483e-7',zz=['3.266e-10',P(w,'8.844e-9'),P(w,'1.4e-9'),A(P(ww,'1.37955e-6'),P(uu,w,'8.844e-9')),A(P(ww,'3.42514e-7'),P(uu,w,'1.4e-9')),A(P(ww,'7.3185e-8'),P(uu,w,'8.844e-9'))],pp=[P(sz,'2.32'),P(sh,'2.32'),P(sz,'.789'),I('2.32'),P(sh,'.789'),P(sz,'3.14')],ray=['1.34e-8',P(w,'3.46e-7'),P(w,'2.15e-8'),P(ww,'.00002018'),P(ww,'.00000190'),P(ww,'.000000224')];
for(let i=0;i<6;i++)if(A(P(zz[i],e(24,'2.57','.020')),P(amp,pp[i],e(3,'2.57','.020')),i?0:'9e-11')[1]>=P(ray[i],e(3,'2.57','.060'))[0])throw Error('ray disk');
const qr=P('.00235','.630'),qf=P('.00235','1.385'),theta=P('.00235','1.385');
const c0=D(7,1),c1=A(P(D(5,16),22,22,7),P(14,sq(D('3.142',2)),D(D(5,36),sq('.40')))),c2=P(7,D(A(36000,P('1e6',22)),4)),c3=P(7,'5.83e12');
const inner=A(P(4,S(d),remainder),P(2,A(D(P(D(2,3),c1),P(d,S(d))),D(P(2,c2),S(d)),P(2,c3,S('.0008')))));
const direct=P(7,A(D(P(D(5,16),22,22),P('.00175','.00175',S('.00175'))),D(A(36000,P('1e6',22)),P(4,'.00175',S('.00175'))),D('5.83e12',S('.00175'))));
const outer=P('1.561',A(direct,D(P(3,D(5,36),sq(D('3.142',2))),P(sq('.40'),'.0007979','.0007979','.0007979'))));
const integral=P(2,A(inner,outer)),constant=D(P(2,3.2,3.2,integral),S(P(sub(U,exp(P(-2,qr))),sub(U,exp(P(-2,qf))))));

const check=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('gate '+up(a)+' '+lo(b));};
const u=I('.0033'),q0=D(u,'.010'),q02=sq(q0),den=sub(U,q02);
const gm=I('.587'),gM=I('1.703'),gn=I('2.883'),hd=I('.015669');
check(gm,P(D('.8186367','1.3637143'),D('.989718','1.010295')));
check(P(D('1.3637143','.8186367'),D('1.010295','.989718')),gM);
// Integral of the even Taylor tail; sum to q^6 and bound the rest geometrically.
const phi= P(gn,A(D(q02,3),D(sq(q02),5),D(P(q02,q02,q02),7),D(P(q02,q02,q02,q02),P(9,den))));
const al=sub(gm,phi),ah=A(gM,phi),glo=sub(gm,D(P(gn,q02),den));
check('.22',glo);check('.00235',P(D(u,2),A(1,al)));
const ub=D('.00470',A(1,al)),vb=D(P('.00470',ah),A(1,ah));
check(ub,'.00321');check(vb,'.00321');
check('.630',P(sub(U,hd),D(P(2,al),A(1,al))));check('.630',P(sub(U,hd),D(2,A(1,ah))));
check(P(A(1,hd),D(2,A(1,al))),'1.385');check(P(A(1,hd),D(P(2,ah),A(1,ah))),'1.385');
const dd=A('.00321',D('.00003',sub(U,hd))),tt=D(dd,'.010'),de=sub(U,sq(tt));
check(dd,'.00325');check(P(A(1,hd),dd),P(sub(U,hd),'.00360'));check(A('.00360',P(6,'2.168',6,'1e-9',S('1e-9'))),'.003643');
const bm=D(1,P('1.3637143','1.010295')),br=sub(bm,A(D(P('2.168',sq(tt)),de),P(hd,'2.168'))),bi=A(D(P('2.168',tt),de),P(hd,'2.168'));
check('.43',br);check(bi,'.83');check('.40',P(br,D(P(2,S(2)),3)));
const gd=sub(gm,D(P(gn,sq(tt)),de)),dgl=P(gd,D(sub(U,hd),A(1,hd)));
check(D(P('2.168',A(1,hd)),dgl),10);check('.13',D(br,P(gn,D(A(1,hd),sub(U,hd)))));
check(exp(P(D(P(S(5),'3.142'),12),D(bi,br))),'3.2');check(D(P(2,A(1,hd)),A(1,gd)),2);
check(P('3.765903',D(dd,'.862')),'.020');check(P('.00235','1.385'),'.003255');check('.0032547',P('.00235','1.385'));check(P('.45','1.385'),'.630');
check(remainder,'2.1e18');check(integral,'1e17');check(constant,'5e20');
console.log(JSON.stringify({slope:lo(glo),heights:[up(ub),up(vb)],br:lo(br),bi:up(bi),remainder:up(remainder),integral:up(integral),prefactor:up(constant)}));
