import {positiveReferenceCurvature} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
const P=1n<<128n;
const up=(a,b)=>(a+b-1n)/b,ml=(a,b)=>a*b/P,mh=(a,b)=>up(a*b,P);
function dec(s){const [a,b='']=s.split('.'),d=10n**BigInt(b.length),t=BigInt((a||'0')+b);return [t*P/d,up(t*P,d)];}
const display=x=>Number(x)/2**128;
function tanhc(lo,hi){
 let divisions=0;
 while(hi>P){lo=lo/4n;hi=up(hi,4n);divisions++;}
 let cl=P,ch=P,sl=P,sh=P,a0=P,a1=P,b0=P,b1=P;
 for(let j=1;j<=8;j++){
  const ac=BigInt(2*j*(2*j-1)),bs=BigInt(2*j*(2*j+1));
  a0=ml(a0,lo)/ac;a1=up(mh(a1,hi),ac);b0=ml(b0,lo)/bs;b1=up(mh(b1,hi),bs);
  cl+=a0;ch+=a1;sl+=b0;sh+=b1;
 }
 ch+=2n*up(mh(a1,hi),18n*17n);sh+=2n*up(mh(b1,hi),18n*19n);
 let low=sl*P/ch,high=up(sh*P,cl);
 while(divisions--){
  const nextLow=low*P/(P+mh(hi,mh(high,high))),nextHigh=up(high*P,P+ml(lo,ml(low,low)));
  low=nextLow;high=nextHigh;lo*=4n;hi*=4n;
 }
 return [low,high];
}
function coefficients(sk,h){
 const l=ml(sk[0],ml(h,h)),r=mh(sk[1],mh(h,h)),v=tanhc(l,r);
 return [ml(h,v[0]),mh(h,v[1])];
}
function propagate(b,sk,D,upper){
 if(D===null)return upper?up(P*P,b[0]):P*P/b[1];
 return upper?up((D+mh(sk[1],b[1]))*P,P+ml(D,b[0])):(D+ml(sk[0],b[0]))*P/(P+mh(D,b[1]));
}
export function makePositiveReferenceMesh(data,side,cells,eta=4.061398403453756e-6){
 if(cells<16||cells>131072||(cells&(cells-1))||![0,1].includes(side))throw Error('non-dyadic mesh or side');
 const etaExpected=4.061398403453756e-6;if(eta!==etaExpected)throw Error('root brackets belong to one physical metric');
 const c=positiveReferenceCurvature(data,eta),root=side?[dec('1.59915301476523')[0],dec('1.59915301476527')[1]]:[dec('.03965089853288')[0],dec('.03965089853292')[1]],
  first=c.k([root[0],root[0]]),last=c.k([root[1],root[1]]),slope=c.rootSlope(root);
 if(side?!(first[1]<0n&&last[0]>0n&&slope[0]>0n):!(first[0]>0n&&last[1]<0n&&slope[1]<0n))throw Error('lost designated R487 root');
 const row=[],length=P/16n,den=BigInt(cells)**2n;let low=0n,previous=c.u(root);
 for(let i=0;i<cells;i++){
  const high=length*BigInt(i+1)**2n/den,z=side?[root[0]+low,root[1]+high]:[root[0]-high,root[1]-low],k=c.k(z);
  if(k[1]<=0n)throw Error('positive cap missed');
  const h=high-low,tip=side?[root[0]+high,root[1]+high]:[root[0]-high,root[1]-high],next=c.u(tip),
   difference=side?[previous[0]-next[1],previous[1]-next[0]]:[next[0]-previous[1],next[1]-previous[0]],
   floor=k[0]>0n?k[0]:0n,mlow=difference[0]>0n?difference[0]*P/h:0n;
  const lower=mlow>floor?mlow:floor,upper0=up((difference[1]>0n?difference[1]:0n)*P,h),upper=upper0<k[1]?upper0:k[1];
  if(difference[1]<0n||upper<lower)throw Error('incompatible curvature primitive');
  row.push([h,floor,k[1],lower,upper,up(h*(k[1]-floor),4n*P)]);previous=next;low=high;
 }
 return {side,row,root,slope};
}
/** s=[a,b] is a positive interval in Q128. The design frequency is sqrt(s)=|n|/q0. */
export function pricePositiveReference(mesh,s,averaged=false){
 if(s[0]<=0n||s[1]<s[0])throw Error('positive frequency square required');
 let free=0n,lo=null,hi=null,maxErrorMass=0n,envelopeD=0n;
 const ratio=averaged?Array(mesh.row.length):null;
 for(let i=mesh.row.length-1;i>=0;i--){
  const r=mesh.row[i],h=r[0],a=r[averaged?3:1],b=r[averaged?4:2];if(r[5]>maxErrorMass)maxErrorMass=r[5];
  const slo=[ml(s[0],a),mh(s[0],a)],shi=[ml(s[1],b),mh(s[1],b)],
   qlo=coefficients(slo,h),qhi=coefficients(shi,h);
  if(averaged){
   const trueFloor=[ml(s[0],r[1]),mh(s[0],r[1])],x=ml(trueFloor[0],ml(h,h)),den=P+x/2n+ml(ml(h,envelopeD),P+x/6n);
   ratio[i]=up(P*P,den);
   envelopeD=propagate(coefficients(trueFloor,h),trueFloor,envelopeD,false);
  }
  free=propagate(qlo,slo,free,false);lo=propagate(qlo,slo,lo,false);hi=propagate(qhi,shi,hi,true);
 }
 let weighted=0n;
 if(averaged){let maxBefore=0n,value=P;
  for(let i=0;i<mesh.row.length;i++){const w=mesh.row[i][5];if(w>maxBefore){weighted+=mh(w-maxBefore,mh(value,value));maxBefore=w;}value=mh(value,ratio[i]);}
 }
 const error=averaged?mh(s[1],weighted):0n;free=free>error?free-error:0n;lo=lo>error?lo-error:0n;hi+=error;
 return {energyErrorFromCurvaturePrimitive:display(error)+1e-15,unweightedCurvaturePrimitive:display(mh(s[1],maxErrorMass))+1e-15,dirichletQ128:[lo.toString(),hi.toString()],freeToFixedQ128:[free.toString(),hi.toString()],displayDirichlet:[display(lo)-1e-10,display(hi)+1e-10],displayFreeToFixed:[display(free)-1e-10,display(hi)+1e-10]};
}

function isqrt(n){if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
function cosPiDyadic(k,d){
 const n=2**d;k%=2*n;if(k>n)k=2*n-k;
 if(k===0)return [P,P];if(k===n)return [-P,-P];if(2*k===n)return [0n,0n];
 if(2*k>n){const a=cosPiDyadic(n-k,d);return [-a[1],-a[0]];}
 const a=cosPiDyadic(k,d-1);
 return [isqrt((P+a[0])*P/2n),isqrt(up((P+a[1])*P,2n))+1n];
}
/** Midpoint ordinates of the exact-root Chebyshev interpolant on [a,2a], plus its uniform absolute error. */
export function referenceChebyshevOctave(mesh,power){
 if(!Number.isInteger(power)||power<0||power>80)throw Error('bad spectral octave');
 const a=1n<<BigInt(power),nodes=[],left=pricePositiveReference(mesh,[a*P,a*P],true),
  value=BigInt(left.dirichletQ128[1]);let radius=0n;
 for(let j=0;j<16;j++){const co=cosPiDyadic(2*j+1,5),s=[a*(3n*P+co[0])/2n,up(a*(3n*P+co[1]),2n)],z=pricePositiveReference(mesh,s,true),
  lo=BigInt(z.dirichletQ128[0]),hi=BigInt(z.dirichletQ128[1]),mid=(lo+hi)>>1n,err=hi-mid;
  nodes.push(mid.toString());if(err>radius)radius=err;
 }
 // ||sum |l_j||| <= sqrt(31) < 5.568 by discrete cosine orthogonality.
 const interpol=up(2n*value,4n**16n),uncertain=up(5568n*radius,1000n),err=interpol+uncertain;
 return {parameter:'s=(materialFrequency/meanTurnQ)^2',power,side:mesh.side,cells:mesh.row.length,nodesQ128:nodes,
  fitErrorQ128:err.toString(),floatError:display(err)+1e-12,relativeUpper:display(up(err*P,BigInt(left.dirichletQ128[0])))+1e-12};
}

export {tanhc as positiveTanhcInterval};
