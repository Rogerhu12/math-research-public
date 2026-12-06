import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {actualPolarTracePrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.mjs';
const {ONE,I,as,one,two,zero,mul,div,sq,add,sub,neg,max,min,absTop,upper,cd}=pairedFieldPrimitives();
const {trace,sc,S,N,power}=actualPolarTracePrimitives(),pt=n=>[n,n],mag=q=>pt(absTop(q)),sym=q=>[-q[1],q[1]],hi=q=>upper(q[1]),chooseLo=(a,b)=>pt(min(a[1],b[1]));
function root(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[root(x[0]*ONE),root(x[1]*ONE)+1n],report=q=>({loQ128:String(q[0]),hiQ128:String(q[1]),absoluteUpper:upper(absTop(q))});
const center=[
 ['715673532514040154099126228148761474334','715673536488364414538972745283871109440'],
 ['715705462674270509633230437653497634699','715705462714898130642146678996604209826']
],scale=[['76774846907073585498361917599129016759','76774847759775616911212082618497873046'],['48806604073403521409501682153139327706','48806750528839973724367776554965123055']];
/* Source convention +w^2 W^-3/2 F in the annulus. The two boundary
 * sources use signed trial conormal D_b<0 in each cap's outward clock. */
export function signedFinalPolarSources(state,metric,side,maximumMode=7,tailStarts=[]){
 if(![0,1].includes(side)||state.degree!==96||state.warp!==.43||!Number.isInteger(maximumMode)||maximumMode<0||maximumMode>N)throw Error('unrecognized final polar input');
 if(!Array.isArray(tailStarts)||tailStarts.some(j=>!Number.isInteger(j)||j<0||j>N))throw Error('unpaid physical polar tail index');
 const north=side===1,e=state.degree+1,row=north?state.Z.at(-1):state.Z[0],V=trace(row.slice(0,e)),P=trace(row.slice(e,2*e)),sg=north?-1n:1n,
  vi=V.v.map(x=>[sc(x-V.round)[0],sc(x+V.round)[1]]),pi=P.v.map(x=>[sc(sg*x-P.round)[0],sc(sg*x+P.round)[1]]),
  w=metric.w,u=north?neg(metric.u):metric.u,rho=rt(sub(one,sq(u))),d0=center[side].map(BigInt),aStar=scale[side].map(BigInt),rel=mul(w,mul(rho,d0)),h00=div(sub(rho,div(w,d0)),u),
  scaleE=north?I('.000022'):zero,density=north?I('.00005'):zero,rad=I(north?'.00030':'.0025'),mr=I(north?'.000005391404':'.000032812390'),
  tailFactor=power(101n,140n,N+1),n0=BigInt(3*(N+1)),tail=(T,k)=>sc(cd(T.tailM*tailFactor*n0**BigInt(k)*100n,26n*S)),weight=[one],T=[zero];
 let A0=div(tail(V,2),rel),Arest=A0;
 for(let j=1;j<=N;j++){const n=I(3*j);weight.push(mul(weight[j-1],I('1.01')));const t=div(mul(mul(n,sub(n,u)),vi[j]),rel);T.push(t);const z=mul(weight[j],mag(t));A0=add(A0,z);if(j>1)Arest=add(Arest,z);}
 const x=div(A0,I('.989153')),phip=div(A0,sub(I(3),u)),phi=div(phip,I(3));
 if(x[1]>=I(north?'.000141041':'.001194128')[1]||u[0]<=I('.9997')[0])throw Error('signed curvature input outside paid genuine chart');
 let errA=mul(I('.010847'),x),D=mul(I('.000343201'),x),bb,mean,amax,an,dErr,a1;
 const lin=div(mul(mul(rho,A0),add(mag(h00),div(rho,sub(I(3),u)))),I(3));
 for(let i=0;i<7;i++){
  a1=add(T[1],sym(div(errA,weight[1])));const first=mul(weight[1],mag(a1)),rest=add(Arest,errA),h=div(sq(a1),I('3.9994')),z=add(x,h);
  const num=add(add(mul(two,mul(first,rest)),sq(rest)),add(add(mul(two,mul(x,h)),sq(h)),add(mul(sq(a1),z),mul(scaleE,sq(z)))));
  bb=mul(I('1.11'),add(div(num,sub(one,z)),mul(scaleE,z)));
  mean=add([div(mul(I('.9997'),sq(a1)),I('4.0012'))[0],h[1]],sym(mul(I('.401'),bb)));
  amax=add(x,bb);an=add(x,mag(mean));
  const hosc=add(div(mul(rho,add(mag(mean),mul(x,D))),u),add(mul(mul(u,rho),phi),div(mul(rho,mul(amax,add(one,D))),I(3))));
  dErr=div(add(mul(rho,add(mul(add(bb,errA),mag(h00)),mul(amax,hosc))),mul(sq(rho),mul(an,phip))),I(3));
  D=chooseLo(D,add(lin,dErr));
  errA=chooseLo(errA,add(mul(add(one,an),D),div(add(bb,mul(amax,D)),I(3))));
 }
 const errE=add(bb,add(mul(amax,D),add(dErr,mul(an,D)))),meanAD=div(mul(x,D),two),pc0=div(mul(w,sub(w,mul(mul(d0,rho),add(one,add(mean,sym(meanAD)))))),u),
  pMean=sub(pi[0],pc0),delta=[pMean],correction=div(mul(rel,errE),add(I(3),u));
 const traceTail=add(tail(P,0),add(tail(V,1),tail(V,0))),tailSums=tailStarts.map(()=>traceTail);
 let full=add(mag(pMean),traceTail);
 for(let j=1;j<=N;j++){
  const n=I(3*j),k=sub(n,div(add(mul(mul(rho,h00),sub(n,u)),sq(rho)),add(n,u))),z=sub(pi[j],mul(k,vi[j]));
  const absWeighted=mul(weight[j],mag(z));full=add(full,absWeighted);
  for(let h=0;h<tailStarts.length;h++)if(j>tailStarts[h])tailSums[h]=add(tailSums[h],absWeighted);
  if(j<=maximumMode)delta.push(add(z,sym(div(mul(rel,errE),mul(weight[j],add(n,u))))));
 }
 full=add(full,correction);
 const dvar=add(density,sub(div(add(one,rad),sq(sub(one,D))),one)),derr=mul(aStar,add(dvar,mul(mr,add(one,dvar)))),dFlux=mul(derr,full),
  moments=delta.map((p,j)=>div(add(neg(mul(aStar,p)),sym(div(dFlux,weight[j]))),I(j?2:1)));
 const highTails=tailStarts.map((j,i)=>{const freq=I(3*(j+1)),rad=div(mul(rel,errE),add(freq,u)),raw=add(tailSums[i],rad),flux=add(mul(aStar,raw),dFlux),w= j<N?weight[j+1]:mul(weight[N],I('1.01')),
  hdual=div(flux,mul(w,rt(mul(two,rt(add(one,sq(freq)))))));return {through:j,rawWeightedRemainder:hi(raw),conormalProductAllowance:hi(dFlux),weightedFlux:hi(flux),fullEndHMinusHalfUpper:hi(hdual)};});
 return {side:north?'north':'south',moments,receipt:{a1:report(a1),curvatureInputUpper:hi(x),tailAfterFirstDirichlet:hi(Arest),AminusT:hi(errA),BminusA:hi(bb),a0:report(mean),normalCutDeviation:hi(D),normalBeyondLinear:hi(dErr),EafterLinear:hi(errE),rawTraceNorm:hi(full),trialSignedConormalDeviance:hi(derr),trueWeakForceWiener:hi(mul(add(aStar,derr),full)),...(tailStarts.length?{highTails}:{}),moments:moments.map(report)}};
}
