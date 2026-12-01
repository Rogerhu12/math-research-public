'use strict';

const input=require('./3f95_root_material_margin_d2_prefix.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');
const geometry=require('./3f95_short_waist_d2_repaired_band_tube.cjs');
const {up,dn}=require('./3f95_short_waist_d2_analytic_rim_uniform_bounds.cjs').fp;
const positive=(x)=>{if(!(x>0))throw Error('positive denominator required');return x;};
function transfer(band) {
  if(band.coeff!==input.registered || band.width!==5/16 || !(band.radius>=.385))throw Error('band identity');
  const r=.3833,A=69/80,P=3.779647747481611/2;
  const dy=up(band.displacement+up(up(r)*band.normalDifference));
  // Source 60dd12d6, already valid on the complete original 216-piece band.
  const rho=dn(.99744-dy), n=band.normalDifference, deltaE=up(2*dy/positive(rho));
  const pSize=up(up(P+up(r))+A);
  const drop=up(up(pSize*n)+up(dy+up(A*deltaE)));
  const trans=dn(.04097826-drop);
  const diameter=up(3.83175421556+up(2*band.displacement));
  const ratio=dn(dn(r)/diameter),material=dn(.1929999999/diameter);
  const whole=.08460000000000001, lower=.08410781402047;
  if(!(trans>0 && rho>A && up(up(r)*band.curvature)<1 && ratio>.1 &&
       material>.05 && band.wholeGram<lower))throw Error('closed transfer failed');
  return {retained:input.registered,complement:'e7c42f27594cbe0fc8d1beafb577294f9b66c03ff2e12ae2d9c9ad9a4ff97ce7',
    chart:'f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1',
    native:'d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2',
    complementGramReceipt:'c34f56a3da501ae2a4c361cd83c0b380d39fff73d02b0280dcdef61eb5e88eec',
    complementTubeReceipt:'fd7d36afd785c372515de9cb5b9e9f2614ca0ef0f6148fce3349ad976617736b',
    complementSizeMarks:'c213449959b57191d2aeef4bb449149c08707c7d41f890ae46e63f15127e9e21',
    complementPoint:'9fdf9bf3afa5e66fd44ce0a6055d077bb585572606b3b3fd51f62d41ff05d3ea',
    previousBandSupport:'60dd12d68779d8614021f2aeac2827b9b5024887f978dc44f738abf3c0209c51',
    maximumOffsetDisplacement:dy,maximumRadialUnitChange:deltaE,
    minimumBandOffsetRadius:rho,minimumBandCircleSupport:trans,wholeGramUpper:whole,
    preservedComplementPointLower:lower,fullGramSupremumExactlyPreserved:true,
    r,initialDiameterUpper:diameter,rOverDLower:ratio,materialOverDLower:material,
    markerChordDifferenceLower:.13905592924,band};
}
module.exports={transfer};
if(require.main===module){
  const b=input.build(); if(observer.coefficientDigest(b)!==input.registered) throw Error('frozen field');
  console.log(JSON.stringify(transfer(geometry.tube(b))));
}
