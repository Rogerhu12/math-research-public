import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {radialPrice} from './2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs';
import {priceWiderCurrentCaps} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
import {mixedCurrentCaps} from './2026-12-07-e68bc6c3-R557-mixed-actual-cap-blocks.mjs';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {currentRadialParameters} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';
import {widerRadialTail} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
const pw=(x,n,d=1)=>exp(scale(log(x),n,d)),up=x=>[x[1],x[1]],lo=x=>[x[0],x[0]];
const mx=(x,y)=>x[1]>=y[1]?up(x):up(y),mn=(x,y)=>x[1]<=y[1]?up(x):up(y);
const sum=(...xs)=>xs.reduce(add,Z);
const choose=(n,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a;};
function bell(jets,N){
 const b=Array.from({length:N+1},()=>Array.from({length:N+1},()=>Z));b[0][0]=U;
 for(let n=1;n<=N;n++)for(let k=1;k<=n;k++)
  for(let j=1;j<=n-k+1;j++)b[n][k]=add(b[n][k],mul(I(choose(n-1,j-1)),mul(jets[j],b[n-j][k-1])));
 return b;
}
function blockBound(c,lower,upper,radialTail){
 const ends=[0,16,32,64,128,256,512,1024,2048,4096,8192];let ans=Z;
 for(let i=0;i<c.bands.length;i++)if(upper[1]>=I(ends[i])[0]&&lower[0]<=I(ends[i+1])[1])ans=mx(ans,I(c.bands[i]));
 if(upper[1]>=I(8192)[0])ans=mx(ans,radialTail(c,I(8192)));
 ans=mn(ans,I(c.r));
 if(lower[0]>0n){const t=radialTail(c,lo(lower));if(t)ans=mn(ans,t);}
 return ans;
}
function moments(c,orders,N,radialTail){
 const v=I(c.v),cut=new Set([0,1,2,...orders]);for(let j=3;j<=32;j++)cut.add(j);
 for(let p=5;2**p<orders.at(-1);p++)for(let t=1;t<=32;t++)cut.add(2**p+t*2**p/32);
 const grid=[...cut].filter(j=>j<=orders.at(-1)).sort((a,b)=>a-b),prefix={};let a=Array.from({length:N+1},()=>Z);
 for(let i=0;i+1<grid.length;i++){
  const l=grid[i],h=grid[i+1],ll=l<2?Z:scale(pw(I(l),2,3),2),
   hh=pw(div(add(scale(sq(I(h)),9),v),sq(I(c.qmin))),1,3),R=blockBound(c,ll,hh,radialTail),
   t=add(sq(I(h)),scale(v,1,9)),d=add(t,scale(v,1,9));
  let even=U;for(let p=0;p<=N;p+=2){a[p]=mx(a[p],mul(even,R));if(p+1<=N)a[p+1]=mx(a[p+1],mul(mul(even,d),R));even=mul(even,sq(t));}
  if(orders.includes(h))prefix[h]=a.slice();
 }
 return {prefix,blocks:grid.length-1};
}
function coefficientRows(c,N){
 const m=I(c.m),M=I(c.M),jets=[Z,M,I(c.B),I(c.side==='south'?'7224.063':'4010.974')];
 let fact=1n;for(let j=2;j<=N;j++){fact*=BigInt(j);if(j>=3)jets[j+1]=div(scale(I('2.4'),fact),pw(I('.0049'),j));}
 const comp=bell(jets,N),ampBell=bell([Z,...jets.slice(2)],N),amp=[pw(M,1,3)];
 let falling=U;
 for(let k=1;k<=N;k++){
  falling=mul(falling,sub(scale(U,5,6),I(k-1)));
  const af=[falling[0]<0n?-falling[1]:falling[0],falling[0]<0n?-falling[0]:falling[1]];
  for(let n=k;n<=N;n++)amp[n]=add(amp[n]||Z,mul(mul(af,pw(m,1-3*k,3)),ampBell[n][k]));
 }
 const rows=[];
 for(let n=1;n<=N;n++){
  const row=Array.from({length:n+1},()=>Z);row[0]=amp[n];
  for(let l=1;l<=n;l++)for(let k=l;k<=n;k++)row[l]=add(row[l],mul(I(choose(n,k)),mul(amp[n-k],comp[k][l])));
  rows.push(row);
 }
 return rows;
}
export function priceHighDerivativeRadial(Js=[2**16,2**17,2**18,2**19,2**20],N=16,{radialTail=widerRadialTail,potentialJets=null}={}){
 if(N<4||N>32)throw Error('fixed finite derivative range');
 const edge=I('.02'),r=I('.073'),aMin=sub(I('.58'),div(mul(I('1.62'),sq(div(edge,r))),sub(U,sq(div(edge,r)))));
 if(mul(edge,aMin)[0]<=I('.005139')[1]||div(U,mul(aMin,I('.96114')))[1]>=I('2.4')[0]||mul(I('.005139'),I('.96114'))[0]<=I('.0049')[1])throw Error('true analytic inverse strip');
 const materialSlope=div(add(add(U,sq(I('.43'))),scale(mul(I('.43'),exp(I('.008'))),2)),sub(U,sq(I('.43'))));
 if(materialSlope[1]>=I('2.6')[0]||add(mul(I('2.1'),I('.001')),mul(I('2.6'),I('.0015')))[1]>=I('.008')[0])throw Error('complex potential chart');
 const eps=I('.0005'),W1=div(I(52),eps),W2=div(I(104),sq(eps)),b1=div(I(114),eps),
  pot=mul(div(sq(I('1.008')),scale(sq(I('.45')),2)),add(W2,add(div(sq(W1),I('.64')),mul(div(b1,I('.45')),W1))));
 if(pot[1]>=I('2e11')[0])throw Error('complex Liouville potential');
 const orders=[65536,81920,98304,114688,131072,163840,196608,229376,262144,393216,524288,1048576,2097152,4194304,16777216],rows=[],constants=[];
 for(const c of currentRadialParameters){
  const v=I(c.v),V=[v,I(9)],cs=coefficientRows(c,N),data=moments(c,orders,N,radialTail),
   beta2=pw(add(U,scale(v,1,9)),1,3),Qe=div(pw(div(I(c.qmax),I(3)),2,3),I(c.d)),tails={},dcols={};
  let fact=1n;for(let n=1;n<=N-2;n++){fact*=BigInt(n);if(n>=2)V[n]=div(scale(I('2e11'),fact),pw(I('.001'),n));}
  if(potentialJets){const fresh=potentialJets(c,N);for(let n=0;n<=N-2;n++)if(fresh[n]&&fresh[n][1]<V[n][1])V[n]=fresh[n];}
  for(const K of orders){
   const lam=lo(scale(pw(I(K),2,3),2));if(mul(lam,I(c.A))[0]<I(2)[1])throw Error('internal monotonicity');
   tails[K]=mul(radialTail(c,lam),pw(I(K),2,3));const memo=new Map(),mom=data.prefix[K];
   const dn=(n,k)=>{
    const key=n+','+k;if(memo.has(key))return memo.get(key);
    let ans;if(n<2)ans=sqrt(mom[2*k+n]);else{
     ans=dn(n-2,k+1);
     for(let a=0;a<=n-2;a++)ans=add(ans,scale(mul(I(choose(n-2,a)),mul(V[a],dn(n-2-a,k))),1,9));
    }memo.set(key,ans);return ans;
   };
   dcols[K]=Array.from({length:N+1},(_,n)=>dn(n,0));
  }
  for(const J of Js){
   const j=I(J),f=mul(pw(j,-1,6),I(c.L)),jp=[U];for(let p=1;p<=N;p++)jp.push(mul(jp[p-1],j));let best=null;
   for(const K of orders){
    const ds=dcols[K],els=cs.map((z,n)=>mul(pw(j,1,6),z.reduce((a,b,l)=>add(a,mul(div(b,jp[n+1-l]),div(ds[l],jp[l]))),Z))),
     ie=els.reduce((i,e,k)=>e[1]<els[i][1]?k:i,0),el=els[ie],
     high=mul(sq(f),mul(mul(beta2,tails[K]),pw(add(U,div(add(U,scale(v,1,9)),sq(I(K)))),1,3))),
     total=mul(Qe,add(sq(el),high));
    if(!best||total[1]<best.total[1])best={K,order:ie+1,total,low:sq(el),high};
   }
   rows.push({side:c.side,J,K:best.K,derivativeOrder:best.order,lowUpper:toFloat(best.low)[1],highUpper:toFloat(best.high)[1],priceQ160:best.total.map(String),upper:toFloat(best.total)[1]});
  }
  constants.push({side:c.side,blocks:data.blocks,derivativeOrderMax:N,inverseStrip:'.0049',inverseDerivative:'2.4',potentialStrip:'.001',potentialBound:'2e11',potentialGuardUpper:toFloat(pot)[1]});
 }
 return {status:'Same actual R556 field: complete radial remainder with arbitrary finite derivative leakage and all Sturm modes',constants,rows};
}

export function highDerivativeCompleteCaps(whole,turns,{Js=[2**16,2**17,2**18,2**19,2**20],H=2**50,N=16,radialTail=widerRadialTail,potentialJets=null}={}){
 const all=[...new Set([...Js,H])],oldRadial=radialPrice(all,currentRadialParameters,widerRadialTail),
  higherRadial=priceHighDerivativeRadial(all,N,{radialTail,potentialJets}),oldWhole=priceWiderCurrentCaps(whole,turns,{Js:all}),
  oldMixed=mixedCurrentCaps(whole,turns,{H,Ls:Js}),get=(a,s,j)=>a.find(x=>x.side===s&&x.J===j),
  exact=s=>s.map(BigInt),rows=[],mixedRows=[];
 const chosen=(s,j)=>mn(exact(get(oldRadial.rows,s,j).priceQ160),exact(get(higherRadial.rows,s,j).priceQ160));
 for(const r of oldWhole.rows){
  const old=exact(get(oldRadial.rows,r.side,r.J).priceQ160),best=chosen(r.side,r.J),
   nonradial=BigInt(r.completeQ160[1])-old[1];
  if(nonradial<0n)throw Error('correlated additive certificate');
  const upper=nonradial+best[1],source=get(higherRadial.rows,r.side,r.J);
  rows.push({side:r.side,J:r.J,radialFrom:best[1]<old[1]?'new finite derivatives':'previous sharper column',K:source.K,derivativeOrder:source.derivativeOrder,radialUpper:toFloat(best)[1],completeQ160Upper:String(upper),completeUpper:toFloat([upper,upper])[1]});
 }
 for(const r of oldMixed.rows){
  const old=sqrt(mul(exact(get(oldRadial.rows,r.side,H).priceQ160),exact(get(oldRadial.rows,r.side,r.L).priceQ160))),
   best=sqrt(mul(chosen(r.side,H),chosen(r.side,r.L))),nonradial=BigInt(r.completeQ160[1])-old[1];
  if(nonradial<0n)throw Error('correlated mixed additive certificate');
  const upper=nonradial+best[1];
  mixedRows.push({side:r.side,H,L:r.L,radialUpper:toFloat(best)[1],completeQ160Upper:String(upper),completeUpper:toFloat([upper,upper])[1]});
 }
 return {status:'Complete same-P3 raw/designed cap blocks, both directions, all internal Sturm and Fourier orders',state:whole.state,higherRadial,rows,mixedRows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8')),
  out=JSON.stringify(highDerivativeCompleteCaps(read('./2026-12-07-e68bc6c3-R557-nonlinear-whole-first-receipt.json'),read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json')))+'\n';
 console.log(JSON.stringify({sha256:createHash('sha256').update(out).digest('hex'),data:JSON.parse(out)}));
}

export {blockBound,coefficientRows};
