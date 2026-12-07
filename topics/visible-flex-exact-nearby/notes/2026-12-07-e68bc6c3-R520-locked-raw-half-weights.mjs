import {I,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function priceLockedRawCapHalfWeights(){
 const rows=[],prices=[[8192,'2.741','4.355'],[16384,'2.717','4.323'],[65536,'2.560','4.282'],[262144,'2.557','1.191'],[1048576,'2.499','1.190']],u=I('.00271');
 const caps=[{name:'south',d:'1.94',potential:'2.519494',m:'.81348742',M:'1.52339064',B:'7.414657',raw:'.050162',gripped:'.05030'},
 {name:'north',d:'.939',potential:'1.295743',m:'.90493466',M:'1.13516476',B:'.474707',raw:'.037017',gripped:'.04673'}];
 for(const row of prices)for(let side=0;side<2;side++){
  const [J]=row,c=caps[side],j=I(J),p=div(I(row[side+1]),I(c.d)),j13=exp(scale(log(j),1,3)),j16=sqrt(j13),j56=exp(scale(log(j),5,6)),
   k=sqrt(add(div(U,sq(j)),sq(add(mul(I(c.M),sqrt(add(U,div(scale(I(c.potential),2),scale(sq(j),9))))),div(I(c.B),mul(scale(I(c.m),2),j))))));
  for(const kind of ['natural','raw','gripped']){
   const gamma=I(kind==='natural'?0:c[kind]),a=add(U,gamma),reserve=sub(U,mul(gamma,u));
   if(reserve[0]<=0n)throw Error('full raw resolvent unavailable');
   const column=add(div(mul(a,sqrt(mul(u,p))),j16),div(I('1.094'),j56)),
    eps=add(div(add(mul(a,p),I('3.035')),j13),div(sq(column),reserve)),angle=mul(k,eps);
   rows.push({side:c.name,J,kind,capIndexQ160:eps.map(String),lockedAngleQ160:angle.map(String),capIndexUpper:toFloat(eps)[1],lockedAngleUpper:toFloat(angle)[1],wholeResolventUpper:toFloat(div(U,reserve))[1]});
  }
 }
 return {status:'Directed complete cap Cayley prices at the same physical parameter box, including nonsymmetric raw and genuine gripped designed interfaces',scaleBits:160,physicalConstantAbsolute:'8.959390e-11',positiveControlAbsolute:'7.860204e-10',impedance:'65536 for j<4096 and true common radial D0 for j>=4096, with C1 and exact moment correction retained',angleScope:'Transported full cap impedance; the two high projections are the actual cap Sturm projections',rows};
}
