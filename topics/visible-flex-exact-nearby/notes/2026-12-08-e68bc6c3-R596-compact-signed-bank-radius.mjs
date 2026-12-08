/* Actual signed-bank perturbations on the compact material interval of R596. */
import {readFileSync,writeFileSync} from 'node:fs';
import {I,U,Z,add,sub,mul,div,scale,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const T=(...v)=>v.map(I).reduce(mul,U), A=(...v)=>v.map(I).reduce(add,Z), D=(x,y)=>div(I(x),I(y));
const hi=(x,y)=>x[1]>y[1]?x:y, up=x=>toFloat(x)[1];
const MROWS='2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
const MBOX='2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json';
const read=n=>readFileSync(new URL(n,import.meta.url),'utf8');
export function currentCompactBankTape(md,meridianSource){
 const src=meridianSource.split('\n').filter(l=>!l.startsWith('import ')).join('\n').split('if(process.argv')[0].replaceAll('export ','');
 const before="const F=supportsShell?mx(shellFree,q(m===3?'5.59948e-9':'5.52433e-9')):shellFree;";
 if(src.split(before).length!==2)throw Error('middle recovery identity');
 const middle=Function(src.replace(before,"const F=mul(j,q('1.885e-9'));")+'\nreturn middleDirectionalRows;')();
 const upper=md.upper.map(a=>a.slice());upper[56]=upper[56].map((v,k)=>Math.max(v,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][k]));
 const forcing=Array(96).fill('0');forcing[56]='1.482e-9';
 const ys=middle({...md,upper},46,{energy:'3.2e-11',strong:forcing});
 const trial0=['2.544e-12','1.773e-11','7.171e-13','6.779e-10','1.194e-11','2.198e-11'],trial1=['.000001792','.000056940','.000000639','.0139860','.000128216','.000017180'];
 const trial=trial0.map((x,i)=>A(x,T('3e-7',trial1[i]),'3e-24'));
 const shellStart=6.215780,shellEnd=6.229946,xi=I('2.170103e-7'),eta=I('1.350335e-12'),ell=D(7,2048),A0=I('2.32'),A1=I('.789'),A2=I('3.132'),sw=I('1.58'),su=I('.4');
 const shellJet=[T(A0,sq(ell)),D(T(A0,ell),sw),D(T(A1,sq(ell)),sw),D(T(A0,A(1,T(su,ell))),sq(sw)),D(T(A1,A(ell,T(su,sq(ell)))),sq(sw)),D(A(T(A2,sq(ell)),T(su,A0,ell)),sq(sw))].map(v=>T(v,xi));
 const edges=[4.29,4.54,6.86,7.11,shellStart,shellEnd],result=[];
 for(let i=0;i<96;i++){
  const a=Math.max(4.29,md.groups[i]-2e-12),b=Math.min(7.11,md.groups[i+1]+2e-12);if(b<=a)continue;
  const subgrid=[a,...edges.filter(v=>a<v&&v<b),b].sort((a,b)=>a-b);
  for(let n=1;n<subgrid.length;n++){
   const lo=subgrid[n-1],end=subgrid[n],shell=lo<shellEnd&&end>shellStart,flat=lo>=4.54&&end<=6.86;
   const t=upper[i].map(v=>A(T(v,'1.000000000001'),'1e-16'));
   const z=ys[i].map((v,k)=>A(T('1.18',v),trial[k],shell?shellJet[k]:Z));
   const [v,pr,pa,hx,hm,hc]=z;
   const gamma=A(T('1.235',eta),shell?T(xi,sq(ell)):Z),gu=A(T(14,eta),shell?D(T(xi,ell),sw):Z),gk=A(T('2499.092',eta),shell?D(xi,sq(sw)):Z);
   const e=exp(gamma),e2=sq(e),de=sub(e,U),de2=sub(e2,U);
   const P=I('1.514'),AA=I('.514'),dp=A(T(de,P),T(e,pr)),da=A(T(de,AA),T(e,pa)),dw=A(T(2,v),T(dp,A(T(2,P),dp)),T(da,A(T(2,AA),da)));
   const h=(v,base,f)=>A(T(de2,A(1,base)),T(e2,A(v,T(gu,f))));
   const dx=h(hx,'8.152',A(P,pr)),dm=h(hm,'1.141',A(AA,pa)),dc=h(hc,'7.525',A(P,pr));
   const wb=t[7],J0=t[11],D0=t[12],S0=t[13],X0=t[14],K=t[15];
   const W0=exp(scale(log(J0),-2,3)),cm=hi(I('.38821'),D(1,T(t[0],J0))),ct=sub(cm,dc),wl=sub(W0,dw);
   if(ct[0]<=0n||wl[0]<=0n)throw Error('field denominator');
   const wn=sub(U,D(dw,W0)),rho=D(1,T(wn,sqrt(wn))),rel=sub(rho,U),J=T(rho,J0);
   const dr=A(T(rel,D0),T(J,dc)),ds=A(T(rel,S0),T(J,dm)),dg=A(T(rel,X0),T(J,dx));
   const deltaK=A(T(de2,K),T(e2,gk)),dkw=A(T(deltaK,A('4.426',dw)),T(K,dw)),fb=I('1.885e-9'),fj0=T(J0,fb);
   const fj=T(rho,A(fj0,T(D0,dx),T(X0,dc),T(2,S0,dm),T(J0,A(T(dx,dc),sq(dm),dkw))));
   const G0=A(X0,D(fj0,cm));const ctRatio=sub(U,D(dc,cm));
   const dGt=A(D(fj0,cm),T(rel,G0),D(T(J,A(T(t[2],dm),T(t[1],dc))),ctRatio),D(T(J,A(sq(dm),dkw,D(T(fb,dc),cm))),ct));
   const dpot=A(T(2,sq(wb),A(T(K,J0,rel),T(J,gk))),D(T(3,sq(wb),e2,fj),wl));
   const g=I('1.235'),gp=T('13.261',wb),p=T(wb,P),ang=T(wb,AA),vb=I('2.21212');
   // Original bank has the integrated metric row with one radial test derivative.
   const dFlux=D(T(J,dw),2),dSlope=A(T(p,dr),T(ang,ds),T(wb,pr,A(D0,dr)),T(wb,pa,A(S0,ds)));
   const dKJv=A(T(K,J0,rel,vb),T(deltaK,J,vb),T(A(K,deltaK),J,v));
   const linear=T(2,sq(wb),A(T(de2,A(X0,D0,T(2,K,J0,vb))),T(e2,A(dg,dr,T(2,dKJv)))));
   const res=T(sq(wb),e2,fj,A(1,D(T(6,A(vb,v)),wl)));
   const cc=A(T(2,g,A(1,D(1,ct))),D(T(gp,A(P,pr),e),T(I('.898'),ct)));
   const etaFlux=D(T(gp,dFlux),16),etaValue=D(A(T(gp,dSlope),T(g,A(linear,res)),T(sq(wb),e2,fj,cc)),16);
   result.push([lo,end,...[dr,ds,flat?dGt:hi(dg,dGt),dpot,etaFlux,etaValue].map(up)]);
  }
 }
 let end=4.29;for(const row of result){if(row[0]>end+1e-15)throw Error('gap in physical quadrature');end=Math.max(end,row[1]);}
 if(end!==7.11)throw Error('incomplete terminal');
 return result;
}
const r=currentCompactBankTape(JSON.parse(read(MBOX)),read(MROWS));
if(process.argv[2])writeFileSync(process.argv[2],r.map(v=>JSON.stringify(v)).join('\n')+'\n');
const cover=(l,b)=>Array.from({length:6},(_,k)=>Math.max(...r.filter(z=>z[0]<b&&z[1]>l).map(z=>z[k+2])));
console.log(JSON.stringify({rows:r.length,whole:cover(4.29,7.11),negative:cover(4.6714,6.23094),atSection:cover(5.24488,5.24490),atPanel:cover(4.9485,4.9495)}));