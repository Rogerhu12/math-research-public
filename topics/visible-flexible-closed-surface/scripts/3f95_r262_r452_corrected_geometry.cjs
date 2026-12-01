'use strict';

const I=require('./3f95_r262_binary_interval.cjs');
const C=require('./3f95_root_complete_correction_interval.cjs');
const N=require('./3f95_root_complete_normal_tube_predicates.cjs');
const Native=require('./3f95_r262_r452_inner_native_six.cjs');

const FIELD='8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a';
const ARCHIVE='ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0';
function fraction(v){
  const parts=String(v).split('/');
  if(parts.length>2)throw Error('invalid rational');
  return I.rat(BigInt(parts[0]),parts.length===2?BigInt(parts[1]):1n);
}
const directed=pair=>{
  if(!Array.isArray(pair)||pair.length!==2||!pair.every(Number.isFinite)||pair[1]<pair[0])
    throw Error('invalid directed native endpoints');
  return [I.real(pair[0])[0],I.real(pair[1])[1]];
};
function make(field,rank,arc){
  const staticAssess=Native.cartesianField(field,rank);
  if(rank.native_coefficient!==FIELD||rank.native_archive!==ARCHIVE)
    throw Error('the native closed-wave archive is not R452');
  const correction=C.make(field);
  function active(packet,h,options){
    const {j,n,i,half}=packet;
    if(packet.native!==Native.R452||packet.archive!==ARCHIVE||packet.field!==FIELD||
       packet.corotating_rate!==1||![0,1,4,5].includes(j)||![0,1].includes(half)||
       !Number.isSafeInteger(n)||n<8||!Number.isSafeInteger(i)||i<0||i>=n||
       !Array.isArray(packet.six)||packet.six.length!==6)
      throw Error('different physical native six-jet cell');
    const x=[fraction(packet.x[0])[0],fraction(packet.x[1])[1]];
    const anglePart=(k)=>I.mul(C.PI,I.rat(BigInt(half*n+k),BigInt(n)));
    const phi=[anglePart(i)[0],anglePart(i+1)[1]];
    const [s,c]=C.sincos(phi);
    const q=arc.jets(j,x);
    const d=typeof correction.sixAtRelativeAzimuth==='function'
      ?correction.sixAtRelativeAzimuth(q,phi,h).rotating
      :correction.six(q,I.add(phi,h),h).rotating;
    // These are component changes on the true Cartesian jets after
    // differentiation. No derivative of the moving reporting frame
    // is to be added to already computed X_x, X_u, X_xx, X_xu, X_uu.
    const cyl=v=>[I.add(I.mul(c,v[0]),I.mul(s,v[1])),
      I.sub(I.mul(c,v[1]),I.mul(s,v[0])),v[2]];
    const full=packet.six.map((slot,k)=>{
      if(slot.length!==3)throw Error('invalid native vector');
      return I.plus(slot.map(directed),cyl(d[k]));
    });
    return {six:full,geometry:N.assess(full,{...options,normal_sign:-1})};
  }
  return {active,static:(j,x,u,h,options)=>staticAssess(j,x,u,h,arc,options)};
}
module.exports={make};
