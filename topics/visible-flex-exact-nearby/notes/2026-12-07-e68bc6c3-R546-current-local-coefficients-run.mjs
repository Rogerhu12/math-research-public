import {readFileSync,writeFileSync,renameSync,mkdirSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {priceCurrentPrincipalCapTransfer} from './2026-12-07-e68bc6c3-R546-current-principal-cap.mjs';
import {priceCurrentTurningLiouville} from './2026-12-07-e68bc6c3-R546-current-turning-liouville.mjs';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,mul,sub,div,sqrt,scale}=A;
const input=process.argv[2],output=process.argv[3];
if(!input||!output)throw Error('cache and output directories are required');
const read=x=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+x+'.json',import.meta.url),'utf8'));
const metadata=read('R487-final-physical-cache-artifact');
const cache=readVerifiedPhysicalCache(join(input,'physical-input.v8'),metadata.fileSha256);
const runtime=cache.makeRuntime(),roots=read('R487-final-physical-turning-circles-receipt');
const oldMean=read('R487-low-schur-optical-row-prices-receipt');
const ew=I('7.012482e-11'),ec=I('1.006e-9'),wmin=I('.631575'),bmin=I('.38823');
const upperRatio=mul(A.add(U,div(ec,bmin)),sqrt(div(U,sub(U,div(ew,wmin)))));
const lowerRatio=div(sub(U,div(ec,bmin)),sqrt(A.add(U,div(ew,wmin))));
const oldQ160=[["1471738349464636967830807966386974586115997177824","1471738349464839319171756267459843686384040200008"],["1343890795043574389247461978878957363614841236973","1343890795043769206910780042156194882774702857302"]];
const newQ160=oldQ160.map(row=>{const a=row.map(BigInt);return [mul(a,lowerRatio)[0],mul(a,upperRatio)[1]];});
const q0=newQ160.map(A.toFloat);
for(let s=0;s<2;s++)if(!(I(oldMean.q0[s][0])[1]<newQ160[s][0]&&newQ160[s][1]<I(oldMean.q0[s][1])[0]))throw Error('current physical mean escaped existing wide box');
const mean={identity:roots.stateSha256,q0};
mkdirSync(output,{recursive:true});
const prefix='2026-12-07-e68bc6c3-R546-';
function save(name,o){const path=join(output,prefix+name+'.json');writeFileSync(path+'.tmp',JSON.stringify(o,null,2)+'\n');renameSync(path+'.tmp',path);}
const principal=priceCurrentPrincipalCapTransfer(runtime,cache.metricData,roots,mean,1024,256);
principal.clock=cache.timesSha256;
save('current-principal-cap-receipt',principal);
const liouville=priceCurrentTurningLiouville(runtime,cache.metricData,roots,mean,2048);
liouville.clock=cache.timesSha256;
save('current-turning-liouville-receipt',liouville);
const Q=1n<<128n,ceil=(a,b)=>(a+b-1n)/b;
const q=x=>I(x)[0]/(1n<<32n);
const abs=r=>BigInt(r[1])>-BigInt(r[0])?BigInt(r[1]):-BigInt(r[0]);
const tests=[];
function gate(name,value,bound){tests.push({name,valueQ128:String(value),strictBound:bound,pass:value<q(bound)});}
for(let s=0;s<2;s++){
 const side=s?'north':'south',r=principal.sides[s],z=liouville.bounds[s].integer;
 for(const [key,bound] of [['potential',s?'1.297':'2.520'],['derivative',s?'4.644':'8.764'],['logSlope',s?'.635':'1.404']])
  gate(side+'.'+key,BigInt(z[key]),bound);
 for(const tag of ['a','d'])for(let k=2;k<=4;k++)
  gate(side+'.'+tag+'.derivative'+k,abs(r.rootDerivativesPhiQ128[tag][k]),(s?['.615','5.57','47']:['.804','17.73','520'])[k-2]);
 gate(side+'.A1minusD1',abs(r.rootDerivativesPhiQ128.difference[0]),s?'.0483':'.0189');
 for(const tag of ['a','d'])
  gate(side+'.full006.'+tag,BigInt(r.collars[2].rates[tag][1]),s?(tag==='a'?'54':'78'):(tag==='a'?'103':'99'));
 if(s)for(const tag of ['a','d'])
  gate(side+'.inner001.'+tag,BigInt(r.collars[0].rates[tag][1]),tag==='a'?'14':'21');
}
const receipt={status:'Complete current q_m physical root and near-collar enclosures; all angles and every radial piece',
 baseState:roots.stateSha256,clock:cache.timesSha256,physicalDegree:21,rawRadialDerivativeUpper:[I('2.849424e-12'),mul(I('1.723'),I('2.047814e-11')),A.add(mul(mul(I('1.723'),I('1.723')),I('1.006e-9')),mul(I('1.723'),I('2.047814e-11'))),I('.000141')].map(x=>A.toFloat(x)[1]),
 addedControlsZeroOnWholePositiveRegions:true,currentMeanQ0:q0,currentMeanQ160:newQ160.map(x=>x.map(String)),
 originalWideQ0EnclosuresContainCurrentMeans:true,requestedCurrentRoundedBoundsAllPass:tests.every(t=>t.pass),tests,
 scope:'These are actual current local coefficients and Liouville bounds. R542 and R544 give complete far-cap and raw interfaces; numerical all-order tails remain separate.'};
save('current-local-coefficients-receipt',receipt);
console.log(JSON.stringify({status:receipt.status,currentRoundedBoundsAllPass:receipt.requestedCurrentRoundedBoundsAllPass,failed:tests.filter(t=>!t.pass)}));
