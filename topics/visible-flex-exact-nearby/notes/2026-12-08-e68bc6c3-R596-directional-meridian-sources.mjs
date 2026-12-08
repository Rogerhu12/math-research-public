import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function bandTests(Q){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat}=Q;
 const P=(...v)=>v.reduce(mul,U),S=(...v)=>v.reduce(add,Z),u=x=>toFloat(x)[1],d=x=>toFloat(x)[0],s=I('.07158'),m=46;
 const E=I('2.762397e-11'),Y=I('8.093e-12'),xi=I('2.170102097e-7'),sqrt2=sqrt(I(2));
 const known=S(I('3.006169e-12'),P(I('2.798161e-6'),xi));
 const min=(a,b)=>a[1]<b[1]?a:b;
 function row(J){
  const w=sqrt(I(1+(3*J)**2)),c=P(exp(scale(s,-(J-m))),sqrt(add(U,exp(scale(s,-4*m))))),z=P(sqrt2,exp(scale(s,-J)));
  const [D,Sr,G,V]=['157','12.3','36.3','130'].map(v=>P(I(v),c));
  const b=scale(S(D,G,sqrt(S(sq(sub(D,G)),scale(sq(Sr),4)))),1,2);
  const full709={129:'.000189885624',257:'.000000308748'};
  const field=min(I(full709[J]),sqrt(S(sq(b),sq(div(V,w))))),der=P(I('13.261'),I('1.454'));
  const eta=P(z,scale(S(P(I('1.64'),der),div(S(P(I('1.235'),sqrt(I('11.971')),I(2860)),P(I(454),der)),w)),1,16));
  const kap=P(z,div(P(I(66),sqrt(I('11.971'))),w));
  const uncharged=sqrt(S(sq(field),sq(eta),sq(kap)));
  const cal=S(min(P(uncharged,E),S(P(uncharged,Y),known,P(I('3.457e-15'),U))),
   P(I('4.362e-14'),kap),P(I('.0021'),E),I('8.441e-13'),P(xi,S(I(J===129?'2.174713e-9':'1.092900e-9'),I('1.17e-11'))),I('1.22e-13'),I('3e-16'));
  return {cut:J,field:u(field),eta:u(eta),kap:u(kap),combined:u(uncharged),bound:cal};
 }
 const low=S(P(Y,sqrt(S(sq(I('.543631323')),sq(I('.00980507')),sq(I('.079217'))))),known,P(xi,S(I('5.964888e-9'),I('1.17e-11'))),P(I('.0021'),E),I('8.441e-13'),I('3.457e-15'),I('1.22e-13'),I('3e-16')),middle=row(129),upper=row(257);
 const probes=[['.010484990365','5.90682634405','25.0192318659','33.6863686609'],
    ['.197489071322','7.10864226780','23.0422649960','31.0446589144']];
 const tested=probes.map(p=>{
  const a=p.map((x,i)=>S(I(x),I(i?'1.1e-9':'1.0e-12')));
  const radii=[sqrt(sub(sq(low),sq(middle.bound))),middle.bound];
  const norms=[sqrt(a[1]),sqrt(add(a[2],a[3]))];
  if(div(norms[0],radii[0])[1]>=div(norms[1],radii[1])[0])throw Error('nested dual positivity');
  const score=add(P(norms[0],radii[0]),P(norms[1],radii[1]));
  const den=sqrt(p.map((x,i)=>sub(I(x),I(i?'1.1e-9':'1e-12'))).reduce(add,Z));
  return {absolute:u(score),normalized:u(div(score,den)),normLower:d(den)};
 });
 return {total:u(low),middle:{...middle,bound:u(middle.bound)},upper:{...upper,bound:u(upper.bound)},tested};
}
console.log(JSON.stringify(bandTests(Q)));