import {readFileSync} from 'node:fs';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function pricedReturn(modes,stripData){
 const hi=x=>toFloat(x)[1],lo=x=>toFloat(x)[0],sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U),min=(a,b)=>a[1]<b[1]?a:b,hyp=(a,b)=>sqrt(add(sq(a),sq(b)));
 const inverse=I('64921.163'),force=I('4.448e-9'),eps=I(1/32768),w=I('.019'),top=I('.062'),small=I('.0099'),root2=sqrt(I(2)),m=24;
 function layer(s,width) {
  const b=I(s),d=I(width),r=add(b,d);
  if(r[1]>=top[0])throw Error('Cauchy circle not inside');
  const H=x=>prod(I('3e-8'),exp(prod(log(div(I('.48'),I('3e-8'))),div(sub(x,small),sub(top,small)))));
  const T=x=>prod(I('.00015'),exp(prod(log(div(I(2300),I('.00015'))),div(x,top))));
  const a=div(I(3),d),hh=H(r),tt=T(r),h0=H(b),t0=T(b);
  const hp=add(h0,prod(eps,I('.043'),t0)),ha=mul(a,add(prod(eps,I('.134'),hh),prod(sq(eps),I('.0076'),tt)));
  const rr=sum(prod(I('5.399'),div(h0,eps)),t0,prod(I('1.003'),hp)),rc=add(mul(a,add(hh,prod(eps,I('.043'),tt))),mul(I('1.003'),ha));
  const cc=add(prod(I(2),a,ha),mul(I('1.003'),hp)),P=add(I('.282'),mul(w,hp)),A=add(I('.00025'),mul(w,ha)),W=sub(sub(I('4.419'),sq(P)),sq(A));
  if(W[0]<=I(4)[1])throw Error('polar complex root');
  const F=sum(mul(add(rr,I('8.6')),add(cc,I(30))),sq(add(rc,I('2.6'))),I(60));
  const B=mul(sqrt(mul(I(2),eps)),add(div(prod(sq(w),F),mul(W,sqrt(W))),I('.00001')));
  return {s:b,B,W,rr,rc,cc,P,A,F};
 }

 const widthPairs=[['.025','.003','.02789'],['.031','.003','.03386'],['.036','.003','.03983'],['.042','.0035','.04778'],['.048','.0035','.05572'],['.054','.0035','.05572'],['.057','.0035','.06366'],['.059','.0028','.06366'],['.060','.0019','.06366'],['.061','.0009','.06366']];
 const outer=[['.017','.0012190'],['.02191','.0018065'],['.02789','.0022714'],['.03386','.0028819'],['.03983','.0037129'],['.04778','.0055072'],['.05572','.0102206'],['.06366','.0374868'],['.07158','.302379']];
 const bank=Object.fromEntries(outer),extra=I('.002823'),externalL2=I('230'),kappa=I('1.683e-9');
 const N=s=>sum(I(bank[s]),extra,mul(externalL2,kappa));
 const peak=I('1.00002'),sigma24=sqrt(I(5185)),thin=sqrt(mul(I(2),eps)),lowAngle=mul(peak,mul(thin,sqrt(sigma24)));
 const cap=I('52.130'),jac=div(U,prod(I('.375'),sqrt(I('.375')))),tmax=I('11.971'),w2=I('2.973'),kg=I('5.1');
 function metric(x,c,y,p,a,W,minW,w2,du,ddu){
  const g=I('1.235'),J=div(U,mul(minW,sqrt(minW))),f=sum(mul(x,c),sq(y),mul(kg,W));
  const dx=sum(prod(I(2),g,add(U,x)),mul(du,p)),dc=sum(prod(I(2),g,add(U,c)),mul(du,p)),dm=sum(prod(I(2),g,y),mul(du,a));
  const dk=add(ddu,prod(I(2),g,kg)),dw=prod(I(2),g,add(sq(p),sq(a)));
  const dF=sum(mul(c,dx),mul(x,dc),prod(I(2),y,dm),mul(kg,dw),mul(W,dk));
  return div(prod(w2,J,add(dF,mul(f,add(mul(I(2),g),div(mul(I('1.5'),dw),minW))))),I(16));
 }
 const exteriorMetric=prod(sqrt(tmax),metric(I('8.6'),I('36.3'),I('3.1'),I('1.58'),I('1.35'),I(9),I('.375'),w2,I('14.74'),I('2499.092')));
 const candidates=widthPairs.map(([s,d,upper])=>{
  const z=layer(s,d),J=div(U,mul(z.W,sqrt(z.W))),X=add(I('8.6'),z.rr),M=add(I('2.6'),z.rc),C=add(I(30),z.cc);
  const raw=sum(mul(I('39.4'),jac),mul(J,sum(C,mul(add(U,lowAngle),M),mul(lowAngle,X))));
  const pot=sum(prod(I(2),w2,kg,jac),prod(I(3),peak,div(N(upper),I('.375'))),prod(peak,thin,sq(w),J,sum(mul(I(2),kg),div(mul(I(3),z.F),z.W))));
  const Wp=add(I('4.425'),add(sq(z.P),sq(z.A)));
  const eta=add(exteriorMetric,mul(thin,metric(X,C,M,z.P,z.A,Wp,z.W,sq(w),Z,Z)));
  return {s:I(s),raw,pot,eta};
 });
 const types=[{s:I('.017'),a:I('.004422'),h:I('.035047')}];
 for(const row of stripData){
  for(const [s0] of outer){
   if(s0==='.017'||row.physicalWidth<Number(s0)+1e-8)continue;
   const c=sub(I(row.realNegativeC),I('.001'));
   if(c[0]<=I('.004')[1])continue;
   const f=N(s0),etaC=sum(prod(I(2),I('1.235'),add(U,div(U,c))),div(prod(I('14.74'),I('1.58')),c));
   types.push({s:I(s0),a:prod(f,sq(I('1.111')),peak,sqrt(sigma24),div(U,c)),h:div(mul(f,etaC),I(16))});
  }
 }
 const cut=I('.061'),ans=[];
 for(const [j,p] of modes){
  const freq=sqrt(I(1+9*j*j)),rf=sqrt(freq),sc=mul(I(-p),log(I(10)));
  const gain=(s,m0)=>{const a=sub(sc,mul(I(j-m0),s));return a[1]>I(95)[0]?null:exp(a);};
  const best=(list,mode,fn)=>list.map(r=>{const g=gain(r.s,mode);return g?mul(g,fn(r)):null;}).filter(Boolean).reduce(min);
  const base=best(candidates,m,c=>add(c.raw,div(c.pot,freq))),fixed=best(types,m,c=>c.a);
  const field=mul(root2,sum(base,fixed,prod(gain(cut,m),div(cap,rf))));
  const eta=mul(root2,sum(div(add(best(candidates,0,c=>c.eta),best(types,0,c=>c.h)),freq),div(gain(cut,0),rf)));
  const kw=prod(root2,externalL2,div(gain(I('.07158'),0),freq));
  // j>=128 ensures the signed anchor coefficients j*.43^(j-1) are below this.
  const L=hyp(field,gain(cut,0)),R=hyp(hyp(field,eta),kw),ret=prod(inverse,L,R);
  const a=prod(R,inverse,force);
  ans.push({j,decimalScale:p,input:hi(L),output:hi(R),feedback:hi(ret),one:hi(mul(freq,ret)),two:hi(mul(sq(freq),ret)),carried:hi(a)});
 }
 return {strongCap:hi(cap),rows:ans};
}
const data=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R575-cutoff-strips-receipt.json',import.meta.url),'utf8')),modes=[[128,0],[200,0],[225,0],[250,0],[275,0],[300,-1],[325,-1],[355,-2],[512,-4],[1120,-16],[2049,-30],[4097,-69]];
console.log(JSON.stringify(pricedReturn(modes,data.rows),null,2));
