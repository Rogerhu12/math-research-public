import {I,ONE,add,sub,sym,mul,div,rat,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';

function halfGammaIntegral(p){
 // Integral y^(p-1) exp(-y^3) over [0,3], plus an explicit tail to infinity.
 let factorial=1n,lo=0n,hi=0n,positiveExp=[0n,0n];
 for(let j=0n;j<=128n;j++){
  if(j)factorial*=j;
  positiveExp=add(positiveExp,rat(27n**j,factorial));
  const power=3n*j+BigInt(p),num=3n**power,den=power*factorial,term=rat(num,den);
  const oriented=j%2n?[-term[1],-term[0]]:term;
  hi+=oriented[1];
  if(j<128n)lo+=oriented[0];
 }
 if(positiveExp[0]<=I('1e11')[1])throw Error('exponential tail proof');
 hi+=rat(1n,100000000000n*3n**BigInt(4-p))[1];
 return [lo,hi];
}
function cube(x){return mul(mul(x,x),x);}
function positiveCubeRoot(a){
 function lower(target){
  let lo=0n,hi=ONE;while(hi**3n<=target*ONE**2n)hi*=2n;
  while(hi-lo>1n){const m=(lo+hi)>>1n;if(m**3n<=target*ONE**2n)lo=m;else hi=m;}
  return lo;
 }
 return [lower(a[0]),lower(a[1])+1n];
}
export function turningLinearizationPrice(data,roots){
 const M=directedR487Metric(data,{eta:roots.eta,lambda:roots.lambdaMetric,order:1});
 const gamma1=halfGammaIntegral(1),gamma2=halfGammaIntegral(2);
 const AiCube=mul(I(3),cube(div(gamma2,gamma1))),prices=[];
 const complete=[[['448.2172','449.6350'],['811.2862','813.4337']],[['282.8950','291.1730'],['467.1958','475.7703']]];
 for(let side=0;side<2;side++){
  const R=roots.roots[side],root=[BigInt(R.lowerQ160),BigInt(R.upperQ160)],slope0=R.kTaylor1Through6Q160[0].map(BigInt);
  const slope=side?slope0:[-slope0[1],-slope0[0]],pointRatios=[];
  for(const h of ['.0005','.001','.002','.003','.004','.006','.01']){
   const dt=I(h),t=sub(side?add(root,dt):sub(root,dt),M.southJoin),value=M.evaluate(t,I(1),t),
    k=add(value.k[0],sym(value.kError)),ratio=div(k,mul(slope,dt));
   pointRatios.push({distance:h,curvatureRatio:toFloat(ratio)});
  }
  const orders=[3360,8192].map((n,i)=>{
   const airy=positiveCubeRoot(mul(mul(AiCube,I(n*n)),slope)),range=complete[side][i],dirichlet=[I(range[0])[0],I(range[1])[1]];
   return {nu:n,linearAiry:toFloat(airy),wholeR498SpectralEnvelopes:range,ratioToLinearAiry:toFloat(div(dirichlet,airy))};
  });
  const northSubspaces=side?[[3360,3600],[8192,8500]].map(([left,right],i)=>{
   const ymax=positiveCubeRoot(mul(mul(AiCube,I(right*right)),slope));
   const lower=I(complete[1][i][0]),qmin=I('.1465'),width=sub(I(right-left),I('24.84'));
   const minDimension=Number(div(mul(qmin,width),I(3))[0]/ONE);
   return {interval:[left,right],minDimension,minimumFactor:toFloat(div(lower,ymax))[0]};
  }):[];
  prices.push({side,pointRatios,orders,northSubspaces});
 }
 return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',rootReceipt:'R487-final-physical-turning-circles-receipt.json',airyConstant:toFloat(positiveCubeRoot(AiCube)),prices};
}

if(typeof process!=='undefined'&&process.argv[1]){
 const {pathToFileURL}=await import('node:url');
 if(import.meta.url===pathToFileURL(process.argv[1]).href){
  const {readFile}=await import('node:fs/promises');
  const get=async name=>JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-'+name,import.meta.url),'utf8'));
  const result=turningLinearizationPrice(await get('amplitude-frozen-conformal-metric-data.json'),await get('R487-final-physical-turning-circles-receipt.json'));
  const expected=await get('R498-finite-frequency-polar-Airy-comparison-receipt.json');
  if(JSON.stringify(result)!==JSON.stringify(expected))throw Error('different polar Airy comparison');
  console.log(JSON.stringify(result,null,2));
 }
}
