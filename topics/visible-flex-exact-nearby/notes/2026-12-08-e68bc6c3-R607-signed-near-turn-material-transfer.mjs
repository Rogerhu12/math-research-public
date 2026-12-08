import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const buf=readFileSync(new URL('2026-12-08-e68bc6c3-R607-physical-shoulder-and-positive-graphs.mjs',import.meta.url));
if(createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex')!=='2b1bb74f3a806d5d1ef464b5ced2ab404c525732')throw Error('R607 shoulder source');
const raw=buf.toString(),i=raw.indexOf('export function lowerPort('),j=raw.indexOf(' const budget=',i);
if(i<0||j<i)throw Error('lower-port constants');
const base=raw.slice(i,j).replace('export function lowerPort(side)','function physicalPort(side,av,hv)').replace("const a=I('.0012'),h=I('.0008');","const a=I(av),h=I(hv);");
const leading=Function('A',base+" const E=d(exp(m(n,a)),sub(I(1),order)),la=sqrt(d(m(Vc,Bc),Ac)),rho=sqrt(d(m(K,t,Dc),Ac)),chi=mul(E,(m(rho,n)[1]>la[1]?m(rho,n):la));\n const Y0=p(1,m(t,A0,chi)),Y1=d(chi,rho),qrt=sqrt(B),qr1=m(qrt,p(Jx,m(n,B))),qr2=m(n,qrt),qalpha1=p(m(qrt,Ax),m(A0,qr1)),Aq0=m(A0,qrt);\n const h11=p(d(m(K,D,Y1,qalpha1,t,t,t),6),d(m(V,B,Y0,Aq0,t,t),2));\n const h21=p(d(m(K,D,Y1,qr2,t,t),2),m(V,B,Y0,qrt,t));\n const P0=m(A0,E),P1=d(m(Ac,E),h);\n const h22=p(d(m(K,D,P1,qr2,t,t,t),3),d(m(V,B,P0,qrt,t,t),2));\n const h12=p(d(m(K,D,P1,qalpha1,t,t,t,t),12),d(m(V,B,P0,Aq0,t,t,t),6));\n return Object.fromEntries(Object.entries({B,Jx,Ax,A0,Am,order,E,chi,Y0,Y1,qr1,qr2,qalpha1,h11,h21,h22,h12}).map(([k,v])=>[k,toFloat(v)]));\n}"+'\nreturn physicalPort;')(A);
const firstPressure=Function('A',base+" const gain=d(1,sub(I(1),order)),maxr=d(sc,Bc),st=sub(maxr,a);\n if(st[0]<=0n)return null;\n const ex=exp(m(n,a)),cD=m(ex,K,Dc,p(sq(n),d(n,st))),cV=m(ex,Vc,Bc),qr=sqrt(B);\n const pressure=d(m(qr,n,K,D,Ac),h);\n const pot=m(qr,V,B,A0);\n const firstErr=m(gain,p(m(pressure,p(d(m(cD,t,t,t,t,t),30),d(m(cV,t,t,t,t),8))),m(pot,p(d(m(cD,t,t,t,t),24),d(m(cV,t,t,t),6)))));\n const sec0=m(qr,V,B,A0),qa=m(qr,p(Ax,m(A0,p(Jx,m(n,B))))),sec1=d(m(qa,K,D,Ac),h),secv=m(qr,V,B,sq(A0));\n const rr11=m(gain,p(m(sec1,p(d(m(cD,t,t,t,t,t,t),180),d(m(cV,t,t,t,t,t),40))),m(secv,p(d(m(cD,t,t,t,t,t),120),d(m(cV,t,t,t,t),24)))));\n const cdP=m(ex,K,Ac,Dc,p(sq(n),d(m(3,n),st),d(3,sq(st)))),cvP=m(ex,Vc,Bc,Ac);\n const rr22=m(gain,p(m(pressure,p(d(m(cdP,t,t,t,t,t,t),72),d(m(cvP,t,t,t,t,t),30))),m(sec0,p(d(m(cdP,t,t,t,t,t),60),d(m(cvP,t,t,t,t),24)))));\n const rr12=m(gain,p(m(sec1,p(d(m(cdP,t,t,t,t,t,t,t),504),d(m(cvP,t,t,t,t,t,t),180))),m(secv,p(d(m(cdP,t,t,t,t,t,t),360),d(m(cvP,t,t,t,t,t),120)))));\n return Object.fromEntries(Object.entries({rr11,rr12,rr21:firstErr,rr22,order,st,cdP,cvP}).map(([k,v])=>[k,toFloat(v)]));\n}"+'\nreturn physicalPort;')(A);
function dirichletGraph(side,r,f) {
 const {I,U,add,sub,mul,div,sqrt,toFloat}=A,p=(...z)=>z.map(I).reduce(add),m=(...z)=>z.map(I).reduce(mul),hi=b=>I(b[1]);
 const d=I('.00014'),M=I(side?'.817633':'11.650884'),dx=hi(f.rr11),dv=hi(f.rr22),dB=div(hi(f.rr12),d),dC=m(d,hi(f.rr21));
 const B=sqrt(hi(r.B)),u=p(B,hi(r.h11)),v=p(B,hi(r.h22)),g1=div(M,sub(U,m(M,dB))),dg=m(M,g1,dB);
 const in0=p(m(dg,u),m(g1,dx)),out1=p(m(dv,M),m(p(v,dv),dg)),out0=p(dC,m(out1,u),m(p(v,dv),g1,dx));
 return Object.fromEntries(Object.entries({g1,in0,in1:dg,out0,out1}).map(([k,x])=>[k,toFloat(x)]));
}
export const ports=[0,1].map(side=>({
 side,leading:leading(side,'.0012','.0008'),
 first:firstPressure(side,side?'.0008':'.00095',side?'.00065':'.0006')
}));
ports.forEach(r=>{r.graph=dirichletGraph(r.side,r.leading,r.first)});
if(process.argv[1]?.endsWith('R607-signed-near-turn-material-transfer.mjs'))console.log(JSON.stringify(ports));