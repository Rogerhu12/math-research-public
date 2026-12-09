/** Enclose the bare R497 determinant on each original balanced time leaf.
 * The signed mean is kept apart from higher Möbius harmonics.  No physical
 * denominator, P355 projection, exterior multiplier or phase test is applied.
 */
import {mkdirSync,readFileSync,writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {bernsteinTimePowers} from './2026-12-06-e68bc6c3-R487-angular-time-model.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {fromFloat,add,sub,mul,div,scale,U} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {cosine,physicalFields,S} from './2026-12-07-e68bc6c3-R570-packed-signed-forcing.mjs';

const [original,out,partString,countString,prefix]=process.argv.slice(2);
const short=prefix==='--south-prefix';
const part=Number(partString),count=Number(countString);
if(!Number.isSafeInteger(count)||count<1||!Number.isSafeInteger(part)||part<0||part>=count)
  throw Error('select one of the declared consecutive radial pieces');
const packet=readBalancedMeridianInput(original),raw=packet.jets,state=packet.cutState;
const {I,as,add:plus,sub:minus,mul:times,div:divide,sq,scalar}=pairedFieldPrimitives();
// Exact C4 Hermite controls reconstructed from the pinned 7232 x 97
// acceleration-jet export. The central two endpoint-balanced primitives
// are still determined by the original bidirectional integration.
raw.originalControls=i=>{
  const h=minus(as(raw.times[i+1]),as(raw.times[i]));
  const d1=divide(h,I(5)),d2=divide(sq(h),I(20)),m=raw.e;
  return Array.from({length:m},(_,j)=>{
    const k=3*(i*m+j),q=as(raw.jets[k]),r=as(raw.jets[k+3*m]);
    const a=times(d1,as(raw.jets[k+1])),b=times(d1,as(raw.jets[k+3*m+1]));
    const c=times(d2,as(raw.jets[k+2])),d=times(d2,as(raw.jets[k+3*m+2]));
    return [q,plus(q,a),plus(plus(q,scalar(a,2)),c),plus(minus(r,scalar(b,2)),d),minus(r,b),r];
  });
};
const metric=directedR487Metric(packet.metricData,{eta:state.gamma,lambda:state.lambda_metric,order:9});
const cuts=Array.from(new Set([...raw.times,5.05,6])).sort((a,b)=>a-b);
const L=short?0:Math.floor(part*11906/count),R=short?4:Math.floor((part+1)*11906/count);
if(short&&part!==0)throw Error('the forward prefix starts at the exact southern state');
const clock=prepareDirectedMetricClock(metric,short?cuts.slice(0,9):cuts,{tolerance:'1e-18',keepModel:i=>L<=i&&i<R,
  onProgress:u=>{if(u.metricLeaves%2500===0)console.log('ORIGINAL_MATERIAL_CLOCK',part,u.metricLeaves,u.last);}});
if(short?(clock.pieces.length<4||clock.pieces[3].b>=5.05):(clock.pieces.length!==11906))
  throw Error('different original directed metric partition');
const warp=fromFloat(state.warp),a2=mul(warp,warp),den=sub(U,a2);
const J=cosine([[scale(div(add(U,a2),den),3)],[scale(div(warp,den),6)]]);
const data=[];
const angularHead=32,timeHead=3,width=(1+timeHead)*(2*angularHead+1);
const heads=Buffer.alloc((R-L)*width*8);
let saved=0;
if(!short&&part===0){
  if(!prefix)throw Error('the first four material measurements must be carried forward');
  const early=JSON.parse(readFileSync(prefix));
  if(early.first!==0||early.end!==4||early.rows.length!==4||early.state!==packet.stateSha256||early.clock!==packet.timesSha256||
      early.head.angularHead!==angularHead||early.head.timeHead!==timeHead)throw Error('different physical prefix');
  const bare=readFileSync(join(dirname(prefix),early.head.file));
  if(bare.length!==4*width*8||createHash('sha256').update(bare).digest('hex')!==early.head.sha256)
    throw Error('different prefix data');
  early.rows.forEach((row,i)=>{
    if(row[0]!==i||row[1]!==clock.pieces[i].a||row[2]!==clock.pieces[i].b)throw Error('different leading metric leaves');
    data.push(row);
  });
  bare.copy(heads);saved=4;
}
const cast=q=>Number(q)/Number(S);
const upper=q=>cast(q)*(1+2e-15)+1e-95;
const mod=x=>x<0n?-x:x;
const completePrefix=Symbol('all four forward leaves measured');
try{visitBalancedElements(raw,clock.times,(i,l,r,field)=>{
  if(i<L||i>=R||i<saved)return;
  const parent=clock.byInterval.get(l+'|'+r);
  if(!parent||parent!==clock.pieces[i])throw Error('material and original metric leaves differ');
  const model=parent.model;
  const wi=cosine([parent.reciprocal],[parent.reciprocalRemainder]);
  const u=cosine([model.u],[model.uRemainder]),k=cosine([model.k],[model.kRemainder]);
  const vv=field.v.map(bernsteinTimePowers),pp=field.p.map(bernsteinTimePowers);
  const q=cosine(field.q.map(bernsteinTimePowers));
  const F=physicalFields(cosine(vv),cosine(pp),q,u,k,wi,J,{
    vy:cosine(vv,[],1),py:cosine(pp,[],1),vyy:cosine(vv,[],2)
  }).F;
  if(F.degree>194||F.err<0n)throw Error('incorrect bare determinant');
  const mean=F.rows[0][F.m],others=F.norm-mod(mean)+F.err;
  // Each nonconstant time power has modulus <=1; these are complete
  // physical-angle-independent moduli since the Mobius latitude is real.
  // Retain the same-signed constant numerator separately for later use.
  let kept=0n;
  for(let k=0;k<=timeHead;k++)for(let j=-angularHead;j<=angularHead;j++){
    const q=(k<=F.t&&Math.abs(j)<=F.m)?F.rows[k][F.m+j]:0n;
    heads.writeDoubleLE(cast(q),8*((i-L)*width+k*(2*angularHead+1)+j+angularHead));
    kept+=mod(q);
  }
  // This is a Laurent head in the REAL Mobius angle, not a physical
  // Fourier head. The residual encloses all omitted time and angular
  // powers, all Q136 work, and conversion of every kept coefficient.
  const headRemainder=upper(F.norm-kept+F.err)+2e-15*upper(kept)+1e-95;
  data.push([i,l,r,upper(F.norm+F.err),cast(mean),upper(others+1n)+2e-15*Math.abs(cast(mean))+1e-95,upper(F.err),headRemainder]);
  if(data.length===1||data.length%500===0)console.log('BARE_MATERIAL_TRACE',part,data.length,i,l,r);
  if(short&&data.length===4)throw completePrefix;
});}catch(e){if(e!==completePrefix)throw e;}
data.sort((a,b)=>a[0]-b[0]);
if(data.length!==R-L||data.some((x,k)=>x[0]!==L+k||(k>0&&x[1]!==data[k-1][2])))
  throw Error('missing or repeated original material leaf');
const receipt={method:'Q136 signed bare F, exact complete Hermite jet on original Q160 clock',
  state:packet.stateSha256,clock:packet.timesSha256,first:L,end:R,rows:data,
  head:{angularHead,timeHead,scalar:'little-endian Float64 Laurent coefficients on the Mobius angle',
    file:'bare-r497-signed-head-'+(short?'prefix':part)+'.bin',sha256:createHash('sha256').update(heads).digest('hex')}};
mkdirSync(out,{recursive:true});
writeFileSync(join(out,receipt.head.file),heads);
const p=join(out,short?'bare-r497-south-prefix.json':'bare-r497-material-'+part+'.json');
writeFileSync(p,JSON.stringify(receipt)+'\n');
const peak=Math.max(...data.map(x=>x[3]));
console.log('BARE_R497_MATERIAL',part,L,R,peak,createHash('sha256').update(readFileSync(p)).digest('hex'));
