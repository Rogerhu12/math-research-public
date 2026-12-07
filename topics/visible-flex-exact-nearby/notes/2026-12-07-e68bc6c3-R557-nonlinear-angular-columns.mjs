import {I,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const power=(x,n,d=1)=>exp(scale(log(x),n,d));
const q128=z=>{const x=BigInt(z)<<32n;return[x,x];},n128=z=>q128((BigInt(z[1])>-BigInt(z[0])?BigInt(z[1]):-BigInt(z[0])).toString());
export function pricePrescribedNonlinearAngularColumns(turns,whole){
 const gates=[],caps=[],rows=[];
 const check=(name,x,b)=>{if(x[1]>=I(b)[0])throw Error(name);gates.push({name,bound:b,upperQ160:String(x[1]),upper:toFloat(x)[1]});};
 for(let side=0;side<2;side++){
  const r=turns.roots[side],p=r.principalQ128,v=q128(r.liouvilleQ128.potential),pv=q128(r.liouvilleQ128.derivative),lp=q128(r.liouvilleQ128.logSlope),
   vs=add(v,scale(sq(lp),1,2)),vps=add(pv,mul(lp,add(scale(v,2),scale(sq(lp),1,2))));
  for(const k of ['a','d']){
   const z=p[k].map(n128),N=I(4096),
    C=div(add(add(scale(mul(add(I(9),div(add(I(3),vs),sq(N))),z[2]),4),div(scale(mul(I('3.001'),z[3]),4),N)),div(add(z[4],scale(mul(z[1],vps),2)),sq(N))),sq(I('8.99'))),
    constant=add(add(add(scale(mul(z[2],add(v,vs)),4),scale(mul(z[3],sqrt(add(v,vs))),4)),add(z[4],scale(mul(z[1],vps),2))),scale(z[3],6)),
    quadratic=add(scale(z[2],36),scale(z[3],6));
   check(side+':'+k+' complete high double-commutator',C,'.361');check(side+':'+k+' constant commutator coefficient',constant,'1000');check(side+':'+k+' quadratic commutator coefficient',quadratic,'1000');
  }
  const rawAll=q128(whole.globals[side].rawAllOrderQ128),data=whole.rows.filter(x=>x.side===side),
   p4096=div(q128(data.find(x=>x.N===4096).retained.exactScalarMomentCoefficient),I(side?'.939':'1.94')),
   normFinite=div(rawAll,I(65536)),normHigh=mul(p4096,power(I(4096),-4,3)),
   delta=I(side?'.039639':'.048356'),trace=I(side?'905524':'12165'),
   gripDelta=add(delta,mul(I('1e-8'),trace)),gripGamma=div(gripDelta,sub(U,gripDelta)),
   rawGamma=I(side?'.041275':'.050813');
  check(side+': finite complete radial normalization',normFinite,'.00152');check(side+': high complete radial normalization',normHigh,'.00152');check(side+': designed grip gamma',gripGamma,side?'.05120':'.05095');
  caps.push({side,rawGamma:toFloat(rawGamma)[1],designedGamma:toFloat(gripGamma)[1],rawAllUpper:toFloat(rawAll)[1]});
  for(const J of [8192,16384,65536,262144,1048576,4194304,16777216]){
   const ref=data.filter(x=>x.N<=J).at(-1),p=div(q128(ref.retained.exactScalarMomentCoefficient),I(side?'.939':'1.94')),j=I(J);
   const calc=g=>add(mul(add(mul(add(U,g),p),I('3.035')),power(j,-1,3)),div(sq(add(mul(mul(add(U,g),sqrt(mul(I('.00152'),p))),power(j,-1,6)),mul(I('1.094'),power(j,-5,6)))),sub(U,mul(g,I('.00152')))));
   const raw=calc(rawGamma),grip=calc(I(side?'.05120':'.05095'));
   rows.push({side,J,rawQ160:raw.map(String),rawUpper:toFloat(raw)[1],gripQ160:grip.map(String),gripUpper:toFloat(grip)[1]});
  }
 }
 return {status:'Same R556 nonlinear radial zero: full current angular columns and complete raw/designed cap Cayley operators in the actual Sturm space; all intermediate orders retained',scope:'No Fourier-label substitution is made',gates,caps,rows};
}
