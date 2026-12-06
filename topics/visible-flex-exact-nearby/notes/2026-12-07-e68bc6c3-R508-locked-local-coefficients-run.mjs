import {readFileSync,writeFileSync,renameSync,mkdirSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {pricePrincipalCapTransfer} from './2026-12-07-e68bc6c3-R508-locked-principal-cap.mjs';
import {priceTurningLiouville} from './2026-12-07-e68bc6c3-R508-locked-turning-liouville.mjs';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,mul,sub,div,sqrt,scale}=A;
const input=process.argv[2],output=process.argv[3];
if(!input||!output)throw Error('cache and output directories are required');
const read=x=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+x+'.json',import.meta.url),'utf8'));
const metadata=read('R487-final-physical-cache-artifact');
const cache=readVerifiedPhysicalCache(join(input,'physical-input.v8'),metadata.fileSha256);
const runtime=cache.makeRuntime(),roots=read('R487-final-physical-turning-circles-receipt');
const mean=read('R487-low-schur-optical-row-prices-receipt');
const c=I('8.959390e-11'),ratio=sqrt(div(U,sub(U,div(scale(c,2),I('.631575')))));
const narrow=[['1.0070042426722345','1.0070042426723733'],['.9195273961498135','.919527396149947']];
for(let s=0;s<2;s++){
 const lo=div(I(narrow[s][0]),ratio),hi=mul(I(narrow[s][1]),ratio);
 if(!(I(mean.q0[s][0])[1]<lo[0]&&hi[1]<I(mean.q0[s][1])[0]))throw Error('old mean enclosure does not cover the locked one');
}
const southDistance=BigInt(roots.roots[0].lowerQ160)-BigInt(roots.southJoinQ160[1])-I('.0625')[1];
if(southDistance<=I('-.05')[1])throw Error('the positive control meets a local collar');
mkdirSync(output,{recursive:true});
const prefix='2026-12-07-e68bc6c3-R508-';
function save(name,o){const path=join(output,prefix+name+'.json');writeFileSync(path+'.tmp',JSON.stringify(o,null,2)+'\n');renameSync(path+'.tmp',path);}
const principal=pricePrincipalCapTransfer(runtime,cache.metricData,roots,mean,1024,256);
principal.clock=cache.timesSha256;
save('locked-principal-cap-receipt',principal);
const liouville=priceTurningLiouville(runtime,cache.metricData,roots,mean,2048);
liouville.clock=cache.timesSha256;
save('locked-turning-liouville-receipt',liouville);
const Q=1n<<128n,ceil=(a,b)=>(a+b-1n)/b;
const q=x=>{const v=I(x);return ceil(v[1],1n<<32n);};
const abs=r=>BigInt(r[1])>-BigInt(r[0])?BigInt(r[1]):-BigInt(r[0]);
const tests=[];
function gate(name,value,bound){tests.push({name,valueQ128:String(value),strictBound:bound,pass:value<q(bound)});}
for(let s=0;s<2;s++){
 const side=s?'north':'south',r=principal.sides[s],z=liouville.bounds[s].integer;
 for(const [key,bound] of [['potential',s?'1.295743':'2.519494'],['derivative',s?'4.641698':'8.762848'],['logSlope',s?'.634198':'1.403247']])
  gate(side+'.'+key,BigInt(z[key]),bound);
 for(const tag of ['a','d'])for(let k=2;k<=4;k++)
  gate(side+'.'+tag+'.derivative'+k,abs(r.rootDerivativesPhiQ128[tag][k]),(s?['.613','5.555','46.475']:['.802','17.711','519.309'])[k-2]);
 gate(side+'.A1minusD1',abs(r.rootDerivativesPhiQ128.difference[0]),s?'.0482':'.0188');
 for(const tag of ['a','d'])
  gate(side+'.full006.'+tag,BigInt(r.collars[2].rates[tag][1]),s?(tag==='a'?'52.532':'76.472'):(tag==='a'?'102.203':'98.372'));
 if(s)for(const tag of ['a','d'])
  gate(side+'.inner001.'+tag,BigInt(r.collars[0].rates[tag][1]),tag==='a'?'13.754':'20.079');
}
const receipt={status:'Completed new physical-parameter root and near-collar enclosures without recomputing the frozen trial',
 state:roots.stateSha256,clock:cache.timesSha256,physicalConstantAbsolute:'8.959390e-11',
 positiveControlAbsolute:'7.860204e-10',positiveControlZeroOnBothLocalCollars:true,
 originalWideQ0EnclosuresContainLockedMeans:true,requestedOldRoundedBoundsAllPass:tests.every(t=>t.pass),tests,
 scope:'These are local coefficients and Liouville bounds; the complete cap tail and raw/natural seam are separate.'};
save('locked-local-coefficients-receipt',receipt);
console.log(JSON.stringify({status:receipt.status,oldRoundedBoundsAllPass:receipt.requestedOldRoundedBoundsAllPass,failed:tests.filter(t=>!t.pass)}));
