/* Exact angular bounds for the fixed C9-convolved FE KW profile.
 * This consumes the existing harmonic input; it does not solve a new PDE.
 */
import {I,Z,U,add,sub,mul,div,sq,scale,exp,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function certifyFrozenKWAngular(harmonic,normalization){
 const b=Array.from({length:harmonic.degree+1},()=>0n);
 for(const row of harmonic.H)for(let j=1;j<b.length;j++){const q=abs(I(row[j]));if(q>b[j])b[j]=q;}
 const factor=div(scale(I(normalization.A),2),I(normalization.reference)),rows=[];
 if(factor[1]>I(2)[0])throw Error('frozen KW factor exceeds two');
 for(const width of ['0','.001','.004','.017','.045','.1']){
  const s=I(width);let im=Z,d=Z;
  for(let j=1;j<b.length;j++){
   const ep=exp(scale(s,j)),em=exp(scale(s,-j)),ch=scale(add(ep,em),1,2),sh=scale(sub(ep,em),1,2),v=[b[j],b[j]];
   im=add(im,mul(v,sh));d=add(d,scale(mul(v,ch),3*j));
  }
  if(im[1]>=I('.1')[0])throw Error('tanh pole exclusion margin');
  const sech=div(U,sq(sub(U,scale(sq(im),1,2))));
  rows.push({physicalStripThreeTheta:width,imaginaryHUpper:toFloat(im)[1],physicalHThetaUpper:toFloat(d)[1],
   frozenZModulusUpper:toFloat(factor)[1],physicalZThetaUpper:toFloat(mul(mul(factor,sech),d))[1]});
 }
 return{status:'directed whole-time angular bounds of the actual frozen KW profile',degree:harmonic.degree,knots:harmonic.time.length,
  inputGitBlob:'06884e98284f039250d88d3af7ae484ebe5567e4',factorUpper:toFloat(factor)[1],rows,
  proof:'nonmean P1 coefficients are convex combinations of frozen nodal values; positive unit-mass C9 convolution preserves their bounds; |Im H|<.1 excludes every tanh pole and implies |tanh H|<=1; |sech^2 H|<=1/(1-Im(H)^2/2)^2'};
}
