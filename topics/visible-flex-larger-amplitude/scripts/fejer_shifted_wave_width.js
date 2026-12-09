'use strict';
const D=1n<<64n;
const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b), ce=(a,b)=>-fl(-a,b);
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b,iv=(l,r=l)=>[l,r],rat=(a,b=1)=>iv(fl(BigInt(a)*D,BigInt(b)),ce(BigInt(a)*D,BigInt(b)));
const add=(a,b)=>iv(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>iv(a[0]-b[1],a[1]-b[0]);
function mul(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return iv(fl(v.reduce(mn),D),ce(v.reduce(mx),D));}
function div(a,b){if(b[0]<=0n)throw Error('nonpositive denominator');return mul(a,iv(fl(D*D,b[1]),ce(D*D,b[0])));}
function sqr(a){const v=mul(a,a);if(a[0]<=0n&&a[1]>=0n)v[0]=0n;return v;}
const absUB=a=>mx(-a[0],a[1]),one=rat(1),zero=rat(0);
function rootup(a){if(a<0n)return 0n;const n=a*D;if(!n)return 0n;let s=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const t=(s+n/s)>>1n;if(t>=s)break;s=t;}return s*s===n?s:s+1n;}
function atanSmall(k){const x=div(one,rat(k)),x2=sqr(x);let pow=x,sum=zero;for(let j=0;j<=23;j++){const term=div(pow,rat(2*j+1));sum=j%2?sub(sum,term):add(sum,term);pow=mul(pow,x2);}return add(sum,iv(0n,div(pow,rat(49))[1]));}
const pi=sub(mul(rat(16),atanSmall(5)),mul(rat(4),atanSmall(239))),half=div(pi,rat(2));
function trig(a,cos=false){const n=cos?0:1;let sum=cos?one:a,x=sum,aa=sqr(a);
 for(let j=1;j<39;j++){x=div(mul(x,aa),rat((n+2*j-1)*(n+2*j)));sum=j%2?sub(sum,x):add(sum,x);}
 x=div(mul(x,aa),rat((n+77)*(n+78)));return add(sum,iv(-absUB(x),absUB(x)));}

function rootfloor(a){const q=rootup(a);return q*q===a*D?q:q-1n;}
function sqrtiv(a){if(a[0]<0n)throw Error('negative radicand');return iv(rootfloor(a[0]),rootup(a[1]));}
function ataniv(x){const z=div(sub(x,one),add(x,one)),zz=sqr(z);let pow=z,sum=zero;
 for(let j=0;j<80;j++){const t=div(pow,rat(2*j+1));sum=j%2?sub(sum,t):add(sum,t);pow=mul(pow,zz);}
 const tail=div(iv(absUB(pow)),mul(rat(161),sub(one,iv(absUB(zz)))))[1];
 return add(add(div(pi,rat(4)),sum),iv(-tail,tail));}
function foldedUpper(a){if(a[1]-a[0]>=2n*D)return D;
 const odd=2n*ce(a[0]-D,2n*D)*D+D;if(odd<=a[1])return D;
 const fold=x=>{let r=x%(2n*D);if(r<0n)r+=2n*D;return r>D?2n*D-r:r;};
 return mx(fold(a[0]),fold(a[1]));}
function shiftCertificate(Nq=2048,Ny=512,Nv=270){
 const c=rat(329,500),V=rat(27,20),dq=div(half,rat(Nq)),A=[],omega=[],U=[zero];
 for(let i=0;i<=Nq;i++){
  const q=mul(dq,rat(i)),co=i===0?one:i===Nq?rat(-1):trig(mul(rat(2),q),true);
  const b=add(one,co),n=add(rat(6,25),mul(rat(38,125),mul(sqr(b),b)));
  A.push(sqrtiv(add(sqr(n),sqr(c))));omega.push(mul(rat(2),ataniv(div(n,c))));
 }
 for(let i=1;i<=Nq;i++)U.push(add(U[i-1],mul(dq,iv(A[i][0],A[i-1][1]))));
 const L=U[Nq];
 function atLower(t){const x=foldedUpper(t);if(x===D)return omega[Nq][0];
  let lo=0,hi=Nq;while(lo<hi){const m=(lo+hi)>>1;const sufficient=m===Nq||U[m][0]*D>=x*L[1];if(sufficient)hi=m;else lo=m+1;}
  return omega[lo][0];}
 let minLower=pi[0],minAt=null,width=zero,boxes=0;
 for(let j=0;j<Nv;j++){
  const vl=mul(V,rat(j,Nv)),vh=mul(V,rat(j+1,Nv)),v=iv(vl[0],vh[1]),vOverL=div(v,L);
  let cellMin=pi[0];
  for(let i=0;i<Ny;i++){
   const y=iv(rat(i,Ny)[0],rat(i+1,Ny)[1]);
   const a=atLower(add(y,vOverL)),b=atLower(sub(y,vOverL));
   const lower=fl(a+b,2n)-mul(rat(1,2),sqr(v))[1];
   if(lower<cellMin)cellMin=lower;
   if(lower<minLower){minLower=lower;minAt=[i,j];}
   boxes++;
  }
  if(cellMin<=0n)throw Error('angle first-exit estimate unpaid');
  width=add(width,mul(div(V,rat(Nv)),div(trig(div(iv(cellMin),rat(2))),c)));
 }
 const threshold=rat(519,1000);
 if(minLower<=threshold[1])throw Error('curvature lower-angle threshold unpaid');
 const negative=div(mul(c,trig(div(iv(minLower),rat(2)),true)),trig(div(iv(minLower),rat(2))));
 if(negative[1]>=rat(2672,1000)[0])throw Error('curvature bound unpaid');
 return{status:'complete rational interval proof',Nq,Ny,Nv,V:'27/20',boxes,den:D.toString(),quarterU:L.map(String),
 minimumOmegaLower:minLower.toString(),minimumCell:minAt,fermiDistanceLower:width[0].toString(),negativePrincipalUpper:negative[1].toString(),
 display:{quarterU:L.map(x=>Number(x)/Number(D)),minimumOmega:Number(minLower)/Number(D),distance:Number(width[0])/Number(D),negativePrincipal:Number(negative[1])/Number(D)}};
}
module.exports={shiftCertificate};if(require.main===module)process.stdout.write(JSON.stringify(shiftCertificate())+'\n');
