import {I,U,Z,add,sub,mul,div,sq,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...xs)=>xs.reduce(add,Z),pow=(x,n,d=1)=>exp(scale(log(x),n,d));
const pi=[I('3.14159265358979323846264338327950288419716939937510')[0],I('3.14159265358979323846264338327950288419716939937511')[1]];
const q=scale(U,5,3),cc=I('1.564');
function integ(lo,hi,n,d=3){return div(sub(pow(hi,n+d,d),pow(lo,n+d,d)),scale(U,n+d,d));}
function tent(n){return sum(scale(integ(I('.5'),U,n+3),2),scale(integ(I('.5'),U,n),-1),scale(integ(U,I(2),n),2),scale(integ(U,I(2),n+3),-1));}
const tent1=tent(1),tentNeg5=tent(-5),primeIntegral=add(scale(integ(I('.5'),U,-2),2),integ(U,I(2),-2)),atoms=sum(scale(pow(I('.5'),1,3),2),I(3),pow(I(2),1,3));
export function currentConformalModel(par,delta){
 const [m,M,B,C]=par.map(I),d=I(delta),s=div(U,sub(U,scale(sq(d),1,24))),
 L=sum(div(C,scale(m,12)),div(sq(B),scale(sq(m),8)),scale(add(U,sq(M)),1,12)),
 H=sum(div(C,scale(m,6)),div(sq(B),scale(sq(m),4)),scale(add(U,sq(M)),1,4)),
 ex1=mul(q,mul(L,sq(d))),ex2=scale(mul(L,sq(d)),2);
 if(ex1[1]>=I(4)[0]||ex2[1]>=I(4)[0])return null;
 const f=mul(mul(mul(cc,pow(s,5,3)),exp(ex1)),q),k0=mul(f,L),k1=mul(f,add(mul(q,L),H)),
 k2=mul(f,sum(mul(sum(mul(q,sq(s)),sq(q),scale(mul(sq(s),exp(ex2)),2)),L),scale(mul(q,H),2),mul(q,mul(sq(H),sq(d))))),
 t0=div(mul(k0,tent1),pi),t2=div(sum(mul(k2,tentNeg5),scale(mul(k1,primeIntegral),2),mul(k0,atoms)),pi),
 A=mul(pow(t0,5,6),pow(t2,1,6)),lo=scale(d,1,2),g=div(mul(pi,M),scale(m,2)),v=div(B,scale(m,2)),ratio=div(M,m),ci=pow(scale(pi,1,2),5,3),
 far1=mul(pow(g,5,3),add(mul(q,mul(sq(g),integ(lo,pi,-11))),mul(sq(q),sum(mul(sq(v),integ(lo,pi,-5)),scale(mul(mul(v,ratio),integ(lo,pi,-8)),2),mul(sq(ratio),integ(lo,pi,-11)))))),
 far2=mul(ci,mul(add(mul(q,sq(scale(pi,1,2))),sq(q)),integ(lo,pi,-11))),
 cut=div(add(div(scale(mul(k1,integ(lo,d,-2)),2),lo),div(mul(k0,add(pow(lo,1,3),pow(d,1,3))),lo)),pi),
 far=add(div(mul(cc,add(far1,far2)),pi),cut);
 return {delta,par,A,t2,far,lo,L,H};
}
export function currentConformalPrice(model,J){
 const j=I(J),jminus=pow(j,-5,3),step=pow(I(2),2,3);
 let ar=mul(model.A,model.lo),br=mul(model.t2,mul(pow(model.lo,-2,3),jminus)),ans=Z;
 for(let i=0;i<64;i++){ans=add(ans,[0n,ar[1]<br[1]?ar[1]:br[1]]);ar=scale(ar,1,2);br=mul(br,step);}
 ans=add(ans,scale(ar,2));
 return add(ans,mul(model.far,jminus));
}
export function priceCurrentConformalChanges(){
 const caps=[
 {side:'south',par:['.79455','1.56033','330','1800000'],deltas:['.0006','.0008','.001','.0012','.0014','.0016','.0018','.002','.0022','.0024','.0026','.0028','.003']},
 {side:'north',par:['.88396','1.16257','110','390000'],deltas:['.001','.0014','.0018','.0022','.0026','.003','.0034','.0038','.0042','.0046','.005','.0054','.0058','.0062','.0066']}],rows=[];
 for(const c of caps){
  const models=c.deltas.map(d=>currentConformalModel(c.par,d)).filter(Boolean);
  for(const J of [262144,1048576,4194304,16777216,33554432,67108864,134217728]){
   const r=models.map(m=>({delta:m.delta,price:currentConformalPrice(m,J)})).sort((a,b)=>a.price[1]<b.price[1]?-1:1)[0];
   rows.push({side:c.side,J,delta:r.delta,priceQ160:r.price.map(String),upper:toFloat(r.price)[1]});
  }
 }
 return {status:'Complete current conformal impedance change in actual R545 normalized labels',parameters:caps.map(({side,par})=>({side,par})),partition:'all dyadic annuli, 64 finite terms plus the entire smaller-radius geometric tail',rows};
}
