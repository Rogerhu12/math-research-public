import {U,min,max,pt,rat,plus,minus,mul,div,root,sq,one,trigPoint} from './r939_enclose_the_entire_moving_enlarged_spindle_caps_including_both_true_hard_collars_at_every_real_time.mjs';
const capSchedules=[[1290,710,840,1000,1767,1796],[1140,870,830,1000,1770,1796],[1150,790,880,1000,1760,1796],[1050,880,820,1000,1770,1796],[1260,650,900,1000,1753,1796],[1000,760,870,1000,1753,1796],[950,650,900,1000,1740,1796]];
const r=rat(36,100),clear=rat(735,100000);
const angles=160,ntime=128,trigCache=new Map();
function cached(x,cosine){
  const cache=String(x)+String(cosine);
  let y=trigCache.get(cache);if(y===undefined){y=trigPoint(x,cosine);trigCache.set(cache,y)}
  return y
}
function cosine(x){if(x[0]<0n||x[1]>2n*U)throw Error('cos');return [cached(x[1],true)[0],cached(x[0],true)[1]]}
function sine(x){if(x[0]<0n||x[1]>3n*U/2n)throw Error('sin');return [cached(x[0],false)[0],cached(x[1],false)[1]]}
function atTime(t,spec,angular){
  const [S,alpha,h0,h1,H0,H1]=spec,h=plus(h0,mul(t,minus(h1,h0))),b=mul(S,h),H=plus(H0,mul(t,minus(H1,H0))),gap=minus(H,b);
  if(gap[0]<=0n)throw Error('The full-cap maximum uses H>b');
  let m=2n*U;
  for(const [psi,cv] of angular){
    const dd=root(minus(one,mul(sq(h),minus(one,sq(cv)))));
    const dh=minus(mul(b,cv),mul(r,dd));
    if(dh[0]<=0n)throw Error('positive center cap');
    m=min(m,mul(dh,cosine(div(psi,h)))[0]);
  }
  const z=pt(plus(gap,minus(pt(m),clear))[0]),w=minus(z,gap);
  const d=e=>root(minus(one,sq(mul(h,sine(e)))));
  const D=e=>minus(mul(b,cosine(e)),mul(r,d(e)));
  let lo=0n,hi=rat(137,100)[1];if(D(pt(hi))[1]>w[0] || w[0]<=0n)throw Error('root is not on positive side');
  for(let j=0;j<39;j++){let m=(lo+hi)/2n;if(D(pt(m))[1]<=w[0])hi=m;else lo=m}
  const eta=pt(hi),s=sine(eta),c=cosine(eta);
  const sin2=mul(rat(2),mul(s,c)),G=minus(div(eta,rat(2)),div(sin2,rat(4)));
  const ell=minus(eta,mul(div(sq(h),rat(2)),G));
  const A=minus(mul(S,ell),mul(mul(r,h),s));
  const rad=plus(r,root(plus(sq(A),sq(z))));
  if(rad[1]>=H[0])throw Error('Expanded cap endpoint may exceed the polar radius');
  const size=H[1];
  const lower=plus(z,mul(mul(r,d(eta)),div(w,minus(b,r))));
  const normal=div(mul(b,c),d(eta));
  if(lower[0]<=rat(123,100)[1] || normal[0]<=rat(66,100)[1] || minus(mul(S,d(eta)),mul(r,h))[0]<=0n)throw Error('cap fails its curvature reach');
  return [size,lower[0],hi,normal[0]];
}
function verify(c){
  const spec=c.map(x=>rat(x,1000)),alpha=spec[1],ct=cosine(alpha),grid=[];
  for(let i=0;i<angles;i++){
    const psi=mul(alpha,[rat(i,angles)[0],rat(i+1,angles)[1]]);
    const cv=div(ct,cosine(psi));cv[1]=min(cv[1],U);grid.push([psi,cv]);
  }
  let rad=0n,floor=2n*U,eta=0n,normal=2n*U;
  for(let i=0;i<ntime;i++){
    const v=atTime([rat(i,ntime)[0],rat(i+1,ntime)[1]],spec,grid);
    rad=max(rad,v[0]);floor=min(floor,v[1]);eta=max(eta,v[2]);normal=min(normal,v[3])
  }
  const initial=atTime(rat(0),spec,grid)[0];
  return {spec:c,initial_radius:initial,radius:rad,height:floor,eta,curvature_radius:normal}
}
for(const c of capSchedules){
 const out=verify(c);
 const res=Object.fromEntries(Object.entries(out).map(([k,v])=>[k,typeof v==='bigint'?{dyadic:String(v),approximate:Number(v)/Number(U)}:v]));
 console.log(JSON.stringify(res))
}
