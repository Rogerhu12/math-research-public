/** Reconstruct a scalar time jet from its acceleration and shared endpoint
 * values before taking its angular derivatives. All rows represent the
 * physical scalar field on one specified closed original-time interval.
 */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {bernsteinTimePowers} from './2026-12-06-e68bc6c3-R487-angular-time-model.mjs';
import {cubicElementPrimitives} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
const {I,as,add,sub,mul,div,neg,scalar,zero,two}=pairedFieldPrimitives();
const {t128,complexPacket,cosinePacket}=cubicElementPrimitives();
function primitive(values,left,half){
 const coefficients=[left];
 for(let j=0;j<values.length;j++){
  const z=div(mul(half,values[j]),I(j+1));
  coefficients.push(z);
  coefficients[0]=j%2?sub(coefficients[0],z):add(coefficients[0],z);
 }
 return coefficients;
}
export function anchoredScalarPowers(block,a,b){
 if(!block.q||block.q.length!==block.v.length||block.p.length!==block.q.length||!(a<b))
  throw Error('acceleration and endpoint traces on the same positively oriented panel required');
 const half=div(sub(as(b),as(a)),two),v=[],p=[];
 for(let j=0;j<block.q.length;j++){
  const q=bernsteinTimePowers(block.q[j]).map(t128),P=primitive(q,block.p[j][0],half);
  p.push(P);v.push(primitive(P,block.v[j][0],half));
 }
 return {v,p};
}
export function angularOpticalPackets(T,v,p){
 const cosinePrime=coefficients=>{
  const a=coefficients.flatMap((row,j)=>[[zero],row.map(x=>div(scalar(x,j),two))]);
  return complexPacket(T,a);
 };
 return {vY:cosinePrime(v),vYY:cosinePacket(T,v.map((row,j)=>row.map(x=>neg(scalar(x,j*j))))),pY:cosinePrime(p)};
}

