import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {blockBound,coefficientRows} from './2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs';
import {weightedLangerPieces,weightedAiryTail} from './2026-12-07-e68bc6c3-R557-weighted-langer-continuation.mjs';
import {widerRadialTail} from './2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.mjs';
import {currentRadialParameters} from './2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs';

function splitFiniteRadial(c,Js,tail,N=16,{potentialJets=null}={}){
 const pw=(x,n,d=1)=>exp(scale(log(x),n,d)),up=x=>[x[1],x[1]],mx=(x,y)=>x[1]>=y[1]?up(x):up(y),lo=x=>[x[0],x[0]],
  choose=(n,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a;},
  edges=[0,4096,8192,12288,16384,20480,24576,28672,32768,36864,40960,49152,57344,65536,81920,98304,114688,131072,163840,196608,229376,262144,393216,524288,1048576,2097152,4194304,16777216],
  v=I(c.v),V=[v,I(9)],cs=coefficientRows(c,N),Qe=div(pw(div(I(c.qmax),I(3)),2,3),I(c.d)),beta2=pw(add(U,scale(v,1,9)),1,3);
 let fact=1n;for(let r=1;r<=N-2;r++){fact*=BigInt(r);if(r>=2)V[r]=div(scale(I('2e11'),fact),pw(I('.001'),r));}
 if(potentialJets){const fresh=potentialJets(c,N);for(let n=0;n<=N-2;n++)if(fresh[n]&&fresh[n][1]<V[n][1])V[n]=fresh[n];}
 const gridSet=new Set([0,1,2,...edges]);for(let j=3;j<=32;j++)gridSet.add(j);
 for(let p=5;2**p<edges.at(-1);p++)for(let t=1;t<=32;t++)gridSet.add(2**p+t*2**p/32);
 const grid=[...gridSet].filter(j=>j<=edges.at(-1)).sort((a,b)=>a-b),segments=edges.slice(1).map(()=>({m:Array(N+1).fill(Z),frac:Z}));
 let ix=0;
 for(let i=0;i+1<grid.length;i++){
  const l=grid[i],h=grid[i+1];while(l>=edges[ix+1])ix++;
  const lower=l<2?Z:scale(pw(I(l),2,3),2),upper=pw(div(add(scale(sq(I(h)),9),v),sq(I(c.qmin))),1,3),
   R=blockBound(c,lower,upper,tail),t=add(sq(I(h)),scale(v,1,9)),d=add(t,scale(v,1,9)),seg=segments[ix];
  let even=U;for(let n=0;n<=N;n+=2){seg.m[n]=mx(seg.m[n],mul(even,R));if(n+1<=N)seg.m[n+1]=mx(seg.m[n+1],mul(mul(even,d),R));even=mul(even,sq(t));}
  seg.frac=mx(seg.frac,mul(R,pw(add(U,t),1,3)));
 }
 const pairs=[];
 for(let a=0;a<segments.length;a++){
  let m=Array(N+1).fill(Z),frac=Z;
  for(let b=a;b<segments.length;b++){
   m=m.map((x,n)=>mx(x,segments[b].m[n]));frac=mx(frac,segments[b].frac);
   const memo=new Map(),dn=(n,k)=>{const key=n+','+k;if(memo.has(key))return memo.get(key);let z;if(n<2)z=sqrt(m[2*k+n]);else{z=dn(n-2,k+1);for(let r=0;r<=n-2;r++)z=add(z,scale(mul(I(choose(n-2,r)),mul(V[r],dn(n-2-r,k))),1,9));}memo.set(key,z);return z;};
   pairs.push({a,b:b+1,lo:edges[a],hi:edges[b+1],ds:Array.from({length:N+1},(_,n)=>dn(n,0)),frac});
  }
 }
 const out=[];
 for(const J of Js){
  const j=I(J),sixth=pw(j,1,6),f=mul(pw(j,-1,6),I(c.L)),jp=[U];for(let n=1;n<=N;n++)jp.push(mul(jp[n-1],j));
  const dp=Array(edges.length).fill(null),parent=Array(edges.length);dp[0]=Z;
  for(let b=1;b<edges.length;b++)for(const pair of pairs.filter(x=>x.b===b)){
   const els=cs.map((z,n)=>mul(sixth,z.reduce((a,c,l)=>add(a,mul(div(c,jp[n+1-l]),div(pair.ds[l],jp[l]))),Z)));
   let best=mul(sq(f),mul(beta2,pair.frac)),method=0;
   for(let n=0;n<N;n++){const e=sq(els[n]);if(e[1]<best[1]){best=e;method=n+1;}}
   const sum=add(dp[pair.a],best);if(!dp[b]||sum[1]<dp[b][1]){dp[b]=sum;parent[b]={a:pair.a,method,priceQ160:best.map(String)};}
  }
  let best=null;
  for(let b=1;b<edges.length;b++){const K=edges[b];if(K<65536)continue;
   const lambda=lo(scale(pw(I(K),2,3),2));if(mul(lambda,I(c.A))[0]<I(2)[1])throw Error('whole scaled-tail gate');const t=mul(tail(c,lambda),pw(I(K),2,3)),
    high=mul(sq(f),mul(mul(beta2,t),pw(add(U,div(add(U,scale(v,1,9)),sq(I(K)))),1,3))),
    total=mul(Qe,add(dp[b],high));
   if(!best||total[1]<best.total[1])best={b,K,total,low:dp[b],high};
  }
  const plan=[];for(let b=best.b;b>0;){const q=parent[b];plan.push({lo:edges[q.a],hi:edges[b],method:q.method});b=q.a;}plan.reverse();
  out.push({side:c.side,J,K:best.K,plan,lowUpper:toFloat(best.low)[1],highUpper:toFloat(best.high)[1],priceQ160:best.total.map(String),upper:toFloat(best.total)[1]});
 }
 return {side:c.side,blocks:grid.length-1,pairs:pairs.length,rows:out};
}

export function finiteRadialAnnuli(data,original,current){
 if(current.baseState!==original.stateSha256)throw Error('different physical states');
 const pieces=weightedLangerPieces(data,original,current,{side:1,anchor:'.0005',end:'.003',cells:1280}),
  c=currentRadialParameters[1],table=[];
 for(const lambda of [1024,1280,1536,1792,2048,2304,2560,2816,3072,3328,3584,4096,4608,5120,6144,7168,8192,10240,12288,16384,24576,32768,65536,131072,262144]){
  const r=weightedAiryTail(c,pieces,I(lambda));if(r)table.push({lambda,priceQ160:r.price.map(String)});
 }
 const tail=(c,lambda)=>{let r=widerRadialTail(c,lambda);if(c.side==='north')for(const t of table)if(I(t.lambda)[1]<=lambda[0]){const v=t.priceQ160.map(BigInt);if(!r||v[1]<r[1])r=v;}return r;},
  Js=[2**14,2**15,2**16,2**17];
 return {south:splitFiniteRadial(currentRadialParameters[0],Js,tail),north:splitFiniteRadial(currentRadialParameters[1],Js,tail)};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8')),
  data=finiteRadialAnnuli(read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
    read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),
    read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'));
 console.log(JSON.stringify({sha256:createHash('sha256').update(JSON.stringify(data)+'\n').digest('hex'),data}));
}

export {splitFiniteRadial};
