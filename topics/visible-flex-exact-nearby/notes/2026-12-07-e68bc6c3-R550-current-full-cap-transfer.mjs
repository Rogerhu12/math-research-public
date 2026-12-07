import {I,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function priceCurrentCapTransfer(whole){
 const checks=[],check=(name,v,b)=>{if(!(v[1]<I(b)[0]))throw Error(name+' gate failed');checks.push({name,upperQ160:String(v[1]),strictBound:b});};
 const commonU=I('.00152'),params=[
  {name:'south',d:'1.94',p:'1.404',V:'2.520',Vp:'8.764',M1:'.0591',M2:'.804',M3:'17.73',M4:'520',
   raw:'.050196',delta:'.047797',trace:'12084.533405',gripped:'.05034',m:'.79455',M:'1.56033',B:'330',oldFirst:'1.22927531',oldSecond:'2.097284',newFirstLower:'.6408939'},
  {name:'north',d:'.939',p:'.635',V:'1.297',Vp:'4.644',M1:'.09116',M2:'.615',M3:'5.57',M4:'47',
   raw:'.037556',delta:'.036196',trace:'894270.196405',gripped:'.04728',m:'.88396',M:'1.16257',B:'110',oldFirst:'1.10505216',oldSecond:'.324526',newFirstLower:'.8601663'}];
 const oldDerivativeLower=I('.9999727'),oldSecond=I('.0542'),e1=I('.0001'),e2=I('.079712');
 const inv1=div(U,oldDerivativeLower),inv2=div(oldSecond,mul(sq(oldDerivativeLower),oldDerivativeLower));
 const inner1=mul(add(U,e1),inv1),inner2=add(mul(e2,sq(inv1)),mul(add(U,e1),inv2));
 const trans1=mul(I('1.023691'),inner1),trans2=add(mul(I('53.332'),sq(inner1)),mul(I('1.023691'),inner2));
 check('true normalized label transition second derivative',trans2,'54');
 
 const oldM=I('2.306e-10'),oldR=I('.0027122'),oldB2=add(mul(I('.05403418'),sq(add(U,div(oldM,oldR)))),mul(I('1.00002714'),div(scale(oldM,2),sq(oldR))));
 check('old input correction second derivative',oldB2,'.0542');
 const growth=exp(I('.021')),dc=mul(I('1.006e-9'),growth),qp=mul(I('2.047814e-11'),growth),qa=mul(I('2.436718e-12'),growth),
 dw=add(add(scale(mul(I('2.849424e-12'),growth),2),scale(add(mul(I('3.31'),qp),mul(I('1.13'),qa)),2)),add(add(sq(qp),sq(qa)),I('1.791878e-10'))),
 realC=div(I('1.006e-9'),I('.38823')),realW=div(I('2.4931262e-10'),I('.6315')),
 meanRatio=add(realC,mul(add(U,realC),realW));
 check('old/current real mean-density relative error',meanRatio,'1e-8');
 const rb=div(dc,I('.243')),rw=div(dw,I('.568')),
 ratio=add(I('1e-8'),mul(add(U,I('1e-8')),add(rb,mul(add(U,rb),rw))));
 check('old/current complex curvature derivative ratio',ratio,'1e-7');
 const phiLower=div(mul(I('.9987'),I('.3882299989')),mul(sqrt(I('4.4244')),I('1.008')));
 if(phiLower[0]<=I('.18')[1])throw Error('current curvature density floor');
 check('old/current curvature map second derivative',div(I('1e-7'),mul(I('.003'),I('.18'))),'.001');
 const rows=[],angular=[];
 for(let side=0;side<2;side++){
  const c=params[side],j=I(8192),N=I(4096),p=I(c.p),V=I(c.V),Vp=I(c.Vp),
   vstar=add(V,scale(sq(p),1,2)),dV=add(Vp,mul(p,add(scale(V,2),scale(sq(p),1,2)))),
   totalV=add(V,vstar),ratio=add(I(9),div(totalV,sq(N))),
   C=div(add(add(scale(mul(ratio,I(c.M2)),4),div(scale(mul(sqrt(ratio),I(c.M3)),4),N)),div(add(I(c.M4),scale(mul(I(c.M1),dV),2)),sq(N))),sq(I('8.99')));
  check(c.name+' double commutator spectral coefficient',C,'.361');
  const const0=add(add(add(scale(mul(I(c.M2),totalV),4),scale(mul(I(c.M3),sqrt(totalV)),4)),I(c.M4)),scale(mul(I(c.M1),dV),2)),
   constBound=add(const0,scale(I(c.M3),6)),quadBound=add(scale(I(c.M2),36),scale(I(c.M3),6));
  check(c.name+' complete commutator constant',constBound,'1000');check(c.name+' complete commutator quadratic',quadBound,'1000');
  const LD=add(I(c.M2),mul(p,I(c.M1))),near=add(div(mul(I('.252'),mul(scale(C,3),j)),sub(j,U)),div(scale(LD,4),scale(j,35)));
  check(c.name+' near-order raw column times J',near,'.28');
  const far=mul(I(46),sqrt(mul(I('.032'),I('.144'))));check(c.name+' far-order whole column times J',far,'3.13');
  const column=div(add(I('.28'),I('3.13')),sqrt(scale(I(c.d),32)));check(c.name+' full normalized angular column',column,'.64');
  const delta=add(I(c.delta),mul(I('1e-8'),I(c.trace))),gamma=div(delta,sub(U,delta));check(c.name+' designed grip full raw resolvent factor',gamma,c.gripped);
  const rp=I('1.0000001'),chi2=add(mul(I(54),sq(mul(I(c.oldFirst),rp))),mul(trans1,add(mul(I(c.oldSecond),sq(rp)),mul(I(c.oldFirst),I('.001'))))),
   inverseSecond=div(chi2,mul(sq(I(c.newFirstLower)),I(c.newFirstLower)));
  check(c.name+' actual inverse label second derivative',inverseSecond,c.B);
  const full=whole.fullMajorants.checks.find(x=>x.side===side);
  check(c.name+' all finite intermediate orders',div([BigInt(full.rawAllOrderQ128)<<32n,BigInt(full.rawAllOrderQ128)<<32n],I(65536)),'.00152');
  angular.push({side:c.name,commutatorCoefficientUpper:toFloat(C)[1],labelInverseSecondUpper:toFloat(inverseSecond)[1],gammaGripUpper:toFloat(gamma)[1]});
 }
 const prices=[[8192,'2.739','4.322'],[16384,'2.716','4.298'],[65536,'2.560','4.263'],[262144,'2.556','1.174'],[1048576,'2.499','1.173'],[4194304,'2.499','1.155']];
 for(const [J,...coef] of prices)for(let side=0;side<2;side++){
  const c=params[side],r=whole.rows.find(x=>x.N===J&&x.side===side),exact=[BigInt(r.retained.exactScalarMomentCoefficient)<<32n,BigInt(r.retained.exactScalarMomentCoefficient)<<32n];
  check(c.name+' retained coefficient from '+J,exact,coef[side]);
  const j=I(J),p=div(I(coef[side]),I(c.d)),j13=exp(scale(log(j),1,3)),j16=sqrt(j13),j56=exp(scale(log(j),5,6)),
   K=sqrt(add(div(U,sq(j)),sq(add(mul(I(c.M),sqrt(add(U,div(scale(I(c.V),2),scale(sq(j),9))))),div(I(c.B),mul(scale(I(c.m),2),j))))));
  for(const kind of ['natural','raw','gripped']){
   const gamma=I(kind==='natural'?0:c[kind]),a=add(U,gamma),reserve=sub(U,mul(gamma,commonU));
   if(reserve[0]<=0n)throw Error('complete raw resolvent lost');
   const column=add(div(mul(a,sqrt(mul(commonU,p))),j16),div(I('1.094'),j56)),
    cap=add(div(add(mul(a,p),I('3.035')),j13),div(sq(column),reserve)),label=mul(K,cap);
   rows.push({side:c.name,J,kind,capQ160:cap.map(String),labelQ160:label.map(String),capUpper:toFloat(cap)[1],labelUpper:toFloat(label)[1],fullResolventUpper:toFloat(div(U,reserve))[1]});
  }
 }
 return {status:'Complete current natural, raw and designed-grip cap reflections, all intermediate orders retained',wholeRadialU:'.00152',rawFactors:['.050196','.037556'],grippedFactors:['.05034','.04728'],checks,angular,rows,
  reference:'The true current curvature-angle radial D0, with current C1 and exact finite-frequency KDelta retained. Not yet the pure Frobenius reference.',
  labels:'Actual R545 doubly locked labels. Projections are transported current Sturm projections, not finite physical Fourier bands.'};
}
