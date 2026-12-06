import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const precision=512n,scale=1n<<precision;
const up=(x,y)=>(x+y-1n)/y,mag=x=>x<0n?-x:x;
function binary64(x){
 const buff=new DataView(new ArrayBuffer(8));buff.setFloat64(0,x);const p=buff.getBigUint64(0),b=Number((p>>52n)&2047n),m=b?(1n<<52n)+(p&((1n<<52n)-1n)):p&((1n<<52n)-1n);
 if(x<0||!Number.isFinite(x))throw Error('expected nonnegative finite input');const e=(b||1)-1075;
 if(e>=0)return [m<<BigInt(e),0n];return [m,BigInt(-e)];
}
const fromDouble=x=>{const [p,l]=binary64(x);return up(p*scale,1n<<l);};
function root(n){if(n<=0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const hiDouble=u=>Number(u)/2**512*(1+1e-13)+1e-150;
function materialResidual(rec,N=2048){
 const f=rec.parts.residual;if(f.degree!==96||f.nodes!==7232||f.coefficientwiseWholeRadialBounds.length!==195||rec.identity.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')throw Error('unexpected scalar residual');
 const a=f.coefficientwiseWholeRadialBounds.map(fromDouble),[p,l]=binary64(.43),den=1n<<l;
 if(N!==2048)throw Error('fixed exact run uses 2048 material frequencies');
 let old=Array(N+1).fill(0n);old[0]=scale;const out=Array(N+1).fill(0n);out[0]=a[0];let E=0n;
 for(let j=1;j<a.length;j++){
  const next=[];E=up((den+p)*E+den/2n,den-p);
  for(let k=0;k<=N;k++){next[k]=(k?old[k-1]:0n)+((p*((k?next[k-1]:0n)-old[k])+den/2n)>>l);out[k]+=up(a[j]*(mag(next[k])+E),scale);}
  old=next;
 }
 // R=3/2 on the complex unit-disc side. The outer boundary maximum of |(z-a)/(1-az)| is at positive z.
 const bnum=3n*den-2n*p,bden=2n*den-3n*p;let boundary=a.at(-1);
 for(let j=a.length-2;j>=0;j--)boundary=a[j]+up(boundary*bnum,bden);
 function tail(h,power,rn,rd,M=boundary){
  const k=BigInt(h+1),t=1n+3n*k,m=BigInt(power),numer=2n*BigInt(rn),denom=3n*BigInt(rd),
   ratioN=numer*(t+3n)**m,ratioD=denom*t**m;
  if(ratioN>=ratioD)throw Error('outer tail series is not decreasing');
  return up(M*t**m*numer**k*ratioD,denom**k*(ratioD-ratioN));
 }
 const cuts=[-1,0,3,7,46,96,128,192,256,384,512,1024,2048],spectra=[];
 for(const [rn,rd] of [[1,1],[129,128],[65,64],[1017,1000]]){
  const rN=BigInt(rn),rD=BigInt(rd);let r=scale;const radius=[];
  for(let k=0;k<=N;k++){radius.push(r);r=up(r*rN,rD);}
  const groups=cuts.map(cut=>{const l1=[],H=[];
   for(let m=0;m<=4;m++){let total=0n,square=0n;
    for(let k=Math.max(0,cut+1);k<=N;k++){
     const v=up(out[k]*radius[k],scale);total+=v*BigInt(1+3*k)**BigInt(m);
     square+=BigInt(1+9*k*k)**BigInt(m)*v*v*(k?1n:2n);
    }
    const high=tail(N,m,rn,rd);
    l1.push(hiDouble(total+high));H.push(hiDouble(root(square/2n)+1n+high));
   }
   return {above:cut,wiener:l1,sobolev:H};
  });
  spectra.push({radius:[rn,rd],groups});
 }
 const selected=Object.fromEntries([0,1,46,96,128,192,256,384,512,1024,2048].map(k=>[String(k),hiDouble(out[k])]));
 return {status:'Physical Fourier norms of the complete R497 residual, including the material tail at every radial time',physicalAngle:'phi=3theta',warpBinary64:.43,cap:N,dyadicPrecision:Number(precision),
  generatorRows:a.length,perCoefficientQ512:out.map(x=>x.toString()),finalTransferRadiusQ512:E.toString(),selected,spectra};
}
function exactMaterialDerivativeGram(rec,maxOrder=6){
 const U=rec.parts.residual.coefficientwiseWholeRadialBounds.map(fromDouble),[p,shift]=binary64(.43),b=1n<<shift,
  den=b*b-p*p,J0=b*b+p*p,J1=p*b,n=U.length-1;
 const absGram=[];let zero=0n;const ap=[scale];for(let k=1;k<=2*n;k++)ap.push(up(ap[k-1]*p,b));
 for(let j=0;j<=n;j++)for(let k=0;k<=j;k++){
  const g=(ap[j-k]+ap[j+k]+1n)>>1n;zero+=up(U[j]*U[k]*g*(j===k?1n:2n),scale*scale);
 }
 absGram.push(zero);
 let rows=Array.from({length:n+1},(_,j)=>j?new Map([[-j,1n],[j,1n]]):new Map([[0,2n]]));
 for(let m=1;m<=maxOrder;m++){
  let num=0n;
  for(let j=0;j<=n;j++)for(let k=Math.max(0,j-2*m+1);k<=j;k++){
   let total=0n;for(const [i,v] of rows[j])for(let h=i-1;h<=i+1;h++){
    const w=rows[k].get(h);if(w)total+=BigInt(i*h)*v*w*(h===i?J0:J1);
   }
   num+=9n*mag(total)*U[j]*U[k]*(j===k?1n:2n);
  }
  absGram.push(up(num,4n*den**BigInt(2*m-1)*scale));
  rows=rows.map(row=>{const next=new Map();for(const [i,v] of row)for(let k=i-1;k<=i+1;k++)next.set(k,(next.get(k)??0n)+3n*BigInt(i)*v*(k===i?J0:J1));return next;});
 }
 const derivatives=absGram.map(g=>hiDouble(root(g*scale)+1n)),sobolev=absGram.map((_,j)=>{let bin=1n,total=0n;for(let i=0;i<=j;i++){total+=bin*absGram[i];if(i<j)bin=bin*BigInt(j-i)/BigInt(i+1);}return hiDouble(root(total*scale)+1n);});
 return {derivatives,sobolev};
}
function densityResidual(rec){
 const f=rec.parts.residual,terms=f.coefficientwiseWholeRadialBounds.map(fromDouble),[p,s]=binary64(.43),d=1n<<s,r=1017n,t=1000n;
 const numerator=r*d-t*p,denominator=t*d-r*p;
 let H=0n,J=0n;
 for(let j=terms.length-1;j>=0;j--){H=terms[j]+up(H*numerator,denominator);J=terms[j]+up(J*denominator,numerator);}
 const stripF=(H+J+1n)>>1n,stripN=up(stripF*234n,100n);
 const cutoff=[46,96,192,256,384,512,1024,2048,4096];
 const tails=cutoff.map(k0=>{
  const k=BigInt(k0+1),norms=[];
  for(let m=0n;m<=3n;m++){
   let j=k;
   while(t*(1n+3n*(j+1n))**m>r*(1n+3n*j)**m)j++;
   const z=up(1415n*stripN*(1n+3n*j)**m*t**j,1000n*r**j);
   norms.push(hiDouble(z));
  }
  return {above:k0,sobolev:norms};
 });
 return {materialAnnularRadius:[1017,1000],stripF:hiDouble(stripF),stripFOverWThreeHalves:hiDouble(stripN),tails};
}

/** The radial time measure is d tau and the angular measure is the normalized material average. */
export function pricePhysicalForcing(rec){
 const material=materialResidual(rec),gram=exactMaterialDerivativeGram(rec),density=densityResidual(rec);
 const supF=fromDouble(gram.derivatives[0]),integral=fromDouble(rec.parts.residual.radialIntegral),
  rootL2=2n*(root(supF*integral)+1n),area=up(rootL2*2966n,1000n);
 const selected=material.spectra[0].groups.filter(x=>[-1,46,96,192,256,384,512,1024,2048].includes(x.above))
  .map(x=>({above:x.above,wienerOrder0:x.wiener[0],sobolevOrder1:x.sobolev[1],sobolevOrder2:x.sobolev[2]}));
 return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
  rawMaterialHarmonics:material.perCoefficientQ512,wholeMaterialF:gram,selectedPhysicalFTails:selected,
  physicalDensity:density,normL2TauNormalizedTheta:hiDouble(rootL2),normAreaDensityL2TauNormalizedTheta:hiDouble(area)};
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
 const here = name => new URL('2026-12-06-e68bc6c3-' + name, import.meta.url);
 const input = readFileSync(here('R487-continuous-physical-residual-receipt.json'));
 const hash = (algorithm, ...chunks) => {
  const digest = createHash(algorithm);
  for (const chunk of chunks) digest.update(chunk);
  return digest.digest('hex');
 };
 const sourceReceiptBlob = hash('sha1', 'blob ' + input.length + '\0', input);
 if (sourceReceiptBlob !== 'b41f7a62f9d789ecb7581208cd2df6ce656cb2d3') throw Error('different R497 coefficient receipt');
 const { rawMaterialHarmonics, ...summary } = pricePhysicalForcing(JSON.parse(input));
 const result = { sourceReceiptBlob, fixedPointMaterialEnvelopeSha256: hash('sha256', JSON.stringify(rawMaterialHarmonics)), ...summary };
 const expected = JSON.parse(readFileSync(here('R497-complete-physical-forcing-receipt.json')));
 if (JSON.stringify(result) !== JSON.stringify(expected)) throw Error('physical norm receipt differs');
 console.log(JSON.stringify(result, null, 2));
}
