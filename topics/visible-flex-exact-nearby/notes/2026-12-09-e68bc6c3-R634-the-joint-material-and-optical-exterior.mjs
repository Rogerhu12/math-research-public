// Every supplied stem is a complete physical pair. Intermediate angular orders are unrestricted.
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {materialLaunch,rayPair} from './2026-12-09-e68bc6c3-R634-material-cap-reactions.mjs';
import {capRectangle,capLift,capData} from './2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs';
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const {I,U,Z,ONE,fd,rat,add,sub,mul,div,scale,sq,sqrt,exp,toFloat}=A;
const sum=(...v)=>v.map(I).reduce(add),prod=(...v)=>v.map(I).reduce(mul);
const min=(x,y)=>x[1]<y[1]?x:y,max=(x,y)=>x[1]>y[1]?x:y,up=x=>toFloat(I(x))[1];
const topic=new URL('./',import.meta.url);
function pinned(name,sha){
 const file=readFileSync(new URL(name,topic)),hash=createHash('sha1').update('blob '+file.length+'\0').update(file).digest('hex');
 if(hash!==sha)throw Error('changed physical kernel '+name);return file.toString();
}
function checked(path,sha){const b=readFileSync(path);if(createHash('sha256').update(b).digest('hex')!==sha)throw Error('previous full physical artifact hash');return JSON.parse(b);}
const old=pinned('2026-12-09-e68bc6c3-R634-simultaneous-physical-signed-block.mjs','23e7ee88516f4e1acd95faa61594a511e7368a61');
const physicalSource=pinned('2026-12-09-e68bc6c3-R634-material-cap-reactions.mjs','a38eeb46ab96d55f05f6cc90edbdcd450a8ecbf1');
const full=pinned('2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.mjs','99a49203f6ebc9a0bc460a2394529041ace85dcc');
const core=full.slice(full.indexOf('function piece('),full.indexOf('const inputs='));
const graph=Function('A160','capRectangle','pinned',core+"return {original,body,rectangle};")(A,capRectangle,pinned);
const {original,body,rectangle}=graph;
const at=body.indexOf(' const frac=starts.map');
const baseline=Function('ALG','m','rectangle','step','save',original.names+original.bounds+
 body.slice(0,at)+'return c;} return evaluate;')(A,original.middle,rectangle,1024,()=>{})(75000,10500,[28,34],[850,135,65],48,I('1.079e13'));
const enames=['I','U','Z','scale','sq','sqrt','sum','sub','prod','min','div','exp','mul'];
const customizedOptions=old.slice(old.indexOf('const X=prod('),old.indexOf('const capSquares=')).replace('...(options[j]??(j>=35000&&j<=45056?[1000]:[]))','...(j>=35000&&j<=120000?Array.from({length:22},(_,i)=>(i+1)*750):[])');
const pointEdges=Function(...enames,customizedOptions+
 '\nreturn edges;')(I,U,Z,scale,sq,sqrt,sum,sub,prod,min,div,exp,mul);
const esc=new Map();
function edges(j){
 if(esc.has(j))return esc.get(j);
 let z=pointEdges(j);const b=Math.floor(j/1024)*1024;
 if(j>30000&&j<120000){
  // An edge for any lower threshold applies on this actual subset.
  z=z.map((v,i)=>min(v,pointEdges(b)[i]));
 }
 esc.set(j,z);return z;
}
pinned('2026-12-09-e68bc6c3-R634-common-sturm-finite-band.mjs','60a33876144be30a3856d60cca05513b8d8937b4');
const prior=checked(process.argv[2]+'/two-complete-cap-price-tables.json','e1bd42aa577d9db22ac6a91e43db2d8a497f8c9e609dc254ba3dacf1102b3829');
const trueReactions=checked(process.argv[2]+'/actual-three-cap-reactions.json','b1111559f7508677507875e3f8cbe66f09accfa8c1424fca07e2e161db981f77');
if(prior.single.length!==46||trueReactions.rectangles.length!==64)throw Error('incomplete physical inputs');
const capRows=[0,1].map(s=>prior.single.filter(b=>b.side===['south','north'][s]).sort((a,b)=>a.h-b.h));
function atCut(side,cut){return capRows[side].filter(r=>r.h<=cut).at(-1);}
const caps=new Map(),legs=new Map(),rates=new Map();
const capPref=A.exp(scale(A.log(I('1.5')),2,3));
function separated(side,J,m,M){
 const leg=j=>{const k=side+'/'+j;if(!legs.has(k))legs.set(k,capLift(side,j));return legs.get(k);};
 const q=capData(side),h=leg(J),l=leg(m),c=m?l.c:max(l.c,leg(1).c);
 const g=J-M;if(!rates.has(g))rates.set(g,exp(prod('-.00075',g)));
 return prod(sqrt(prod(2,J,Math.max(1,M))),capPref,sum(prod(q.MU,h.c,c),prod(36000,sq(q.me),h.r,l.r)),rates.get(g));
}
function arm(side,J,K,lo,hi){
 const key=[side,J,K,lo,hi].join('/');if(caps.has(key))return caps.get(key);
 const larger=Math.max(J,lo),smaller=Math.min(J,lo);
 const a=atCut(side,larger),b=atCut(side,smaller);
 let bound=b?b.totalQ160.map(BigInt):null;
 if(a&&b){
  const g=atCut(side,Math.floor(Math.sqrt(larger*smaller)));
  // This lower integer cutoff is safe even at a binary64 square-root tie.
  const t=g&&BigInt(g.h)**2n<=BigInt(larger)*BigInt(smaller)?g:b;
  let radial=sqrt(prod(a.parts[3],b.parts[3]));
  // Both ends of each physical Sturm product retain the identical latent frequency.
  // Independent rigorous same-spectrum cuts; their constants only price slot 3.
  if(side===1&&lo>=1&&hi!==null){
   for(const [H,L,r] of [[60000,36000,'.161765'],[64000,36000,'.026907'],[64000,40000,'.221695'],[65536,45000,'1.218333']])
    if(J>=H&&hi<=L)radial=min(radial,I(r));
  }
  const both=sum(sqrt(prod(a.parts[0],b.parts[0])),t.parts[1],b.parts[2],radial,t.parts[4]);
  bound=min(bound,both);
 }
 if(hi!==null&&hi<J){const w=separated(side,J,lo,hi);bound=bound?min(bound,w):w;}
 if(K!==null&&lo>K){const w=separated(side,lo,J,K);bound=bound?min(bound,w):w;}
 caps.set(key,bound);return bound;
}
const native=physicalSource.slice(physicalSource.indexOf('function capState('),physicalSource.indexOf('function main('));
const {capState,single}=Function('I','Z','sum','prod','rayPair','materialLaunch','min','scale','oldWave',native+
 '\nreturn {capState,single};')(I,Z,sum,prod,rayPair,materialLaunch,min,scale,(a,b)=>sum(6000,scale(original.middle.repeat(a,b),3)));
const cn=new Map(),sn=new Map(),dn=new Map();
function localBands(J,K){
 const key=J+'/'+K;if(cn.has(key))return cn.get(key);
 const x=[0,1].map(s=>capState(s,J,K,arm));cn.set(key,x);return x;
}
function finiteOne(side,J,K,V,T){
 const key=[side,J,K,V,T].join('/');if(sn.has(key))return sn.get(key);
 const p=localBands(J,K)[side],ref=materialLaunch(1-side,V,T,true);
 const v=single(side,J,K,V,T,arm,edges,p,ref).value;sn.set(key,v);return v;
}
// A full cap on an arbitrary exterior has a weak physical launch bounded using
// only the lower order on its entire last shell. Both signs and the mean are present.
const weakMemo=new Map();
function highOne(side,J,V,T,oppositeRef){
 if(J<64000)throw Error('last cap input below verified exterior');
 const key=[side,J,V,T,oppositeRef].join('/');if(weakMemo.has(key))return weakMemo.get(key);
 const low=[0,1,8,256,1024,...Array.from({length:96},(_,i)=>(i+1)*1024),131072,196608,262144,524288,
   786432,1048576,2097152,4194304,J,Math.max(J,131072)*2];
 const bins=[...new Set(low)].sort((a,b)=>a-b);
 const wave=(p,q)=>sum(6000,scale(original.middle.repeat(p,q),3));
 const ref=oppositeRef?materialLaunch(1-side,V,T,true):null;
 const dp=[Z];
 for(let b=1;b<=bins.length;b++){
  const h=b===bins.length?null:bins[b]-1;let best=null;
  for(let a=0;a<b;a++){
   if(!dp[a])continue;const l=bins[a],c=arm(side,J,null,l,h);if(!c)continue;
   // The weak price of an impulse is independent of its upper angular edge.
   const wp=materialLaunch(side,l,l)[1];let unit=wp;
   if(oppositeRef){const wr=prod(scale(I('.3951'),1),div(U,sqrt(I(3))),wp,ref[0]);
    const opt=sum(scale(prod('.817',wave(edges(l),edges(V))),l<1024?100:1,Math.max(1,l)),l<=T&&(h===null||h>=V)?'1.155':0);
    unit=min(wr,opt);}
   const val=sum(dp[a],prod(unit,c));best=best?min(best,val):val;
  }
  dp.push(best);
 }
 if(!dp.at(-1))throw Error('uncovered infinite pressure output');
 weakMemo.set(key,dp.at(-1));return dp.at(-1);
}
const trueMatch=new Map(trueReactions.rectangles.map(r=>[[...r.northBand,...r.southBand].join('/'),r]));
function pair(J,K,V,T,referenceTop=null){ // north, south: exactly one of these is a new bounded group
 const key=[J,K,V,T,referenceTop].join('/');if(dn.has(key))return dn.get(key);
 if(K===null&&T===null)throw Error('one finite band required');
 const nc=K===null?null:localBands(J,K)[1],sc=T===null?null:localBands(V,T)[0];
 let n,s,d;
 if(K!==null&&T!==null){
  n=finiteOne(1,J,K,V,T);s=finiteOne(0,V,T,J,K);d=rayPair(nc.state,sc.state);
  const prev=trueMatch.get([J,K,V,T].join('/'));
  if(prev){n=min(n,prev.northHybrid.map(BigInt));s=min(s,prev.southHybrid.map(BigInt));d=min(d,prev.double.map(BigInt));}
 }else{
  // Here the exterior has no upper cutoff. Use a separate *finite reference*
  // exterior chunk for the low cap, or its original full optical single bound.
  const highNorth=K===null,side=highNorth?1:0,L=highNorth?J:V;
  const j=highNorth?V:J,k=highNorth?T:K,lc=highNorth?sc:nc;
  function opticalLow(){
   const bs=lc.bins,dp=[Z],wave=(a,b)=>sum(6000,scale(original.middle.repeat(a,b),3));
   for(let b=1;b<bs.length;b++){let v=null;for(let a=0;a<b;a++){
    if(!dp[a])continue;const l=bs[a],h=bs[b]-1,c=arm(1-side,j,k,l,h);if(!c)continue;
    const opt=sum(h>=L?'1.155':0,scale(prod('.817',wave(edges(l),edges(L))),l<1024?100:1,Math.max(1,l)));
    const q=sum(dp[a],prod(c,opt));v=v?min(q,v):q;
   }dp.push(v);}
   // The cap output includes all frequencies beyond the last node. Price this
   // tail as one optical wave, using its separated graph rectangle directly.
   const m=bs.at(-1),ct=separated(1-side,m,j,k);
   const opt=sum('1.155',scale(prod('.817',wave(edges(m),edges(L))),1,m));
   return sum(dp.at(-1),prod(opt,ct));
  }
  const a=highOne(side,L,j,k,true),b=referenceTop===null?opticalLow():min(opticalLow(),finiteOne(1-side,j,k,L,referenceTop));
  n=highNorth?a:b;s=highNorth?b:a;
  d=prod(div(I('.3951'),sqrt(I(3))),lc.state[0],highOne(side,L,j,k,false));
 }
 const ee=original.middle.repeat(edges(J),edges(V)),v=sum(ee,n,s,d);
 dn.set(key,v);return v;
}

// A finite group of high reference frequencies is a subset of the unrestricted
// pressure input in highOne, but its opposite-line reference height has a finite top.
function retainedArm(J,K,L,H,highNorth){
 const run=(l,h)=>highNorth?pair(l,null,J,K,h):pair(J,K,l,null,h);
 const direct=run(L,H),global=run(L,null);
 const cuts=[L,...[90000,131072,196608,262144,524288,1048576,2097152,4194304,2**24].filter(n=>L<n&&n<=H),H+1];
 const groups=cuts.map(()=>null);groups[0]=Z;
 for(let b=1;b<cuts.length;b++){
  let best=null;for(let a=0;a<b;a++){
   if(!groups[a])continue;const l=cuts[a],h=cuts[b]-1;
   const p=l>=2**24&&K<90000 ? I('2126.00000001') : run(l,h);
   const x=sum(groups[a],sq(p));best=best?min(best,x):x;
  }groups[b]=best;
 }
 return min(min(global,direct),sqrt(groups.at(-1)));
}
const eps=I('1e-8'), oldBounds=[[11410.311,5468.807,822.643],[2607.893,1204.253,231.390],[388.839,210.971,62.203]];
function previous(i,j){
 if(i<3&&j<3)return I(oldBounds[i][j].toFixed(3));
 const high=Math.max(i,j),low=Math.min(i,j),starts=[68500,75000,2**19,2**28,2**34,2**48];
 if(high!==low&&starts[low+1]<=starts[high]/64)return eps;
 const a=i<3?0:i-2,b=j<3?0:j-2;return sum(baseline[a][b],'34.2');
}
const lowEnds=[68500,75000,2**19,2**28,2**34,2**48];
function workingPrices(start,extraThreshold){
 const lo=[start,...lowEnds];const th=[extraThreshold,6300,850,425,100,45];
 const A0=start,A1=68499;
 const prices=th.map((t,i)=>th.map((u,j)=>{
  if(i>0&&j>0){
   const old=previous(i-1,j-1);
   if(i>3||j>3)return old;
   const l=lo[i],h=lo[i+1]-1,m=lo[j],n=lo[j+1]-1;
   if(i===1&&j===1)return min(old,pair(l,h,m,n));
   if(i===1&&j<=3)return min(old,retainedArm(l,h,m,n,false));
   if(j===1&&i<=3)return min(old,retainedArm(m,n,l,h,true));
   return old;
  }
  if(A0>A1)return Z;
  if(i===0&&j===0)return pair(A0,A1,A0,A1);
  const w=Math.max(i,j);if(w>=4)return eps;
  if(w===1)return i===0?pair(A0,A1,lo[w],lo[w+1]-1):pair(lo[w],lo[w+1]-1,A0,A1);
  return retainedArm(A0,A1,lo[w],lo[w+1]-1,i>0);
 }));
 return {lo,th,prices};
}
const signedLo=(j,t)=>{
 const arg=scale(I('3.141592'),t,j);
 const x2=sq(arg),x3=mul(arg,x2),x5=mul(x3,x2),x7=mul(x5,x2);
 return sub(scale(sum(arg,scale(x3,-1,6),scale(x5,1,120),scale(x7,-1,5040)),2*j),eps);
};
const far=2n**48n,sep=div(U,sum(prod(6,sqrt(I(3)),150000000),'846.5'));
const dstar=sub(scale(sub(prod(far-150000000n,sub(sep,div(I('65.708'),I(far)))),I('.708')),4),eps);
function certify(t,weak,relative){
 const {lo,th,prices}=t,w=th.map((v,i)=>div(U,sqrt(signedLo(lo[i],v))));if(lo[0]===lo[1])w[0]=Z;const n=w.length;
 const form=w.map((wi,i)=>w.map((wj,j)=>sub(i===j?U:Z,
  prod(wi,wj,sum(scale(add(prices[i][j],prices[j][i]),1,2),i===j&&i<4?2126:0)))));
 for(let i=0;i<n;i++){
  const arm=i<n-1?prod(w[i],eps):sum(prod(w[i],scale(add(baseline[3][2],baseline[2][3]),1,2)),div(I('34.2'),sqrt(dstar)),eps);
  form[i].push(scale(arm,-1));}
 form.push([...form.map(r=>r[n]),sub(I('.57145549'),sum(baseline[3][3],eps))]);
 function pivots(shifts){
  const m=form.map((row,i)=>row.map((x,j)=>i===j?sub(x,shifts[i]):x)),out=[];
  for(let i=0;i<m.length;i++){
   out.push(toFloat(m[i][i])[0]);if(m[i][i][0]<=0n)return null;
   for(let j=i+1;j<m.length;j++){
    const f=div(m[j][i],m[i][i]);
    for(let k=i+1;k<m.length;k++)m[j][k]=sub(m[j][k],mul(f,m[i][k]));
   }
  }return out;
 }
 const x=pivots([...w.map(a=>prod(weak,sq(a))),I(weak)]),y=pivots(form.map(()=>I(relative)));
 return x&&y?{x,y}:null;
}
function enumerate(cuts,th){
 const out=Array.from({length:cuts[0]},(_,i)=>i);
 for(let k=0;k<th.length;k++){let l=BigInt(cuts[k]),end=BigInt(cuts[k+1]),b=1n;while(b<=l)b*=2n;
  while(l<end){const h=b<end?b:end;original.middle.enumerateDyadic(l,h,th[k],j=>out.push(Number(j)));l=h;b*=2n;}}
 out.sort((a,b)=>a-b);if(out.some((j,i)=>i&&j<=out[i-1]))throw Error('overlap');return out;
}
const csv=x=>x.join('\n')+'\n';
const previousList=enumerate(lowEnds,[6300,850,425,100,45]),firstList=enumerate([75000,2**28,2**34,2**48],[850,135,65]);
if(previousList.length!==79936||firstList.length!==91313)throw Error('original signed physical system');
const previousSet=new Set(previousList),dest=process.argv[3],receipts=[];
const raw=workingPrices(64000,1);
const alpha=div(sum(-1114,prod(3,sqrt(I(3)))),I(1693));
const originalBounds=[
 {name:'strong',weak:'.070',relative:'.005',th:[7047,6299,850,425,100,45],count:76393,positive:7466},
 {name:'smaller',weak:'.020',relative:'.001',th:[6888,6298,850,425,100,45],count:76371,positive:7477}
];
function sign(j){
 const z=sum(prod(j,alpha),rat(1n,2n)),a=fd(z[0],ONE),b=fd(z[1],ONE);
 if(a!==b)throw Error('ambiguous row sign');return a%2n===0n?1:-1;
}
for(const plan of originalBounds){
 const input={...raw,th:plan.th},pivots=certify(input,plan.weak,plan.relative);
 if(!pivots)throw Error('full seven-group contraction failed');
 const list=enumerate(raw.lo,plan.th),keep=new Set(list);
 if(list.length!==plan.count||list[0]!==0||list.some(j=>!previousSet.has(j)))throw Error('finite partition');
 const removed=firstList.filter(j=>!keep.has(j)).map(j=>[j,sign(j)]);
 const positive=removed.filter(row=>row[1]===1).length,negative=removed.length-positive;
 if(positive!==plan.positive||list.length+removed.length!==91313)throw Error('signed complement check');
 const shellCounts=plan.th.map((t,i)=>removed.filter(row=>raw.lo[i]<=row[0]&&row[0]<raw.lo[i+1]).length);
 writeFileSync(dest+'/'+plan.name+'-retained-optical-traces.txt',csv(list));
 writeFileSync(dest+'/'+plan.name+'-removed-signed-optical-traces.txt',csv(removed.map(row=>row.join(' '))));
 const delta=plan.th.map((t,i)=>toFloat(signedLo(raw.lo[i],t))[0]);
 const receipt={...plan,remainingWithControls:list.length+3,positive,negative,shellCounts,delta,pivots};
 receipts.push(receipt);console.log('R634_JOINT_MATERIAL_EXTERIOR',JSON.stringify(receipt));
}
const priceBounds=raw.prices.map(row=>row.map(up));
console.log('R634_JOINT_MATERIAL_RECTA',JSON.stringify(priceBounds));
writeFileSync(dest+'/full-joint-material-exterior.json',JSON.stringify({cuts:raw.lo,priceBounds,receipts})+'\n');
