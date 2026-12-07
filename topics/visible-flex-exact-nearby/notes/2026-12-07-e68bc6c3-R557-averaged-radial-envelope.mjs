import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {I,U,Z,add,sub,neg,mul,div,sq,sqrt,exp,log,scale,abs,hull,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-07-e68bc6c3-R557-wider-positive-langer.mjs';
import {airySlopeBounds} from './2026-12-07-e68bc6c3-R557-direct-finite-riccati.mjs';

function averagedRadialCells(data,original,current,{side=1,end='.003',cells=512,subcells=16}={}){
 const models=[original.eta-1.336e-10,original.eta+1.336e-10].map(eta=>directedR487Metric(data,{eta,lambda:original.lambdaMetric,order:6})),
 join=models[0].southJoin,r=[BigInt(current.roots[side].intervalQ160[0])-join[1],BigInt(current.roots[side].intervalQ160[1])-join[0]],
 sign=(n,v)=>side||!(n%2)?v:neg(v),evalAt=t=>{const box=side?add(r,t):sub(r,t),z=models.map(m=>m.evaluate(box,U,box));if(z.some(a=>a.kError[1]||a.uError[1]))throw Error('unpaid jets');return z[0].k.map((a,n)=>sign(n,hull(a,z[1].k[n])));},
 ip=(x,n)=>{let z=U;for(let i=0;i<n;i++)z=mul(z,x);return z;},endpoint=I(end),out=[],root=evalAt(Z);let primitive=0n;
 function part(l,h,depth=0){
  const mid=scale(add(l,h),1,2),domain=[l[0],h[1]];let kc,kr;
  try{kc=evalAt(mid);kr=evalAt(domain);}catch(e){if(!/split |wide switch exponent/.test(String(e))||depth>32)throw e;part(l,mid,depth+1);part(mid,h,depth+1);return;}
  for(let j=0;j<subcells;j++){
   const a=add(l,scale(sub(h,l),j,subcells)),b=add(l,scale(sub(h,l),j+1,subcells)),length=sub(b,a),da=sub(a,mid),db=sub(b,mid);
   let k=Z;
   for(let n=0;n<=6;n++){let moment=div(sub(ip(db,n+1),ip(da,n+1)),scale(length,n+1));if(n===6&&moment[0]<0n)moment=[0n,moment[1]];k=add(k,mul(n===6?kr[n]:kc[n],moment));}
   k=[k[0]>0n?k[0]:0n,k[1]];if(k[1]<0n)throw Error('lost positive average');
   const err=scale(mul(sq(length),[abs(kr[1]),abs(kr[1])]),1,8);if(err[1]>primitive)primitive=err[1];
   out.push({h:length,k});
  }
 }
 for(let i=0;i<cells;i++)part(scale(endpoint,i,cells),scale(endpoint,i+1,cells));
 return {side,end,count:out.length,p:exp(scale(log(root[1]),1,3)),shift:div(root[2],scale(root[1],5)),airy:airySlopeBounds(),primitive:[primitive,primitive],cells:out};
}
function transferSeries(q,h){
 const z=mul(q,sq(h));if(z[1]>=I('.01')[0])throw Error('refine positive transfer');
 let C=U,H=U,tc=U,ts=U,A=scale(U,2,3),ta=A;
 for(let n=1;n<=2;n++){
  tc=div(mul(tc,z),I((2*n-1)*(2*n)));ts=div(mul(ts,z),I(2*n*(2*n+1)));
  ta=div(scale(mul(ta,z),4),I((2*n+2)*(2*n+3)));C=add(C,tc);H=add(H,ts);A=add(A,ta);
 }
 const tail=(t,den)=>[0n,div(mul(t,z),mul(I(den),sub(U,div(z,I(den)))))[1]];
 C=add(C,tail(tc,30));H=add(H,tail(ts,30));A=mul(mul(sq(h),h),add(A,tail(ta,18)));
 return {C,S:mul(h,H),A};
}
function pointTransfer(s,q,D){
 if(D===null)return div(s.C,s.S);
 return div(add(mul(s.C,D),mul(q,s.S)),add(mul(s.S,D),s.C));
}
function averagedDerivativeBox(model,lower,upper){
 const nl=I(lower**3),nu=I(upper**3),range=[I(lower)[0],I(upper)[1]],qprime=scale(sq(range),3),
  fields=[{lo:Z,hi:Z,e:Z},{lo:null,hi:null,e:Z}];
 for(let i=model.cells.length-1;i>=0;i--){
  const {h,k}=model.cells[i];
  for(let side=0;side<2;side++){
   const f=fields[side],kv=[k[side],k[side]],ql=mul(nl,kv),qu=mul(nu,kv),sl=transferSeries(ql,h),su=transferSeries(qu,h),
    C=[sl.C[0],su.C[1]],S=[sl.S[0],su.S[1]],A=[sl.A[0],su.A[1]];
   let e;
   if(f.lo===null)e=mul(mul(qprime,kv),div(A,scale(sq(S),2)));
   else{
    const d=[f.lo[0],f.hi[1]],den=sq(add(C,mul(S,d))),fd=div(U,den),
     fq=div(add(add(mul(A,sq(d)),scale(mul(sq(S),d),2)),add(mul(C,S),h)),scale(den,2));
    e=add(mul(fd,f.e),mul(mul(qprime,kv),fq));
   }
   f.lo=pointTransfer(sl,ql,f.lo);f.hi=pointTransfer(su,qu,f.hi);f.e=e;
  }
 }
 const a=mul(model.p,model.airy),width=I(upper-lower),ell=sub(fields[0].e,[a[1],a[1]]),u=sub(fields[1].e,[a[0],a[0]]),
  low=sub(sub(fields[0].lo,mul([a[1],a[1]],I(lower))),[model.shift[1],model.shift[1]]),
  high=sub(sub(fields[1].lo,mul([a[0],a[0]],I(lower))),[model.shift[0],model.shift[0]]),
  error=mul(nu,model.primitive),
  L=sub(add(low,mul([ell[0]<0n?ell[0]:0n,ell[0]<0n?ell[0]:0n],width)),error)[0],
  H=add(add(high,mul([u[1]>0n?u[1]:0n,u[1]>0n?u[1]:0n],width)),error)[1],
  bound=abs([L,H]);
 return {lambda:[lower,upper],remainder:toFloat([L,H]),bound:toFloat([bound,bound])[1],boundQ160:[bound,bound].map(String),
 derivativeLower:toFloat(fields[0].e),derivativeUpper:toFloat(fields[1].e),spatialError:toFloat(error)[1]};
}

export function averagedRadialEnvelope(data,original,current,{start=0,stop=128,stride=1,skip=[]}={}){
 if(current.baseState!==original.stateSha256)throw Error('different actual states');
 const model=averagedRadialCells(data,original,current,{side:1,end:'.003',cells:512,subcells:16}),indices=[],boxes=[];
 for(let i=start;i<stop;i+=stride)if(!skip.includes(i)){indices.push(i);boxes.push(averagedDerivativeBox(model,1024+16*i,1040+16*i));}
 return {state:original.stateSha256,settings:{side:'north',end:'.003',coarseCells:512,subcells:16,actualCells:model.count,
 lambdaStart:1024,lambdaEnd:3072,lambdaStep:16,positiveTransferTerms:2,
 pQ160:model.p.map(String),shiftQ160:model.shift.map(String),airyQ160:model.airy.map(String),primitiveQ160:model.primitive.map(String)},indices,boxes};
}
export function averagedFiniteTail(c,lambda,boxes,previousTail){
 let ans=previousTail(c,lambda);
 if(c.side!=='north'||lambda[0]<I(1024)[1]||lambda[0]>=I(3072)[0])return ans;
 let t=previousTail(c,I(3072));if(!t)throw Error('missing entire continuation above 3072');
 let b=t[1];for(const q of boxes)if(I(q.lambda[1])[1]>=lambda[0]){const v=BigInt(q.boundQ160[1]);if(v>b)b=v;}
 return !ans||b<ans[1]?[b,b]:ans;
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const args=new Map();for(let i=2;i<process.argv.length;i+=2)args.set(process.argv[i],process.argv[i+1]);
 const options={start:Number(args.get('--start')??0),stop:Number(args.get('--stop')??128),
 stride:Number(args.get('--stride')??1),skip:(args.get('--skip')??'').split(',').filter(Boolean).map(Number)},
 read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8')),
 result=averagedRadialEnvelope(read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
 read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),
 read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'),options);
 console.log('RICCATI_RESULT '+JSON.stringify({sha256:createHash('sha256').update(JSON.stringify(result)+'\n').digest('hex'),data:result}));
}
export {averagedRadialCells,averagedDerivativeBox};
