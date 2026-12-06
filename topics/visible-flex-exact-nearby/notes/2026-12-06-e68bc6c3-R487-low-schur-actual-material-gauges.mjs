import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {as,ONE,zero,one,sub,add,mul,neg,absTop,max,min,upper}=pairedFieldPrimitives();
function report(z){
 return {lowerQ128:String(z[0]),upperQ128:String(z[1]),absoluteUpper:upper(absTop(z))};
}
/* Call observe from an existing true balanced-C4 traversal. Add anchorTime to
 * the meridian partition if it was not already a node. The target is the
 * original amplitude datum used by the physical nonlinear solver. */
export function actualMaterialGaugeObserver(packet,anchorTime,target){
 if(packet.e!==97||!Number.isFinite(anchorTime)||!Number.isFinite(target))throw Error('physical scalar gauge parameters');
 const a=neg(as(.43));
 function mean(row){
  let result=zero;
  for(let j=packet.e-1;j>=0;j--)result=add(Array.isArray(row[j])?row[j]:as(row[j]),mul(a,result));
  return result;
 }
 const south=mean(packet.start),north=mean(packet.end),center=sub(south,north);
 let leftValue=null,rightValue=null;
 function observe(l,r,coeff){
  if(l<anchorTime&&r>anchorTime)throw Error('actual material gauge time straddled');
  if(l===anchorTime)rightValue=coeff.v[1][0];
  if(r===anchorTime)leftValue=coeff.v[1].at(-1);
 }
 function finish(){
  if(!leftValue||!rightValue)throw Error('unpaid true gauge trace');
  const anchor=[max(leftValue[0],rightValue[0]),min(leftValue[1],rightValue[1])];
  if(anchor[0]>anchor[1])throw Error('incompatible balanced gauge traces');
  return {actualAnchorTime:anchorTime,targetUsed:target,south:report(south),north:report(north),centerDifference:report(center),trueBalancedMobiusModeOne:report(anchor),amplitudeDifference:report(sub(anchor,as(target)))};
 }
 return {observe,finish};
}
