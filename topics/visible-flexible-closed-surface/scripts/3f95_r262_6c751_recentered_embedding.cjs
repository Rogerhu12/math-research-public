'use strict';

// Recover an all-phase embedding from the actual 6c751 all-time C1 receipt.
// Removing the mean is a rigid translation chosen separately at each phase.
const I=require('./3f95_r262_binary_interval.cjs');
const V=require('./3f95_r262_r452_inner_native_six.cjs');
const Q=I.rat,zero=Q(0),one=Q(1),two=Q(2);
function dec(s){
  const [whole,frac='']=s.split('.');
  return Q(BigInt(whole+frac),10n**BigInt(frac.length));
}
const pos=z=>[z[0]>0n?z[0]:0n,z[1]>0n?z[1]:0n];
const maxOne=z=>[z[0]>I.S?z[0]:I.S,z[1]>I.S?z[1]:I.S];
function check(panels=1024){
  if(!Number.isSafeInteger(panels)||panels<16)throw Error('radial partition');
  const e=dec('.0055417276443119'),b0=dec('.1050559631330897');
  const perturb=dec('.4493951883302094'),b=dec('.108');
  const pert=I.add(I.mul(I.mul(two,I.sqrt(I.add(one,e))),I.add(b,b0)),I.add(I.sq(b),I.sq(b0)));
  if(pert[0]<=perturb[1])throw Error('cannot invert the recorded positive quadratic');
  const normBound=I.sqrt(I.add(I.sq(Q(5,4)),I.sq(I.mul(Q(43,100),Q(11,7)))));
  const c=I.mul(I.mul(Q(999,1000),b),normBound);
  const sin2=I.div(I.sq(b),I.sub(one,e));
  const nu=I.sqrt(I.mul(two,I.sub(one,I.sqrt(I.sub(one,sin2)))));
  const axis=Q(69,80),pmax=dec('3.399321721177'),support=dec('.37999085865');
  const outerW=I.sqrt(I.sub(I.add(pmax,I.sq(axis)),I.mul(I.mul(two,axis),dec('.999'))));
  const outerLower=I.sub(I.sub(support,c),I.mul(nu,outerW));
  if(c[1]>=dec('.154')[0]||nu[1]>=dec('.11')[0]||outerLower[0]<=0n)throw Error('outer support');
  let low=I.S*10n;
  for(let i=0;i<panels;i++){
    const x=[Q(i,panels)[0],Q(i+1,panels)[1]];
    const [r,,z]=V.inner(2,x,zero)[0];
    const after=I.sub(r,c);
    const num=I.mul(pos(I.sub(axis,r)),pos(I.sub(axis,after)));
    const denom=I.mul(r,after);
    const lip=maxOne(I.sqrt(I.div(num,denom)));
    const w=I.sqrt(I.add(I.sq(I.sub(r,axis)),I.sq(z)));
    const margin=I.sub(I.sub(support,I.mul(lip,c)),I.mul(nu,w));
    if(margin[0]<low)low=margin[0];
  }
  if(low<=0n||c[1]>=support[0]||c[1]>=dec('.4304575')[0])throw Error('inner wall or homotopy');
  return {input:'6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b',
    parent:V.R452,rank_run:'46607881990/142505202147',all_phases:true,
    inner_radial_cells:panels,scale:I.S.toString(),derivative_upper:b[1].toString(),
    recentered_position_upper:c[1].toString(),normal_difference_upper:nu[1].toString(),
    outer_support_lower:outerLower[0].toString(),inner_support_lower:low.toString()};
}
module.exports={check};
if(require.main===module)console.log(JSON.stringify(check()));
