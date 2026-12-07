import {I,U,Z,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...x)=>x.map(I).reduce(add),P=(...x)=>x.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0];
const long=process.argv.includes('--long-shoulder');
const d=I(long?'3e-7':'1e-9'),s=S(d),sq=x=>P(x,x);
const dates=[0,2,3,4];function prod(x,y){
 const z=[Z,Z,Z,Z];for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const k=dates[i]+dates[j],n=k===0?0:k===2?1:k===3?2:3;
  z[n]=A(z[n],P(x[i],y[j],...(k>4?Array(k-4).fill(s):[])));}return z;}
const sum=(...t)=>dates.map((_,i)=>A(...t.map(x=>x[i])));
const sc=(t,k)=>t.map(x=>P(x,k)),iv=(f,c)=>{
 const m=D(1,c),v=P(m,m),b=A(f[1],P(s,f[2]));
 return [m,P(v,f[1]),P(v,f[2]),P(m,A(P(f[3],m),P(v,b,A(b,P(d,f[3])))))];};
const hu=I(2700),dh=I('1.6e8'),ru=D(10,'.000015'),a0=P(6,6,10,ru),rt0=A(P(10,hu),P(s,a0));
const atu=P(6,A(P(50,10,ru),P(6,rt0,ru),P(6,10,D(rt0,'.000015'))));
const r=long?[I(10),P(10,hu),P(D(2,3),a0),A(D(A(P(10,dh),P(hu,rt0)),2),P(D(2,5),s,atu))]:[10,'1e7','2e8','1.2e14'].map(I),z=[6,50,0,2000].map(I),q=[22,36000,0,19].map(I);
const a=prod(z,r).map((t,i)=>P(t,[D(2,3),D(2,5),D(1,3),D(2,7)][i]));
const reflected=process.argv.includes('--reflected-feet'),floorA=long?'.15':reflected?'.24':'.40',floorR=long?'.05':reflected?'.08':'.13',rv=reflected?13:8;
const rz=iv(z,S(2)),ar=iv(a,floorA),rt=iv(r,floorR);
const q2=prod(q,q),q3=prod(rz,prod(rz,rz)),q5=prod(prod(rz,rz),q3);
const H=[long?hu:I('1e6'),long?dh:I('5.2e12'),Z,Z],hq=prod(H,q);
const tterm=[Z,A(36000,hq[0]),Z,A(38,hq[1],P(s,hq[2]),P(d,hq[3]))];
const main=prod(rt,sum(sc(prod(q2,q5),D(5,16)),sc(prod(tterm,q3),D(1,4)),[Z,Z,Z,P(long?'1.33e8':'5.83e12',rz[0])]));
const pst=prod(prod(r,z),sum(sc(prod(ar,ar),D(5,36)),[Z,Z,Z,P(100,d)]));
const remainder=A(main[3],pst[3]);
if(long){
 const lt=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('extended collar '+up(a)+' versus '+lo(b));};
 // tan(pi*.00555/.04)<.466 follows from the alternating sine/cosine bounds.
 const x=D(P('3.14160','.00555'),'.04'),x2=P(x,x),tan=D(P(x,A(1,P('-0.1666666',x2),D(P(x2,x2),120))),A(1,P('-.5',x2),D(P(x2,x2),24),P(D(-1,720),x2,x2,x2)));
 lt(tan,'.466');const b=D(1,P('1.3637143','1.010295')),r2=P('.466','.466'),br=sub(D(sub(b,P('2.168',r2)),sub(U,P(D(b,'2.168'),r2))),P('.045531','2.168'));
 lt('.15',P(br,D(P(2,S(2)),3)));lt('.05',D(br,D(P('2.883','1.045531'),'.954469')));
 lt(A('.00553',P(6,'2.168',6,d,s)),'.0055455');
 const c1=A(D(P(21,D(5,16),22,22),P(4,S(2))),P(60,sq(D('3.142',2)),D(D(5,36),sq(floorA))));
 const c2=D(P(21,A(36000,P(hu,22))),P(8,S(2))),c3=D(P(21,'1.33e8'),S(2)),t=S(s);
 const mass=D(P('1.93',2,A(P(4,remainder,t),D(P(D(4,7),c1),P(d,s,t)),D(P(D(4,3),c2),P(s,t)),P(4,c3,S(S('.0008001'))))),S(S(2)));
 const rho=I('.00362'),geom=D(P(2,'8.70'),S(P(sub(U,exp(P(-2,rho,'.636'))),sub(U,exp(P(-2,rho))))));
 const end=P(mass,geom);lt(end,'8.522e18');
 console.log(JSON.stringify({r:up(remainder),mass:up(mass),end:up(end),domain:lo(br)}));process.exit(0);
}
const e=(...x)=>exp(P(...x)),w=I('1.724'),uu=I('.40'),ww=sq(w),sh=I('.00342'),sz=sq(sh),amp='2.483e-7',zz=['3.266e-10',P(w,'8.844e-9'),P(w,'1.4e-9'),A(P(ww,'1.37955e-6'),P(uu,w,'8.844e-9')),A(P(ww,'3.42514e-7'),P(uu,w,'1.4e-9')),A(P(ww,'7.3185e-8'),P(uu,w,'8.844e-9'))],pp=[P(sz,'2.32'),P(sh,'2.32'),P(sz,'.789'),I('2.32'),P(sh,'.789'),P(sz,'3.14')],ray=['1.34e-8',P(w,'3.46e-7'),P(w,'2.15e-8'),P(ww,'.00002018'),P(ww,'.00000190'),P(ww,'.000000224')];
for(let i=0;i<6;i++)if(A(P(zz[i],e(24,'2.57','.020')),P(amp,pp[i],e(3,'2.57','.020')),i?0:'9e-11')[1]>=P(ray[i],e(3,'2.57','.060'))[0])throw Error('ray disk');
const qr=P('.00235','.630'),qf=P('.00235','1.385'),theta=P('.00235','1.385');
const c1=A(D(P(D(5,16),22,22,rv),P(4,S(2))),P(60,sq(D('3.142',2)),D(D(5,36),sq(floorA)))),c2=D(P(rv,A(36000,P('1e6',22))),P(8,S(2))),c3=D(P(rv,'5.83e12'),S(2));
const inner=A(P(4,S(d),remainder),P(2,A(D(P(D(2,3),c1),P(d,S(d))),D(P(2,c2),S(d)),P(2,c3,S('.0008')))));
const direct=P(rv,A(D(P(D(5,16),22,22),P('.00175','.00175',S('.00175'))),D(A(36000,P('1e6',22)),P(4,'.00175',S('.00175'))),D('5.83e12',S('.00175'))));
const outer=P('1.561',A(direct,D(P(10,D(5,36),sq(D('3.142',2))),P(sq(floorA),'.0007979','.0007979','.0007979'))));
const integral=P(reflected?7:2,A(inner,outer)),constant=D(P(2,3.2,3.2,integral),S(P(sub(U,exp(P(-2,qr))),sub(U,exp(P(-2,qf))))));

if(reflected){
const check=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('gate '+up(a)+' vs '+lo(b));};
const rad=I('.00380'),tube=I('.010'),h=I('.045531'),gm=I('.587'),gM=I('1.703'),gn=I('2.883'),bn=I('2.168');
const tr=.0050,wide=A(tr,D('.00003',sub(U,h))),x=D(P('3.1416',wide),P(4,tube)),x2=sq(x),tri=D(P(x,A(1,P('-0.1666666',x2),D(sq(x2),120))),A(1,P('-.5',x2),D(sq(x2),24),P(D(-1,720),x2,x2,x2))),rr=sq(tri);
const lower=(m,M)=>D(sub(I(m),P(M,rr)),sub(U,P(D(m,M),rr)));
check('.04',lower(gm,gn));
const bm=D(1,P('1.3637143','1.010295')),br=sub(lower(bm,bn),P(h,bn)),bi=P(bn,A(tri,h));
check('.24',br);check(bi,'1.04');check('.24',P(br,D(P(2,S(2)),3)));
const mm=A(gM,D(P(gn,sq(D(rad,tube))),P(3,sub(U,sq(D(rad,tube))))));
check(mm,'1.867');const hiw=D(P(2,mm),A(1,mm)),low=D(2,A(1,mm));
check(P(rad,hiw),tr);check('.666',P(sub(U,h),low));check(P(A(1,h),hiw),'1.362');
const rg=P(gn,D(A(1,h),sub(U,h)));check(D(br,rg),10);check('.08',D(br,rg));check(P(bn,A(1,h),rg),10);
check(P(A(1,h),wide),P(sub(U,h),'.00553'));check(A('.00553',P(6,'2.168',6,'1e-9',S('1e-9'))),'.0055455');
check(P('3.765903',D(A(rad,P(gn,D('.00003',sub(U,h))),'.00000001'),'.862')),'.020');
const du=D(P(2,A(1,h)),A(1,lower(gm,gn)));check(du,7);
const son=exp(P(D(P(S(5),'3.142'),12),D(bi,br)));check(son,14);
check(remainder,'1.09e19');check(integral,'6.56e17');
const mass=A(P(150,integral),D(P(4,2,7,'1.09e19',S(S(d))),S(S(2))));
const rho='.00362',ap='.636';check(rho,P(rad,sub(U,h)));check(ap,D('.666',A(1,h)));
const pref=D(P(2,14,mass),S(P(sub(U,exp(P(-2,rho,ap))),sub(U,exp(P(-2,rho))))));
check(pref,'7e23');
console.log(JSON.stringify({Re:lo(lower(gm,gn)),br:lo(br),bi:up(bi),ratio:up(mm),r:up(remainder),l1:up(integral),edge:up(pref),son:up(son)}));
}else{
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

}
