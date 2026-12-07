import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {I,scale} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {positiveReferenceCurvature} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import {currentCapFormEnvelope} from './2026-12-07-e68bc6c3-R550-current-positive-cap-form-envelope.mjs';
import {lockedPolarConstantPrefixes} from './2026-12-07-e68bc6c3-R520-locked-polar-prefixes.mjs';

export function currentPhysicalLayers(layers){
 const Q=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,eps=ceil(1006n*Q,1000000000000n);
 return layers.map(row=>{
  const [lo,hi]=row.diagonalRatioQ128.map(BigInt),b=BigInt(row.minNegativeBttQ128),a=hi>-lo?hi:-lo;
  if(b<=eps)throw Error('physical layer denominator lost');
  const fee=ceil(eps*(Q+a),b-eps);
  const r={...row,minNegativeBttQ128:String(b-eps),diagonalRatioQ128:[String(lo-fee),String(hi+fee)]};
  if(row.dist[0]===0){const guard=row.side==='north'?63n*Q/1000n:220n*Q/1000n;if((lo-fee < -(hi+fee)? -(lo-fee):hi+fee)>=guard)throw Error('first layer prefix bound lost');}
  return r;
 });
}

const prefixCache=new WeakMap();
function globalPolarConstants(model,oracle,root,side,stop=model.L){
 let p=prefixCache.get(model);
 if(!p){const starts=[512,768,1024,1280,1450,1536,1600,1680,1792,1920,2000,2048,2304,2560,2816,3072,3328],stops=[model.L,...starts.map(i=>model.L*BigInt(i*i)/4096n**2n)];p=lockedPolarConstantPrefixes(model,oracle,root,side,stops);prefixCache.set(model,p);}
 if(!p[String(stop)])throw Error('unrequested prefix');return p[String(stop)];
}
export function trueMomentProfile(data,roots,side,cells=600){
 const Q=1n<<128n,D=1n<<32n,ceil=(a,b)=>(a+b-1n)/b,max=(a,b)=>a>b?a:b,abs=x=>x[1]>-x[0]?x[1]:-x[0];
 const metric=directedR487Metric(data,{eta:roots.eta,lambda:roots.lambdaMetric,order:4}),oracle=positiveReferenceCurvature(data,roots.eta,true),
  t0=[BigInt(roots.roots[side].lowerQ160)-metric.southJoin[1],BigInt(roots.roots[side].upperQ160)-metric.southJoin[0]];
 const hs=I('.006'),out=[];let slopeFloor=null,defectTop=0n,peakK=0n,k2=0n,analytic=true;
 for(let i=0;i<cells;i++){
  const t=scale(hs,i,cells),end=scale(hs,i+1,cells),foot=side?[t0[0]+t[0],t0[1]+end[1]]:[t0[0]-end[1],t0[1]-t[0]],small=[foot[0]/D,ceil(foot[1],D)],k=oracle.k(small),kp=oracle.rootSlope(small),signed=side?kp:[-kp[1],-kp[0]];
  if(analytic){try{const a=metric.evaluate(foot,I(1),foot);if(a.kError[1]||a.uError[1])analytic=false;else k2=max(k2,ceil(abs(a.k[2]),D));}catch{analytic=false;}}
  if(!analytic&&!i)throw Error('no exact curvature germ');
  const a=t[0]/D,b=ceil(end[1],D),h=side?kp[0]:-kp[1];
  const useSlope=end[1]<=I('.00021')[0],direct=useSlope?oracle.rootSlope(side?[t0[0]/D,small[1]]:[small[0],ceil(t0[1],D)]):null;
  const c=useSlope?(side?direct[0]:-direct[1]):k[0]*Q/b;slopeFloor=slopeFloor===null?c:c<slopeFloor?c:slopeFloor;
  let defect=k2;
  if(!analytic){const T=[a,b],pts=[T[0]*signed[0],T[0]*signed[1],T[1]*signed[0],T[1]*signed[1]].sort((i,j)=>i<j?-1:i>j?1:0),
   lo=pts[0]>=0n?pts[0]/Q:-ceil(-pts[0],Q),hi=pts.at(-1)>=0n?ceil(pts.at(-1),Q):-(-pts.at(-1)/Q),
   mx=abs([lo-k[1],hi-k[0]]);
   defect=ceil(mx*Q*Q,a*a);
  }
  defectTop=max(defectTop,defect);peakK=max(peakK,k[1]);
  if([cells/30,cells/15,cells/6,cells/2,cells].includes(i+1))out.push({end:[t[0],end[1]].map(String),distance:(i+1)*.006/cells,cQ128:String(slopeFloor),tkprimeMinusKOverTSquaredQ128:String(defectTop),maxKQ128:String(peakK)});
 }
 return out;
}
function airyPolynomial(x,U){
 const lo=(a,b)=>a*b/U,x3=lo(lo(x,x),x);let term=U,sum=U;
 for(let k=1n;k<=38n;k++){term=lo(term,x3)/(3n*k*(3n*k-2n));sum+=term;}
 return sum;
}
function airyBoxes(X,a,U){
 const ceil=(v,d)=>(v+d-1n)/d,lo=(p,q)=>p*q/U,up=(p,q)=>ceil(p*q,U),div=(p,q)=>ceil(p*U,q),
 S=airyPolynomial(X,U),H=airyPolynomial(X/2n,U),x2=up(X,X),x4=up(x2,x2),p=S-U,h=H-U;
 if(h<=0n||p<=0n||X<U)throw Error('Airy threshold');
 return {E:div(div(X,lo(S,p)),a),G:div(div(X,lo(p,H)),a),
  halfE:div(div(X,lo(h,H)),a),fourth:div(x4,lo(p,p))};
}

function tailPrice(all,part,firstOrder){
 const U=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ceil(a*b,U),div=(a,b)=>ceil(a*U,b),lo=(a,b)=>a*b/U;
 const cf=part.cmin,J=BigInt(firstOrder),s0=8n*J*J*U*U, a=part.L,L=all.L,al=all.alpha;
 const cube=(p)=>{let l=0n,r=2n*U;while(r**3n<=p)r*=2n;while(r-l>1n){const m=(l+r)/2n;if(m**3n<=p)l=m;else r=m;}return l;};
 // floor in Q128 units of (c s0)^(1/3), where s0 denotes 8 J^2.
 const lambda=cube(cf*s0),X=lo(a,lambda);
 if(X<U)return null;
 const box=airyBoxes(X,a,U),E=box.E,F=box.G,norm=9n*U/16n+mul(L,E),tail=mul(L+a,E)+mul(2n*a,F);
 const wa=z=>{const A=div(mul(z.ca,z.ca),al),D=div(mul(z.cd,z.cd),z.dmin);return A>D?A:D;};
 const price=3n*(mul(wa(part),norm)+mul(wa(all),tail)
 +div(mul(mul(L,L),mul(mul(part.qmax,part.qmax),norm)+mul(mul(mul(all.qmax,all.qmax),L-a),E)),2n*al)
 +div(mul(L,E),lo(al,lo(L-a,L-a))));
 const K=cube(cf*U*U), coef=div(price,K);return {L:a,cmin:cf,Ca:part.ca,Cd:part.cd,dmin:part.dmin,qmax:part.qmax,atLeast:X,rawCoefficient:coef,normalizedCoefficient:ceil(coef,4n)};
}
export function priceFirstPolar(all,model,rates,root,liou,poisson,side,order){
 const U=1n<<128n,ceil=(a,b)=>(a+b-1n)/b,up=(a,b)=>ceil(a*b,U),lo=(a,b)=>a*b/U,div=(a,b)=>ceil(a*U,b),max=(a,b)=>a>b?a:b,
  ratio=(p,q)=>ceil(p*U,q),cube=n=>{let l=0n,r=U;while(r**3n<=n)r*=2n;while(r-l>1n){const m=(r+l)/2n;if(m**3n<=n)l=m;else r=m;}return l;},
  em=x=>{let p=U,s=U;for(let i=1n;i<=100n;i++){p=lo(p,x)/i;s+=p;}return div(U,s);},
  vmax=z=>max(-BigInt(z[0]),BigInt(z[1]));
 const N=BigInt(order),nu2=8n*N*N,omega=cube(nu2*U**3n),n13=cube(N*U**3n)+1n,d=BigInt(model.cQ128),
  L=U/16n,a=BigInt(model.end[1])/(1n<<32n),lambda=cube(d*nu2*U*U),X=lo(a,lambda);
 if(X<U)return null;
 const A=root.a.map(vmax),D=root.d.map(vmax),mx=BigInt(liou.potential),v1=BigInt(liou.derivative),p=BigInt(liou.logSlope),
  mv=max(mx,mx+ceil(up(p,p),2n)),dV=v1+up(p,2n*mx+ceil(up(p,p),2n)),
  ang=v=>{const ratio2=9n*U+ceil(3n*U+mv,N*N);
   // sqrt(ratio2)<3.001 for N>=978 and both actual potentials.
   if(ratio2>lo(ratio(3001n,1000n),ratio(3001n,1000n)))throw Error('upper spectral guard');
   return div(4n*up(ratio2,v[2])+ceil(4n*up(ratio(3001n,1000n),v[3]),N)+ceil(v[4]+2n*up(v[1],dV),N*N),lo(ratio(899n,100n),ratio(899n,100n)));};
 const CA=ang(A),CD=ang(D),LD=D[2]+up(p,D[1]),angle=ceil(up(ratio(252n,1000n),CA+2n*CD),2n*N-1n)+ceil(LD,35n*N*N);
 const box=airyBoxes(X,a,U),E=box.E,G=box.G,N0=9n*U/16n+up(L,E),B=up(L+a,E)+2n*up(a,G);
 const ga=BigInt(rates.a[0]),gd=BigInt(rates.d[0]),amu=U-up(a,ga),dmu=U-up(a,gd);
 if(amu<=0n||dmu<=0n)throw Error('positive exponential majorant');
 const C2=ceil(max(div(BigInt(rates.a[1]),amu),div(BigInt(rates.d[1]),dmu)),2n),
   Cfar=max(BigInt(all.ca)+A[0],BigInt(all.cd)+D[0]),
   bmin=side?4723999989n*U/10000000000n:5506999989n*U/10000000000n,
   qa=div(2n*div(BigInt(model.maxKQ128),amu),bmin)+ceil(U,1000000n),qL=BigInt(all.qmax);
 const raw=up(C2+qa,N0)+div(up(Cfar,B),a)+up(up(qL,L-a),E);
 const d13=cube(d*U*U),firstCoefficient=ceil(div(raw,d13),4n)+ceil(div(angle,omega)*N*n13,U)+BigInt(poisson.normalizedCoefficient);
 // If the exact scalar moment is also replaced by its Airy limit, retain
 // the actual A1-D1 angular mean-amplitude budget rather than the sum.
 const a2=lo(a,a),X2=up(X,X),X4=up(X2,X2),v1term=4n*box.halfE,
   v2term=div(up(BigInt(model.maxKQ128),box.fourth),lo(d,a2)),
   vir=div(v1term+v2term+div(up(BigInt(model.tkprimeMinusKOverTSquaredQ128),N0),d)+3n*div(B,a),5n*U);
 const diff=vmax(root.difference[0]);
 const asymCoefficient=firstCoefficient+ceil(div(up(diff,vir),d13),4n);
 return {order,nearDistance:a.toString(),angularCauchyRaw:angle.toString(),radialTaylorHalf:C2.toString(),
  exactScalarMomentCoefficient:firstCoefficient.toString(),limitingAiryCoefficient:asymCoefficient.toString()};
}
export function priceCurrentWholeFirstCorrection(data,roots,coverage,liouville,principal,sides=[0,1]){
 const Q=1n<<128n,den=10n**14n,state=roots.stateSha256;
 if(![coverage.ports.id,liouville.baseState,principal.baseState].every(s=>s===state))throw Error('physical identity mismatch');
 const orders=[978,1120,1575,2048,4096,8192,16384,65536,262144],out=[],globals=[];
 const oracle=positiveReferenceCurvature(data,roots.eta,true);
 for(const side of sides){
  const M=currentCapFormEnvelope(data,side,4096,currentPhysicalLayers(coverage.ports.turnLayers)),r=principal.sides[side],
   root=side?[159915301476523n*Q/den,(159915301476527n*Q+den-1n)/den]:[3965089853288n*Q/den,(3965089853292n*Q+den-1n)/den],
   all=globalPolarConstants(M,oracle,root,side),starts=[512,768,1024,1280,1450,1536,1600,1680,1792,1920,2000,2048,2304,2560,2816,3072,3328],
   parts=starts.map(i=>globalPolarConstants(M,oracle,root,side,M.L*BigInt(i*i)/4096n**2n)),
   poisson=orders.map(N=>parts.map(p=>tailPrice(all,p,N)).filter(Boolean).sort((a,b)=>a.rawCoefficient<b.rawCoefficient?-1:1)[0]);
  const models=trueMomentProfile(data,roots,side),gtext=Object.fromEntries(Object.entries(all).map(([k,v])=>[k,String(v)]));
  globals.push({side,...gtext});
  for(const N of [...orders,1048576,4194304,16777216]){
   const p=poisson[orders.findLastIndex(k=>k<=N)],opts=models.map((s,j)=>priceFirstPolar(gtext,s,r.collars[j<3?0:j-2].rates,r.rootDerivativesPhiQ128,liouville.bounds[side].integer,p,side,N)).filter(Boolean);
   if(!opts.length)continue;
   const best=k=>opts.reduce((a,b)=>BigInt(a[k])<=BigInt(b[k])?a:b);
   out.push({side,N,retained:best('exactScalarMomentCoefficient'),limit:best('limitingAiryCoefficient')});
  }
 }
 return {status:'Both actual R540 q_m full positive forms relative to their current radial impedance and retained multiplier',state,scaleBits:128,rows:out,globals};
}
