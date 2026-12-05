import {pathToFileURL} from 'node:url';
// Outward fixed-point enclosures for the complete enlarged isometric hard caps.
const U=1n<<64n;
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function floor(a,b){if(b<=0n)throw Error('denominator');return a>=0n?a/b:-((-a+b-1n)/b)}
function ceil(a,b){return -floor(-a,b)}
function rat(a,b=1){let n=BigInt(a)*U,d=BigInt(b);return [floor(n,d),ceil(n,d)]}
const pt=x=>[x,x],plus=(x,y)=>[x[0]+y[0],x[1]+y[1]],minus=(x,y)=>[x[0]-y[1],x[1]-y[0]];
function mul(x,y){let a=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return [floor(a.reduce(min),U),ceil(a.reduce(max),U)]}
function div(x,y){if(y[0]<=0n)throw Error('nonpositive denominator');return mul(x,[floor(U*U,y[1]),ceil(U*U,y[0])])}
function isqrt(n){if(n<0n)throw Error('negative root');if(!n)return 0n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let b=(a+n/a)/2n;if(b>=a)return a;a=b}}
function root(x){if(x[0]<0n)throw Error('negative interval');return [isqrt(x[0]*U),isqrt(x[1]*U)+1n]}
const one=rat(1),sq=x=>mul(x,x);
function trigPoint(p,cosine){
  if(p<0n||p>2n*U)throw Error('outside trig range');
  const x=pt(p),x2=sq(x);let term=cosine?one:x,sum=term,sign=-1;
  for(let j=1;j<=14;j++){
    const q=cosine?2*j:2*j+1;term=div(mul(term,x2),rat(q*(q-1)));
    sum=sign<0?minus(sum,term):plus(sum,term);sign=-sign;
  }
  // Lagrange remainder at x<=2 through degree 28 (cos) or 29 (sin).
  // 2^29/29! and 2^30/30! are both smaller than one fixed-point unit.
  return [sum[0]-1n,sum[1]+1n]
}
function cs(x){if(x[0]<0n||x[1]>2n*U)throw Error('cos range');return [trigPoint(x[1],true)[0],trigPoint(x[0],true)[1]]}
function sn(x){if(x[0]<0n||x[1]>3n*U/2n)throw Error('sin monotonicity range');return [trigPoint(x[0],false)[0],trigPoint(x[1],false)[1]]}
const S=rat(169,100),alpha=rat(68,100),r=rat(36,100),clear=rat(735,100000);
function frame(t0,t1){
  const t=[t0[0],t1[1]],h=plus(rat(92,100),mul(rat(8,100),t)),b=mul(S,h);
  const H=plus(rat(1715,1000),mul(rat(76,1000),t));
  const gap=minus(H,b),weak=mul(minus(b,r),cs(div(alpha,h)));
  const z=pt(minus(plus(gap,weak),clear)[0]),w=minus(z,gap);
  const d=e=>root(minus(one,sq(mul(h,sn(e)))));
  const D=e=>minus(mul(b,cs(e)),mul(r,d(e)));
  // Every true endpoint D(eta*)=z−(H−b) is bounded by this upper root.
  let lo=0n,hi=rat(74,100)[1];
  if(D(pt(hi))[1]>w[0] || w[0]<=0n)throw Error('root endpoint');
  for(let j=0;j<44;j++){let m=(lo+hi)/2n;if(D(pt(m))[1]<=w[0])hi=m;else lo=m}
  const eta=pt(hi),sin=sn(eta),cos=cs(eta);
  // Use concavity sqrt(1-x)<=1-x/2 on [0,1] to bound the elliptic integral.
  // integral sin²(t)dt = eta/2 - sin(2eta)/4.
  const g=minus(div(eta,rat(2)),div(sn(mul(rat(2),eta)),rat(4)));
  const ell=minus(eta,mul(div(sq(h),rat(2)),g));
  const A=minus(mul(S,ell),mul(mul(r,h),sin));
  const rad=plus(r,root(plus(sq(A),sq(z))));
  const absolute=pt(max(rad[1],H[1])),target=plus(rat(1775,1000),mul(rat(22,1000),t));
  const foot=plus(z,mul(mul(r,d(eta)),div(w,minus(b,r))));
  // min true outward normal curvature radius Sh cos(eta)/sqrt(1-h²sin²(eta)).
  // Its reciprocal also bounds the other spindle curvature.
  const minRadius=div(mul(b,cos),d(eta));
  return {radius:absolute[1],room:target[0]-absolute[1],floor:foot[0],eta:hi,normal:minRadius[0]}
}
function main(){
  const n=512;
  let result={radius:0n,room:U,floor:3n*U,eta:0n,normal:3n*U};
  for(let j=0;j<n;j++){
    const a=frame(rat(j,n),rat(j+1,n));
    for(const k of ['radius','eta'])result[k]=max(result[k],a[k]);
    for(const k of ['room','floor','normal'])result[k]=min(result[k],a[k]);
  }
  const initial=frame(rat(0),rat(0)),terminal=frame(rat(1),rat(1));
  if(result.room<=0n || result.floor<=rat(123,100)[1] || result.normal<=rat(11,10)[1] || initial.radius>=rat(1775,1000)[0])throw Error('enclosure missed thresholds');
  const json=a=>Object.fromEntries(Object.entries(a).map(([k,v])=>[k,{dyadic_numerator:String(v),approximate:Number(v)/Number(U)}]));
  console.log(JSON.stringify({cells:n,denominator:String(U),all_times:json(result),initial:json(initial),terminal:json(terminal)}))
}
export {U,min,max,pt,rat,plus,minus,mul,div,root,sq,one,trigPoint};
if(process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url)main();
