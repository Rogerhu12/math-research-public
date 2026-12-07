import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {I,U,Z,add,sub,neg,mul,div,sq,sqrt,exp,log,scale,abs,hull,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-07-e68bc6c3-R557-wider-positive-langer.mjs';

function airySlopeBounds(){
 const X=I(10),x3=mul(sq(X),X),N=80,ratio=div(x3,I((3*N)**2)),tail=t=>[0n,div(t,sub(U,ratio))[1]];
 let c=U,s=X,C=c,S=s,Cd=Z,Sd=U;
 for(let n=1;n<=N;n++){c=div(mul(c,x3),I(3*n*(3*n-1)));s=div(mul(s,x3),I(3*n*(3*n+1)));C=add(C,c);S=add(S,s);Cd=add(Cd,div(scale(c,3*n),X));Sd=add(Sd,div(scale(s,3*n+1),X));}
 const cn=div(mul(c,x3),I(3*(N+1)*(3*(N+1)-1))),sn=div(mul(s,x3),I(3*(N+1)*(3*(N+1)+1)));
 C=add(C,tail(cn));S=add(S,tail(sn));Cd=add(Cd,tail(div(scale(cn,3*(N+1)),X)));Sd=add(Sd,tail(div(scale(sn,3*(N+1)+1),X)));
 return [div(Cd,Sd)[0],div(C,S)[1]];
}
function radialConstantCells(data,original,current,{side=1,end='.003',cells=512,subcells=32}={}){
 const models=[original.eta-1.336e-10,original.eta+1.336e-10].map(eta=>directedR487Metric(data,{eta,lambda:original.lambdaMetric,order:6})),join=models[0].southJoin,
 r=[BigInt(current.roots[side].intervalQ160[0])-join[1],BigInt(current.roots[side].intervalQ160[1])-join[0]],
 sign=(n,v)=>side||!(n%2)?v:neg(v),evalAt=t=>{const box=side?add(r,t):sub(r,t),z=models.map(m=>m.evaluate(box,U,box));if(z.some(a=>a.kError[1]||a.uError[1]))throw Error('unpaid jets');return z[0].k.map((a,n)=>sign(n,hull(a,z[1].k[n])));},
 endpoint=I(end),out=[],root=evalAt(Z);
 function part(l,h,depth=0){
  const mid=scale(add(l,h),1,2),domain=[l[0],h[1]];let kc,kr;try{kc=evalAt(mid);kr=evalAt(domain);}catch(e){if(!/split |wide switch exponent/.test(String(e))||depth>32)throw e;part(l,mid,depth+1);part(mid,h,depth+1);return;}
  for(let j=0;j<subcells;j++){
   const a=add(l,scale(sub(h,l),j,subcells)),b=add(l,scale(sub(h,l),j+1,subcells)),d=sub([a[0],b[1]],mid);
   let k=kr[6];for(let n=5;n>=0;n--)k=add(kc[n],mul(d,k));
   k=[k[0]>0n?k[0]:0n,k[1]];if(k[1]<0n)throw Error('lost positive collar');
   out.push({h:sub(b,a),k});
  }
 }
 for(let i=0;i<cells;i++)part(scale(endpoint,i,cells),scale(endpoint,i+1,cells));
 const k1=root[1],k2=root[2],p=exp(scale(log(k1),1,3)),shift=div(k2,scale(k1,5));
 return {side,end,count:out.length,p,shift,airy:airySlopeBounds(),cells:out};
}
function constantStep(q,h,D,upper=false){
 const z=mul(q,sq(h));if(z[1]>=I('.01')[0])throw Error('refine transfer cell');
 let C=U,H=U,tc=U,ts=U;
 for(let n=1;n<=2;n++){tc=div(mul(tc,z),I((2*n-1)*(2*n)));ts=div(mul(ts,z),I(2*n*(2*n+1)));C=add(C,tc);H=add(H,ts);}
 const tail=t=>[0n,div(mul(t,z),mul(I(30),sub(U,div(z,I(30)))))[1]];
 C=add(C,tail(tc));H=add(H,tail(ts));const S=mul(h,H);
 if(D===null)return div(C,S)[1];
 const m=div(add(mul(C,[D,D]),mul(q,S)),add(mul(S,[D,D]),C));return m[upper?1:0];
}
function directRadialBox(model,lower,upper=lower){
 const nl=mul(sq(I(lower)),I(lower)),nu=mul(sq(I(upper)),I(upper));let dl=0n,du=null;
 for(let i=model.cells.length-1;i>=0;i--){const {h,k}=model.cells[i];dl=constantStep(mul(nl,[k[0],k[0]]),h,dl);du=constantStep(mul(nu,[k[1],k[1]]),h,du,true);}
 const remainder=sub(sub([dl,du],mul(mul(model.p,model.airy),[I(lower)[0],I(upper)[1]])),model.shift);
 return {lambda:[lower,upper],D:toFloat([dl,du]),remainder:toFloat(remainder),boundQ160:[abs(remainder),abs(remainder)].map(String),bound:toFloat([abs(remainder),abs(remainder)])[1]};
}

export function finiteRiccatiEnvelope(data,original,current){
 if(current.baseState!==original.stateSha256)throw Error('different actual states');
 const model=radialConstantCells(data,original,current,{side:1,end:'.003',cells:512,subcells:32}),boxes=[];
 for(let i=0;i<192;i++)boxes.push(directRadialBox(model,512+8*i,520+8*i));
 return {state:original.stateSha256,settings:{side:'north',end:'.003',coarseCells:512,subcells:32,actualCells:model.count,
 lambdaStart:512,lambdaEnd:2048,lambdaStep:8,positiveTransferTerms:2,
 pQ160:model.p.map(String),shiftQ160:model.shift.map(String),airyQ160:model.airy.map(String)},boxes};
}

// A bound for every nu>=lambda, not an assertion that the actual remainder is monotone.
// The complete infinite tail is furnished by the existing weighted-Langer oracle.
export function finiteRiccatiTail(c,lambda,boxes,weightedTail){
 let ans=weightedTail(c,lambda);
 if(c.side!=='north'||lambda[0]<I(512)[1]||lambda[0]>=I(2048)[0])return ans;
 let high=weightedTail(c,I(2048));if(!high)throw Error('missing entire continuation above 2048');
 let b=high[1];for(const q of boxes)if(I(q.lambda[1])[1]>=lambda[0]){
  const v=BigInt(q.boundQ160[1]);if(v>b)b=v;
 }
 if(!ans||b<ans[1])ans=[b,b];
 return ans;
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8')),
 result=finiteRiccatiEnvelope(read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
 read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),
 read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'));
 console.log(JSON.stringify({sha256:createHash('sha256').update(JSON.stringify(result)+'\n').digest('hex'),data:result}));
}
export {airySlopeBounds,radialConstantCells,directRadialBox};
