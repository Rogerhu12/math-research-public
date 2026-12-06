import {I,U,scale,div,sub,add,mul,sq,exp,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const EPS=2**-50,TINY=1e-299,up=x=>x+EPS*Math.abs(x)+TINY;
const addUp=(a,b)=>up(a+b),mulUp=(a,b)=>up(a*b);
function meanSquare(p,radius){
 let sum=0,absSum=0,absMean=0,terms=0;
 for(let a=0;a<p.length;a++){
  absMean=addUp(absMean,up(Math.abs(p[a])/(a+1)));
  for(let b=0;b<=a;b++){
   if((a+b)%2)continue;
   const z=p[a]*p[b]*(a===b?1:2)/(a+b+1);sum+=z;absSum=addUp(absSum,Math.abs(z));terms++;
  }
 }
 const exactUpper=up(sum+addUp(mulUp(8*(terms+1)*EPS,absSum),TINY));
 return addUp(Math.max(0,exactUpper),mulUp(radius,addUp(2*absMean,radius)));
}
/* df[k] is the already generated size-N physical DFT of a temporal power
 * in the normalized angular coordinate. meanError bounds its sample error
 * after summing all temporal powers and before the physical DFT.
 * The density is the actual even Gauss source w^2 F / W^(3/2). */
export function makeCompleteSignedBodyTail(endTime,{fftSize=1024,lastMode=511,cuts=[7,46],strip='.017',densityBound='.0000002'}={}){
 if(!(endTime>0)||!Number.isFinite(endTime)||!Number.isInteger(fftSize)||lastMode>=fftSize/2||!Number.isInteger(lastMode)||!cuts.length||cuts.some(x=>!Number.isInteger(x)||x<0||x>=lastMode))throw Error('invalid physical Fourier tail');
 const cutSet=new Set(cuts),s=I(strip),M=I(densityBound),den=sub(U,exp(scale(s,-fftSize))),first=Math.min(...cuts)+1,
  alias=new Float64Array(lastMode+1),totals=new Map(cuts.map(c=>[c,0])),left=new Map(),right=new Map(),gap=lastMode+1;
 if(s[0]<=0n||M[0]<=0n)throw Error('positive actual analytic strip and height required');
 for(let j=first;j<=lastMode;j++)alias[j]=toFloat(div(mul(M,add(exp(scale(s,-fftSize+j)),exp(scale(s,-fftSize-j)))),den))[1];
 const tail=toFloat(div(mul(scale(sq(M),2),exp(scale(s,-2*gap))),mul(I(1+9*gap*gap),sub(U,exp(scale(s,-2))))))[1];
 let leaves=0,maxRadius=0;
 function register(l,r){
  if(l<0||r>endTime||!(l<r)||left.has(l)||right.has(r))throw Error('invalid signed high forcing leaf');
  const a=right.get(l),b=left.get(r);
  if(a!==undefined){left.delete(a);right.delete(l);l=a;}
  if(b!==undefined){left.delete(r);right.delete(b);r=b;}
  left.set(l,r);right.set(r,l);
 }
 function observe(l,r,df,meanError){
  if(!Array.isArray(df)||!df.length||df.length>16||df.some(z=>z.re?.length!==fftSize||z.er?.length!==fftSize)||!Number.isFinite(meanError)||meanError<0)throw Error('incompatible complete Fourier power array');
  register(l,r);const h=up(r-l),c=new Float64Array(df.length);let energy=tail;
  for(let j=lastMode;j>=first;j--){
   let e=addUp(meanError,alias[j]);
   for(let k=0;k<df.length;k++){c[k]=df[k].re[j];e=addUp(e,df[k].er[j]);}
   maxRadius=Math.max(maxRadius,e);energy=addUp(energy,up(2*meanSquare(c,e)/(1+9*j*j)));
   if(cutSet.has(j-1))totals.set(j-1,addUp(totals.get(j-1),mulUp(h,energy)));
  }
  leaves++;
 }
 function finish(){if(left.size!==1||right.size!==1||left.get(0)!==endTime||!leaves)throw Error('incomplete actual source cylinder');
  const prices=cuts.map(c=>{const x=totals.get(c);if(!Number.isFinite(x))throw Error('nonfinite Fourier source price');return {above:c,weakHighGauss:toFloat(sqrt(I(x)))[1]};});
  return {leaves,fftSize,lastMode,cuts,priceNorm:'normalized L2 of time and angular H^-1, hence physical H1 dual',prices,maximumContinuousMomentRadius:maxRadius,
    beyondLastModeUniformSquare:tail,analyticStrip:strip,analyticSupremum:densityBound,excludes:'polar, KW, and meridional Schur feedback'};
 }
 return {observe,finish};
}
