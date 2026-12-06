/** A continuous polynomial trial determined by dyadic samples of its time derivative.
 * Directed whole-strip orientation and endpoint integration; no ODE truncation assumption.
 */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {contourPrimitives} from './2026-12-06-e68bc6c3-amplitude-finite-odd-map-full-contour.mjs';
const {ONE,I,as,qr,fd,cd,add,sub,mul,div,sq,absTop,zero,one,two,max,min,neg,ex,upper,scalar,split}=pairedFieldPrimitives();
const {pi,trig,harmonics,hyperbolic}=contourPrimitives();
const pt=x=>[x,x],mulUp=(a,b)=>cd(a*b,ONE);
function choose(n,k){let s=1n;for(let j=1;j<=k;j++)s=s*BigInt(n-j+1)/BigInt(j);return s;}
function weights(order){const x=Array.from({length:order+1},(_,j)=>as(j===0?0:j===order?1:(1-Math.cos(Math.PI*j/order))/2)),
 sum=[],absolute=[],caps=[],low=[],high=[],both=[];for(let j=0;j<x.length;j++){
 let a=[one],den=one;for(let k=0;k<x.length;k++)if(k!==j){const b=Array.from({length:a.length+1},()=>zero);
  for(let m=0;m<a.length;m++){b[m]=sub(b[m],mul(a[m],x[k]));b[m+1]=add(b[m+1],a[m]);}a=b;den=mul(den,sub(x[j],x[k]));}
 const q0=a.map(v=>div(v,den)),sumAbs=q=>q.reduce((a,v)=>a+absTop(v),0n),overOne=q=>{let c=zero;return q.slice(0,-1).map(x=>(c=add(c,x)));};
 caps.push(sumAbs(q0));low.push(j?sumAbs(q0.slice(1)):0n);high.push(j<order?sumAbs(overOne(q0)):0n);both.push(j&&j<order?sumAbs(overOne(q0.slice(1))):0n);
 const p=[zero,...q0.map((v,m)=>div(v,I(m+1)))],q=p.length-1,
 B=Array.from({length:q+1},(_,k)=>p.slice(0,k+1).reduce((t,v,m)=>add(t,mul(v,qr(choose(k,m),choose(q,m)))),zero));
 sum.push(B.at(-1));let curves=[B];for(let k=0;k<4;k++)curves=curves.flatMap(c=>split(c,qr(1n,2n)));
 absolute.push(curves.reduce((m,c)=>max(m,...c.map(absTop)),0n));}
 const unity=sum.reduce(add,zero);if(unity[0]>ONE||unity[1]<ONE||sum.some(x=>x[0]<=0n))throw Error('invalid exact integration weights');
 return {sum,absolute,caps,low,high,both};}
/** The caller supplies each descending cubic-clock element exactly once, from 1 to 0. */
export function completeTransportTrace({modes,radialOrder,warp=.43,strip='.035',realGrid=160,explicitModes=36}){
 if(!Number.isInteger(modes)||modes<1||radialOrder<2||radialOrder>14)throw Error('unexpected transport discretization');
 const K=modes,E=Math.min(K,explicitModes),a=as(warp),U=Array.from({length:2*(K+1)},()=>zero),
 weightsT=weights(radialOrder),d=I(strip),expj=Array.from({length:K+1},(_,j)=>ex(scalar(d,j))[1]),[hyp]=hyperbolic(K,d),
 F=Array.from({length:realGrid},(_,i)=>{const [C,S]=harmonics(E,...trig(mul(pi,qr(BigInt(2*i),BigInt(realGrid)))));return C.map((c,j)=>{
  const z=[c,S[j]].map(v=>(v[0]+v[1])>>1n),r=max(c[1]-z[0],S[j][1]-z[1]);return [...z,r];});}),
 trigError=F.reduce((m,f)=>max(m,...f.map(x=>x[2])),0n),angleErr=div(sq(div(pi,I(realGrid))),two)[1];
 let ap=one,previous=as(1)[0],cells=0,minimal=1n<<400n,maximal=0n,worst=-1,maxPrimitive=0n,maxClockRate=0n;
 for(let j=1;j<=K;j++){ap=mul(ap,a);U[2*j+1]=div(j%2?ap:neg(ap),I(j));}
 function element({hi,lo,derivativeSamples:S}){
  const H=as(hi),L=as(lo);if(H[0]!==H[1]||L[0]!==L[1]||H[0]!==previous||L[0]>=H[0]||S.length!==radialOrder+1)throw Error('noncontiguous transport clock');
  previous=L[0];const dt=H[0]-L[0],cent=[],radius=[];
  for(const b of U){const c=(b[0]+b[1])>>1n;cent.push(c);radius.push(b[1]-c);}
  let orientFee=0n,curv=0n,first=ONE,samplesFee=0n,clockRate=0n;
  const startsTop=H[0]===ONE,endsBottom=L[0]===0n,basisCost=startsTop?(endsBottom?weightsT.both:weightsT.low):(endsBottom?weightsT.high:weightsT.caps);
  for(let j=1;j<=K;j++){const n=BigInt(j),norm=2n*n*(absTop(U[2*j])+absTop(U[2*j+1]));
   first+=mulUp(norm,expj[j]);curv+=n*n*norm;orientFee+=mulUp(norm,hyp[j][1]-ONE);
   if(j>E)orientFee+=norm;else orientFee+=2n*n*(radius[2*j]+radius[2*j+1])+mulUp(norm,trigError);}
  let sampled=1n<<405n;for(const f of F){let m=0n;for(let j=1;j<=E;j++)m-=2n*BigInt(j)*(cent[2*j]*f[j][1]+cent[2*j+1]*f[j][0]);
   sampled=min(sampled,ONE+fd(m,ONE));}
  // The integrated cardinal polynomials bound all intermediate values, including their signs.
  for(let l=0;l<S.length;l++){const W=mul(pt(-dt),weightsT.sum[l]);let row=0n,plain=0n;
   for(let j=0;j<=K;j++){const u=as(S[l][2*j]),v=as(S[l][2*j+1]);U[2*j]=add(U[2*j],mul(W,u));U[2*j+1]=add(U[2*j+1],mul(W,v));
    plain+=mulUp(BigInt(j?2:1)*(absTop(u)+absTop(v)),expj[j]);if(j)row+=mulUp(2n*BigInt(j)*(absTop(u)+absTop(v)),expj[j]);}
   if((startsTop&&l===0||endsBottom&&l===radialOrder)&&plain)throw Error('turn derivative is nonzero');
   clockRate+=mulUp(plain,basisCost[l]);samplesFee+=mulUp(row,weightsT.absolute[l]);}
  const physicalRateScale=startsTop?(endsBottom?ONE:fd(dt*L[0],ONE)):endsBottom?fd(dt*(ONE-H[0]),ONE):min(fd(H[0]*(ONE-H[0]),ONE),fd(L[0]*(ONE-L[0]),ONE));
  if(physicalRateScale<=0n)throw Error('degenerate normalized cell');maxClockRate=max(maxClockRate,cd(clockRate*ONE,physicalRateScale));
  samplesFee=mulUp(dt,samplesFee);maxPrimitive=max(maxPrimitive,samplesFee);
  const lower=sampled-orientFee-mulUp(curv,angleErr)-samplesFee,up=first+samplesFee;
  if(lower<minimal){minimal=lower;worst=cells;}maximal=max(maximal,up);cells++;
 }
 function finish(){if(previous!==0n||!cells)throw Error('transport ends away from the initial circle');
  return {coefficients:U.map(x=>[...x]),summary:{cells,strip,radialOrder,explicitModes:E,realGrid,worst,
   lowerRealMaterialDerivative:-upper(-minimal),upperMaterialDerivative:upper(maximal),largestWithinCellDerivativeChange:upper(maxPrimitive),normalizedTimeDerivativeUpper:upper(maxClockRate),
   integratedAbsoluteCardinalSum:upper(weightsT.absolute.reduce((a,b)=>a+b,0n))}};}
 return {element,finish};
}

/** Exact inversion of the cubic material clock on an interval of true turning times. */
const denominator=1n<<128n,total=denominator**3n;
function valueNumerator(x,l,r){return l*total+(r-l)*x*x*(3n*denominator-2n*x);}
export function inverseCubicMaterialTime(turns,t){
 const [[a,A],[b,B]]=turns;if(A>=b||a>A||b>B||t[0]>t[1])throw Error('unordered turning intervals');
 function lower(q,l,r){if(q<=l)return 0n;if(q>=r)return denominator;let n=0n,h=denominator;while(h-n>1n){const x=(n+h)>>1n;if(valueNumerator(x,l,r)<=q*total)n=x;else h=x;}return n;}
 function upper(q,l,r){if(q<=l)return 0n;if(q>=r)return denominator;let n=0n,h=denominator;while(h-n>1n){const x=(n+h)>>1n;if(valueNumerator(x,l,r)<q*total)n=x;else h=x;}return h;}
 return [lower(t[0],A,B),upper(t[1],a,b)];
}

/** The physical turn enclosures are those of the final Q160 directed R487 metric.
 * These prices concern the specified scalar time nodes, with no ordinal reassignment. */
export function finalCubicKnotClock(knots){
 const turns=[
 [I('4.6714182148456235921110179867694966838243')[0],I('4.6714182148456235921110179867694966920962')[1]],
 [I('6.2309203310779781974855897628389259470153')[0],I('6.2309203310779781974855897628389259552872')[1]]];
 let count=0,sum=0n,largest=0n,maxS=0n;
 for(const v of [...new Set(knots)].sort((a,b)=>a-b)){const t=as(v);
 if(t[1]<=turns[0][0]||t[0]>=turns[1][1])continue;
 if(t[0]<=turns[0][1]||t[1]>=turns[1][0])throw Error('supplied scalar knot overlaps the true root enclosure');
 const [s,S]=inverseCubicMaterialTime(turns,t),lo=valueNumerator(s,turns[0][0],turns[1][0]),hi=valueNumerator(S,turns[0][1],turns[1][1]),
 price=cd(hi-lo,total);sum+=price;largest=max(largest,price);maxS=max(maxS,S-s);count++;
 }
 const toNumber=x=>Number(x)/2**128*(1+2**-48)+1e-100;
 return {interiorScalarKnots:count,totalPhysicalAmbiguity:toNumber(sum),largestPhysicalAmbiguity:toNumber(largest),largestCubicAmbiguity:toNumber(maxS)};
}
