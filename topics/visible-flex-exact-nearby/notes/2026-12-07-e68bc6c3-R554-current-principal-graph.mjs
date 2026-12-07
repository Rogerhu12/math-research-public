import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pow=(x,n,d=1)=>exp(scale(log(x),n,d));
export function priceCurrentPotentialGraph(){
 const rows=[],caps=[
  {side:'south',v:'2.520',m:'.79455',M:'1.56033',B:'330'},
  {side:'north',v:'1.297',m:'.88396',M:'1.16257',B:'110'}];
 for(const c of caps){
  const v=I(c.v),m=I(c.m),M=I(c.M),B=I(c.B),
   l0=pow(M,1,3),l1=pow(M,4,3),a=div(scale(B,5,2),mul(sqrt(v),pow(m,2,3))),
   h1=sqrt(add(add(sq(l0),sq(a)),sq(l1))),
   h23Squared=mul(pow(l0,2,3),pow(h1,4,3)),
   coefficient=scale(mul(v,h23Squared),7,27),
   tails=[8192,65536,262144,1048576,4194304,67108864].map(J=>({J,priceQ160:div(coefficient,I(J)).map(String),upper:toFloat(div(coefficient,I(J)))[1]}));
  rows.push({...c,l2Upper:toFloat(l0)[1],h1Upper:toFloat(h1)[1],h23NormSquaredQ160:h23Squared.map(String),h23NormSquaredUpper:toFloat(h23Squared)[1],coefficientQ160:coefficient.map(String),coefficientUpper:toFloat(coefficient)[1],tails});
 }
 return {status:'Entire bounded-potential contribution to current actual R540 physical Frobenius graph, all intermediate modes retained',weight:'D is normalized actual-label Fourier |j|; outside Pi_J D^(1/2) on both sides',proofConstant:'||Cv^(2/3) (H^(1/3)-B^(1/3)) Cv^(2/3)|| <= 7v/3; Cv=(B+v)^(1/2)',precision:'directed Q160',rows};
}

export function priceCurrentPrincipalGraph(conformal){
 const potential=priceCurrentPotentialGraph(),cp=I('0.25'),c=scale(U,5,324),
  alpha=div(sub(I(1114),scale(sqrt(I(3)),3)),I(1693)),checks=[];
 const check=(name,x,b)=>{if(x[1]>=I(b)[0])throw Error(name);checks.push({name,upperQ160:String(x[1]),strictBound:b});};
 check('zeroth gamma ratio via beta and log convexity',scale(pow(I('3.142'),1,3),1,6),'.25');
 check('all nonzero conformal gamma insertion',mul(pow(I(2),2,3),mul(c,exp(c))),'.025');
 const caps=potential.rows.map(p=>{
  const m=I(p.m),M=I(p.M),B=I(p.B),l0=pow(M,1,3),l1=pow(M,4,3),
    a=div(scale(B,5,6),pow(m,2,3)),h1=sqrt(add(add(sq(l0),sq(a)),sq(l1))),
    normSquared=mul(pow(l0,2,3),pow(h1,4,3)),
    gammaCoefficient=add(mul(cp,normSquared),div(c,sq(alpha))),
    potentialCoefficient=p.coefficientQ160.map(BigInt);
  return {side:p.side,potentialCoefficientQ160:potentialCoefficient.map(String),potentialCoefficientUpper:toFloat(potentialCoefficient)[1],pullbackGammaNormSquaredQ160:normSquared.map(String),pullbackGammaNormSquaredUpper:toFloat(normSquared)[1],gammaCoefficientQ160:gammaCoefficient.map(String),gammaCoefficientUpper:toFloat(gammaCoefficient)[1]};
 });
 const rows=conformal.rows.map(r=>{
  const cap=caps.find(p=>p.side===r.side),j=I(r.J),
   potentialPart=div(cap.potentialCoefficientQ160.map(BigInt),j),gammaPart=div(cap.gammaCoefficientQ160.map(BigInt),j),
   whole=add(r.priceQ160.map(BigInt),add(potentialPart,gammaPart));
  return {side:r.side,J:r.J,conformalUpper:r.upper,potentialUpper:toFloat(potentialPart)[1],gammaUpper:toFloat(gammaPart)[1],wholePrincipalQ160:whole.map(String),wholePrincipalUpper:toFloat(whole)[1]};
 });
 return {status:'Complete current physical angular-principal Frobenius graph relative to exact cosecant R_star, including bounded Liouville potential and both gamma replacements',scope:'Current R540 fields; not yet the cap R_rad, K_delta or full form remainder',weight:'actual normalized-label Fourier Pi_J D^(1/2) on both sides',alphaAbsQ160:alpha.map(String),checks,caps,rows};
}
