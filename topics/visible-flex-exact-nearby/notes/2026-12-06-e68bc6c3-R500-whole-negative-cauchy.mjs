import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
import {ONE,I,Z,abs,add,sub,neg,mul,div,scale,sq,sqrt,exp,min,max,hull} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric,MetricSplit} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';

export function priceTwoTurningHalves(data,rootReceipt,inspect=null){
 const M=directedR487Metric(data,{eta:rootReceipt.eta,lambda:rootReceipt.lambdaMetric,order:4}),at=x=>[x,x];
 const L=BigInt(rootReceipt.roots[0].lowerQ160)-M.southJoin[1],R=BigInt(rootReceipt.roots[1].upperQ160)-M.southJoin[0],cuts=[];
 for(const ch of M.charts){
   if(ch.pieces[1].r[1]>=L||ch.pieces.at(-2).l[0]<=R||ch.br[0]<I('.12')[1]||abs(ch.B[2])>I('.001')[0])throw Error('unsupported cap or bump');
   for(const z of ch.pieces.filter(z=>z.kind==='blend'&&z.i>0&&z.i<ch.n)){
     if(sub(z.r,z.l)[0]<I('.00085')[1])throw Error('short blend');
     const t=[z.l[0],z.r[1]];
     for(const p of [ch.polys[z.i-1],ch.polys[z.i]]){
       const x=div(sub(t,p.t),p.h),[a,b,c,d]=p.c;
       if(abs(add(a,mul(x,add(b,mul(x,add(c,mul(x,d)))))))>=ONE||abs(div(add(b,mul(x,add(scale(c,2),mul(x,scale(d,3))))),p.h))>=8n*ONE||abs(div(add(scale(c,2),mul(x,scale(d,6))),sq(p.h)))>=100n*ONE)throw Error('blend tracers');
     }
   }
   for(const p of ch.polys)if(p.c.some(a=>abs(a)>ONE)||p.h[0]<I('.016')[1])throw Error('pure cubic guard');
 }
 const pad=I('.0001')[0],l0=L+pad,r0=R-pad,t=I('.82')[0],s0={lo:l0,hi:t,sg:-1},n0={lo:t,hi:r0,sg:1},stats=[s0,n0]; for(const s of stats)Object.assign(s,{tv:0n,ks:0n,ki:0n,kmin:20n*ONE,leaves:0});
 for(let j=0;j<=512;j++)cuts.push(l0+(r0-l0)*BigInt(j)/512n);cuts.push(t);
 for(const c of M.cuts)for(const x of c)if(l0<x&&x<r0)cuts.push(x);const pts=[...new Set(cuts)].sort((a,b)=>a<b?-1:1);let deepest=0;
 function check(l,r,depth){let m;try{m=M.model(at(l),at(r));}catch(e){if(!(e instanceof MetricSplit)&&!String(e).includes('exp range')&&!String(e).includes('divisor'))throw e;}
  function split(){const x=(l+r)>>1n;if(!(l<x&&x<r)||depth>55)throw Error('type/switch bound');check(l,x,depth+1);check(x,r,depth+1);}
  if(!m)return split();const e=abs(m.kRemainder),m0=neg(m.k[0]);let spread=e;for(const x of m.k.slice(1))spread+=abs(x);const klo=m0[0]-spread,khi=m0[1]+spread;if(klo<=0n)return split();
  const kder=div(m.range.k[1],m.h),guard=I('1e-7')[1],len=r-l,which=r<=t?s0:n0;const bad=which===s0?max(0n,kder[1]+guard):max(0n,-kder[0]+guard);
  const tCost=div(mul(at(len),at(bad)),at(klo))[1];if(tCost>I('.025')[1]&&len>I('2e-8')[1])return split();
  if(inspect)inspect({l,r,kappa:[klo,khi],kPrime:[kder[0]-guard,kder[1]+guard],south:which===s0});
  which.tv+=tCost;which.ks+=mul(at(len),sqrt(at(khi)))[1];which.ki+=div(at(len),sqrt(at(klo)))[1];which.kmin=min(which.kmin,klo);which.leaves++;deepest=Math.max(deepest,depth);
 }
 for(let i=1;i<pts.length;i++)check(pts[i-1],pts[i],0);
 const turnSlabs=[[L-1n,l0+1n],[r0-1n,R+1n]],turn=[];
 for(let i=0;i<2;i++){const [l,r]=turnSlabs[i],m=M.model(at(l),at(r)),kder=div(m.range.k[1],m.h),guard=I('1e-7')[1],lo=i?kder[0]-guard:-kder[1]-guard,hi=i?kder[1]+guard:-kder[0]+guard;if(lo<=0n)throw Error('bad true turning slope');const w=r-l;
  const cost=scale(sqrt(div(at(w),at(lo))),2)[1],act=mul(at(w),sqrt(mul(at(w),at(hi))))[1];stats[i].ks+=act;stats[i].ki+=cost;turn.push({derivativeLowerQ160:String(lo),derivativeUpperQ160:String(hi)});
 }
 const m1=M.evaluate(at(t),I('.00001'),at(t)),kMid=neg(add(m1.k[0],[-abs(m1.kError),abs(m1.kError)]));return{state:rootReceipt.stateSha256,switchRelativeTimeQ160:String(t),kappaAtSwitch:kMid.map(String),pad:'.0001',flatSecondDerivativeAllowance:'1e-7',turn,rows:stats.map(s=>({leaves:s.leaves,oneSidedLogVariationQ160:String(s.tv),integralSqrtQ160:String(s.ks),integralReciprocalSqrtQ160:String(s.ki),display:[s.tv,s.ks,s.ki].map(x=>Number(x)/Number(ONE))})),depth:deepest};}

export function checkExtendedRootSlopes(data,rootReceipt){
 const M=directedR487Metric(data,{eta:rootReceipt.eta,lambda:rootReceipt.lambdaMetric,order:3});
 return rootReceipt.roots.map((root,side)=>{
  const rootBox=sub([BigInt(root.lowerQ160),BigInt(root.upperQ160)],M.southJoin),cut=I('.00010000001');
  const lo=side?sub(rootBox,cut)[0]:rootBox[0],hi=side?rootBox[1]:add(rootBox,cut)[1];
  const model=M.model([lo,lo],[hi,hi]),prime=div(model.range.k[1],model.h),guard=I('1e-7')[1];
  return side?[prime[0]-guard,prime[1]+guard]:[-prime[1]-guard,-prime[0]+guard];
 });
}

export function scalarCost(r){
 const S=r.rows[0],N=r.rows[1],q=x=>[BigInt(x),BigInt(x)],pt=n=>I(n),uS=I('.04466829380807395'),uN=I('.3895506599545689'),u=I('.39'),wc=I('.9987'),w=I('1.722'),b=I('.3882'),Wlo=I('.6315'),W=I('7.001'),F=I('.000000001885'),P0=I('2.105'),t=I('1.56'),mu=I('.65'),Q=I(1);
 const g1=div(scale(P0,2),mul(wc,b)), major=add(add(mul(u,t),mul(g1,sub(uN,uS))),mul(div(W,mul(sq(wc),sq(b))),div(sub(sq(uN),sq(uS)),I(2))));
 const fMaj=mul(mul(t,F),add(add(div(mul(g1,sq(w)),Wlo),div(u,sq(b))),div(mul(P0,w),mul(b,Wlo))));
 const gm=add(major,fMaj),sqmu=sqrt(mu),sqb=sqrt(b),xs=[Wlo,W].map(x=>mul(sqrt(sqrt(x)),sqrt(x))),Cm=xs.map(x=>div(add(div(I(2),mul(x,sqmu)),mul(x,sqmu)),sqb)).reduce(hull),Cf=div(mul(I(3),sq(w)),mul(mul(mul(Wlo,sqb),xs[0]),sqmu)),Dr=div(mul(mul(mul(sqmu,w),sqrt(sqrt(W))),I('1.141')),sqb);
 const total=(qS,qN)=>add(q(qS),q(qN)),act=total(S.integralSqrtQ160,N.integralSqrtQ160),inv=total(S.integralReciprocalSqrtQ160,N.integralReciprocalSqrtQ160),tv=total(S.oneSidedLogVariationQ160,N.oneSidedLogVariationQ160);
 const logE=add(add(gm,tv),add(mul(Cm,act),add(mul(Dr,t),mul(mul(Cf,F),inv))));const G=exp(div(logE,I(2)));
 const kl=r.kappaAtSwitch.map(BigInt),SReci=q(S.integralReciprocalSqrtQ160),SA=q(S.integralSqrtQ160),NReci=q(N.integralReciprocalSqrtQ160),rho=I('.781'),aS=div(I('7.525'),mul(Wlo,sqrt(Wlo))),dS=div(I(1),mul(mul(sq(wc),b),sqrt(Wlo))),aI=div(mul(W,sqrt(W)),b),c=div(I('1.141'),b),h=add(u,mul(u,div(I('8.152'),b))),eH=mul(F,add(div(mul(g1,sq(w)),Wlo),div(mul(P0,w),mul(b,Wlo))));
 const H=add(h,eH),cnorm=sqrt(hull(dS,mu)),lift=add(mul(rho,cnorm),mul(sqrt(aS),add(mul(add(H,c),SReci),mul(g1,SA))));
 const mid=sqrt(kl),inV=add(mul(mid,lift),sqrt(aS)),inY=mul(mid,cnorm),inF=add(mul(mid,SReci),rho),pos=add(div(I(1),mul(sqmu,mid)),add(mul(sqrt(aI),rho),mul(div(Dr,sqmu),NReci)));
 const force=div(mul(sq(w),F),mul(sqb,xs[0])),display=Object.fromEntries(Object.entries({gm,Cm,Dr,act,inv,tv,logE,G,kl,lift,inV,inY,inF,pos,force,assembled:mul(mul(inF,G),force)}).map(([k,a])=>[k,Number(a[1])/Number(ONE)]));return {display,dyadic:Object.fromEntries(Object.entries({gm,Cm,Dr,logE,G,lift,inV,inY,inF,pos,force}).map(([k,a])=>[k,a[1].toString()]))};
}

if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const read=name=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+name,import.meta.url),'utf8'));
 const proof=priceTwoTurningHalves(read('amplitude-frozen-conformal-metric-data.json'),read('R487-final-physical-turning-circles-receipt.json'));
 console.log(JSON.stringify({proof,cost:scalarCost(proof)},null,2));
}
