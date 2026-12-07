import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {I,ONE,U,Z,fromFloat,add,sub,neg,mul,div,sq,sqrt,exp,log,scale,abs,hull,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric,sqrtJet} from './2026-12-07-e68bc6c3-R557-wider-positive-langer.mjs';
import {currentRadialParameters} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';
import {widerRadialTail} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
import {highDerivativeCompleteCaps} from './2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs';

function weightedLangerPieces(data,original,current,{side=1,end='.002',cells=256,anchor='.0005'}={}){
 const starts=I(anchor),finish=I(end),eta=[original.eta-1.336e-10,original.eta+1.336e-10],
 models=eta.map(e=>directedR487Metric(data,{eta:e,lambda:original.lambdaMetric,order:6})),
 southJoin=models[0].southJoin,r=[BigInt(current.roots[side].intervalQ160[0])-southJoin[1],BigInt(current.roots[side].intervalQ160[1])-southJoin[0]],
 sign=(n,v)=>side||!(n%2)?v:neg(v);
 function evalAt(t){
  const box=side?add(r,t):sub(r,t),a=models.map(m=>m.evaluate(box,U,box));
  if(a.some(x=>x.kError[1]||x.uError[1]))throw Error('unpaid flat jets');
  return a[0].k.map((x,n)=>sign(n,hull(x,a[1].k[n])));
 }
 function pw(x,n,d=1){return exp(scale(log(x),n,d));}
 const root=evalAt(Z),rootMu=root.slice(1,8),rangeMu=Array(7).fill(null);
 function prefix(l,h,depth=0){
  let a;try{a=evalAt([l[0],h[1]]);}catch(e){if(!/split |wide switch exponent/.test(String(e))||depth>32)throw e;const mid=scale(add(l,h),1,2);prefix(l,mid,depth+1);prefix(mid,h,depth+1);return;}
  for(let j=0;j<7;j++)rangeMu[j]=rangeMu[j]?hull(rangeMu[j],a[j+1]):a[j+1];
 }
 for(let i=0;i<64;i++)prefix(scale(starts,i,64),scale(starts,i+1,64));
 const rootG=sqrtJet(rootMu),rangeG=sqrtJet(rangeMu);let q=Z,tp=U;
 for(let j=0;j<=6;j++){q=add(q,mul(scale(j===6?rangeG[j]:rootG[j],2,2*j+3),tp));tp=mul(tp,starts);}
 let action=mul(pw(starts,3,2),q),index=0;
 const pieces=[];
 function cell(l,h,depth=0){
  const center=scale(add(l,h),1,2),half=scale(sub(h,l),1,2),domain=[l[0],h[1]];
  let kc,kr;try{kc=evalAt(center);kr=evalAt(domain);}catch(e){if(!/split |wide switch exponent/.test(String(e))||depth>32)throw e;cell(l,center,depth+1);cell(center,h,depth+1);return;}
  if(kr[0][0]<=0n)throw Error('positive collar lost');
  const gc=sqrtJet(kc.slice(0,7)),gr=sqrtJet(kr.slice(0,7));
  let inc=Z;for(let j=0;j<=6;j+=2)inc=add(inc,mul(scale(j===6?gr[j]:gc[j],2,j+1),pw(half,j+1)));
  const next=add(action,inc),x=[pw(scale(action,3,2),2,3)[0],pw(scale(next,3,2),2,3)[1]],
    kval=kr[0],kp=kr[1],kpp=scale(kr[2],2),
    pot=add(sub(div(mul(x,kpp),scale(sq(kval),4)),div(scale(mul(x,sq(kp)),5),scale(mul(sq(kval),kval),16))),div(I(5),scale(sq(x),16))),
    p=sqrt(div(kval,x)),pp=mul(scale(p,1,2),sub(div(kp,kval),div(p,x))),
    robin=div([0n,pp[1]>0n?pp[1]:0n],scale(sq(p),2));
  pieces.push({l:l.map(String),h:h.map(String),x:x.map(String),V:abs(pot).toString(),minusV:(pot[0]<0n?-pot[0]:0n).toString(),R:robin[1].toString(),bounds:{x:toFloat(x),V:toFloat([abs(pot),abs(pot)])[1],Q:toFloat(pot),R:toFloat(robin)[1]}});
  action=next;index++;
 }
 for(let i=0;i<cells;i++)cell(add(starts,scale(sub(finish,starts),i,cells)),add(starts,scale(sub(finish,starts),i+1,cells)));
 return {side,anchor,end,cells,pieces,rootScale:toFloat(pw(root[1],1,3)),anchorXQ160:pw(scale(mul(pw(starts,3,2),q),3,2),2,3).map(String),farXQ160:pw(scale(action,3,2),2,3).map(String),anchorX:toFloat(pw(scale(mul(pw(starts,3,2),q),3,2),2,3)),farX:toFloat(pw(scale(action,3,2),2,3)),last:pieces.at(-1),maxV:Math.max(...pieces.map(p=>p.bounds.V))};
}

function weightedAiryTail(c,pieces,lambda){
 const pow=(x,n,d=1)=>exp(scale(log(x),n,d)),upper=x=>[x[1],x[1]],lower=x=>[x[0],x[0]],
  p=I(c.p),V0=I(c.V),A=[BigInt(pieces.farXQ160[0]),BigInt(pieces.farXQ160[0])],R=[BigInt(pieces.last.R),BigInt(pieces.last.R)],
  maxV=pieces.pieces.reduce((v,r)=>BigInt(r.minusV)>v?BigInt(r.minusV):v,I(c.V)[1]),
  alpha=sub(sub(U,div(scale(R,2),lambda)),div([maxV,maxV],sq(lambda)));
 if(mul(A,lambda)[0]<U[0]||alpha[0]<=0n)return null;
 function S32(x){let term=x,S=x,D=U;const x3=mul(sq(x),x);for(let n=1;n<=32;n++){term=div(mul(term,x3),I(3*n*(3*n+1)));S=add(S,term);D=add(D,div(scale(term,3*n+1),x));}return{S:lower(S),D:lower(D)};}
 let I1=div(scale(V0,9,16),lambda),I2=div(scale(sq(V0),9,16),lambda);
 for(const r of pieces.pieces){
  const x=r.x.map(BigInt),v=[BigInt(r.V),BigInt(r.V)],d=div(sub([x[1],x[1]],[x[0],x[0]]),sq(S32(mul(lambda,[x[0],x[0]])).D));
  I1=add(I1,mul(v,d));I2=add(I2,mul(sq(v),d));
 }
 const {S,D}=S32(mul(A,lambda)),b=add(div(lambda,S),div(R,D)),res=add(div(sqrt(I2),lambda),mul(b,sqrt(div(I(2),lambda)))),
  price=mul(p,add(add(I1,div(b,D)),div(sq(res),alpha)));
 return {price,display:{price:toFloat(price)[1],alpha:toFloat(alpha)[0],I1:toFloat(I1)[1],I2:toFloat(I2)[1],farR:toFloat(R)[1],maxV:toFloat([maxV,maxV])[1]}};
}

const SHA=s=>createHash('sha256').update(s).digest('hex');
export function weightedCompleteCaps(data,original,current,whole){
 if(current.baseState!==original.stateSha256||whole.state!==original.stateSha256)throw Error('different physical states');
 const pieces=weightedLangerPieces(data,original,current,{side:1,anchor:'.0005',end:'.003',cells:1280}),
  c=currentRadialParameters[1],table=[];
 for(const lambda of [1024,1280,1536,1792,2048,2304,2560,2816,3072,3328,3584,4096,4608,5120,6144,7168,8192,10240,12288,16384,24576,32768,65536,131072,262144]){
  const r=weightedAiryTail(c,pieces,I(lambda));
  if(r)table.push({lambda,priceQ160:r.price.map(String),upper:r.display.price});
 }
 if(mul(scale(exp(scale(log(I(65536)),2,3)),2),[BigInt(pieces.anchorXQ160[0]),BigInt(pieces.anchorXQ160[0])])[0]<U[0])throw Error('weighted scaled-tail monotonicity');
 const tail=(c,lambda)=>{
  let r=widerRadialTail(c,lambda);
  if(c.side==='north')for(const t of table)if(I(t.lambda)[1]<=lambda[0]){const v=t.priceQ160.map(BigInt);if(!r||v[1]<r[1])r=v;}
  return r;
 };
 const caps=highDerivativeCompleteCaps(whole,current,{Js:[2**15,2**16,2**17,2**18,2**19,2**20],radialTail:tail}),
  negative=pieces.pieces.reduce((v,r)=>BigInt(r.minusV)>v?BigInt(r.minusV):v,I(c.V)[1]);
 return {status:'Same R556 complete caps with the actual weighted Langer continuation and every spectral order',
  state:whole.state,settings:{side:'north',anchor:'.0005',end:'.003',requestedCells:1280,actualCells:pieces.pieces.length,
   anchorXQ160:pieces.anchorXQ160,farXQ160:pieces.farXQ160,farRobinQ160:pieces.last.R,negativePotentialQ160:String(negative),
   pieceSHA256:SHA(JSON.stringify(pieces.pieces)+'\n')},table,caps};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8')),
  data=weightedCompleteCaps(read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
   read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),
   read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'),
   read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'));
 console.log(JSON.stringify({sha256:SHA(JSON.stringify(data)+'\n'),data}));
}

export {weightedLangerPieces,weightedAiryTail};
