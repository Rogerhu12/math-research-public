/* One new directed lower bound for the actual final negative-band action.
 * The already established R487 sign and root uniqueness are reused.
 * Nonresolved seam cells are omitted, never replaced by sampled values.
 */
import {ONE,I,add,sub,sym,sqrt,fd,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric,MetricSplit} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
export function finalNegativeAction(data,rootReceipt){
 if(rootReceipt.eta!==4.061398403453756e-6||rootReceipt.lambdaMetric!==6.581255954053919e-7)throw Error('different physical metric');
 const M=directedR487Metric(data,{eta:rootReceipt.eta,lambda:rootReceipt.lambdaMetric,order:0}),roots=rootReceipt.roots,
  left=BigInt(roots[0].upperQ160),right=BigInt(roots[1].lowerQ160),N=2048n;
 let total=0n,accepted=0,split=0,skipped=0,skipWidth=0n,worstDepth=0;
 function cell(l,r,depth){
  worstDepth=Math.max(worstDepth,depth);
  const tl=sub([l,l],M.southJoin),tr=sub([r,r],M.southJoin),domain=[tl[0],tr[1]];let k;
  try{const v=M.evaluate(domain,I(1),domain);k=add(v.k[0],sym(v.kError));}
  catch(error){if(!(error instanceof MetricSplit))throw error;}
  if((!k||k[1]>=0n)&&depth<22){const m=(l+r)>>1n;split++;cell(l,m,depth+1);cell(m,r,depth+1);return;}
  if(!k||k[1]>=0n){skipped++;skipWidth+=r-l;return;}
  const q=sqrt([-k[1],-k[1]])[0];total+=fd((r-l)*q,ONE);accepted++;
 }
 for(let i=0n;i<N;i++)cell(left+(right-left)*i/N,left+(right-left)*(i+1n)/N,0);
 return {status:'directed lower bound for the true negative-band action; omitted cells contribute zero using the existing R487 negative-sign theorem',
  eta:rootReceipt.eta,lambdaMetric:rootReceipt.lambdaMetric,rootReceipt:'R487-final-physical-turning-circles-receipt.json',
  scaleBits:160,interiorBoundsQ160:[String(left),String(right)],initialCells:Number(N),accepted,split,skipped,
  omittedWidthUpper:toFloat([0n,skipWidth])[1],maxDepth:worstDepth,actionLowerQ160:String(total),
  actionLowerDecimalNumerator:fd(total*10n**15n,ONE).toString(),decimalDenominator:'1000000000000000',
  scope:'integral from the first true turn to the second of sqrt(-k) d tau; no angular principal coefficient, scalar, return-map approximation or conjugacy is substituted'};
}
