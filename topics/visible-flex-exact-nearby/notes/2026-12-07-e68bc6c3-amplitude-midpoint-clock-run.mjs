import {readFileSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {weightedCircleLaurent} from './2026-12-06-e68bc6c3-amplitude-compressed-weighted-laurent-model.mjs';
import {directedMaterialFlow} from './2026-12-06-e68bc6c3-amplitude-physical-parameter-material-sweep.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,absTop,ex,sub,mul,div,cd,fd,max,upper}=pairedFieldPrimitives();
const dir=resolve(process.argv[2]),meta=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-cache-artifact.json',import.meta.url)));
const P=readVerifiedPhysicalCache(resolve(dir,'physical-input.v8'),meta.fileSha256);
const R=P.makeRuntime();
const options={strip:'.018',angularModes:144,timeDegree:7,rootModes:112,goal:'0.000000009',iterations:2,refine:1,nominalCFL:1.15,
  primitiveTolerance:'1e-14',anchoredScalar:true,withTangent:false,parameterRadius:'0.00000000008959390'};
const T=weightedCircleLaurent({strip:options.strip,order:options.timeDegree+2,minimumProductWidth:options.angularModes,compression:'0.00000000000000000008'});
const cuts=[ONE/2n,0n],finite={},prices={},base='2026-12-07-e68bc6c3-amplitude-midpoint-clock';
const hash=s=>createHash('sha256').update(s).digest('hex'),cup=(u,v)=>cd(u*v,ONE),lo=x=>Number(x)/Number(ONE)*(1-2**-46);
const warp=absTop(as(R.state.warp)),ar=cup(warp,T.weight(1));let pow=ONE;
for(let j=0;j<=options.angularModes;j++)pow=cup(pow,ar);
const northTail=cd(2n*pow*ONE,BigInt(options.angularModes+1)*(ONE-ar));
const out=resolve(dir,base+'-receipt.json'),start=Date.now();
function write(record){const data={run:process.env.GITHUB_RUN_ID??null,state:P.stateSha256,clock:P.timesSha256,
 fileSha256:P.fileSha256,artifactSource:meta.artifactId,seconds:(Date.now()-start)/1000,options,prices,...record};
 writeFileSync(out+'.new',JSON.stringify(data,null,2)+'\n');renameSync(out+'.new',out);}
function capture(s,coeff,h){
 const tag=s===0n?'south':'middle',f=coeff.map(a=>Number((a[0]+a[1])>>1n)/Number(ONE));
 let fee=0n;for(let k=0;k<f.length;k++)fee+=(k<2?1n:2n)*cup(absTop(sub(coeff[k],as(f[k]))),T.weight(k>>1));
 const E=h.sum+h.fullGap+northTail+fee,D=h.upperY,m=h.lower;
 const width=fd(999n*ONE*(fd(m*I(options.strip)[0],ONE)-E),1000n*max(ONE,D));
 if(width<=0n)throw Error('material comparison has no complex starting strip');
 const der=[];let last=E;for(let k=1;k<=3;k++){last=cd(BigInt(k)*last*ONE,width);der.push(upper(last));}
 const bytes=JSON.stringify(f),file=base+'-'+tag+'-finite.json';
 writeFileSync(resolve(dir,file),bytes);
 finite[tag]=file;prices[tag]={coordinate:'normalized physical north x as a lift in material Mobius y',
  section:s===0n?'south physical turn':'exact material cubic s=1/2',finiteFileSha256:hash(bytes),binary64RoundFee:upper(fee),
  initialTail:upper(northTail),accumulatedResidual:upper(h.sum),physicalClockGapsFee:upper(h.fullGap),trueMinusFinite:upper(E),
  finiteRealDerivativeLower:lo(m),finiteDerivativeUpper:upper(D),trueMinusFiniteMaterialHalfStripLower:lo(width),
  realTrueMinusFiniteDerivatives:der,previousAccepted:h.layers};
 write({complete:false,status:'new exact material section saved',finite});
}
let marker=0;
write({complete:false,status:'starting two physical sections on one true constant interval'});
try{
 const flow=directedMaterialFlow(R,P.metricData,T,resolve(dir,'middle-packets'),{...options,physicalSections:{cuts,save:capture},
  onProgress:q=>{if(q.parents!=null&&q.parents>=marker+250){marker=q.parents;write({complete:false,status:'continuing section enclosure',finite,progress:q});console.log(JSON.stringify(q));}}});
 if(!prices.south||!prices.middle)throw Error('both cuts are required');
 write({complete:true,status:'both pointwise angular clock sections enclosed',finite,parents:flow.summary.physicalParents,
  cells:flow.summary.materialCells,depth:flow.summary.maximumDepth,gap:flow.summary.gapWidth});
 console.log(JSON.stringify(prices));
}catch(e){write({complete:false,status:'new dual-section observer stopped',error:String(e),finite});throw e;}
