// Reprice each ordered physical rectangle with the two actual root impulse multipliers.
// Usage: node this-file.mjs <original cap/three-arm directory> <lower forms> <impulse JSON> <output>
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {capRectangle,capData,capLift} from './2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs';
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {mkdtempSync,rmSync} from 'node:fs';

const [caps,lowerPath,derivativePath,output]=process.argv.slice(2);
if(!output)throw Error('missing two physical inputs, cap directory or output');
const starts=[30000,35000,40000,45000,64000,68500,75000,524288,268435456];
const cell=process.argv[6];
if(!cell){
 const dir=mkdtempSync(join(tmpdir(),'e68-eleven-cell-'));
 const upper=[];
 try{
  for(let i=0;i<8;i++){
   const row=[];
   for(let j=0;j<8;j++){
    if(Math.min(i,j)>=6){row.push(null);continue;}
    const path=join(dir,i+'-'+j+'.json'),args=[fileURLToPath(import.meta.url),caps,lowerPath,derivativePath,path,i+','+j];
    const run=spawnSync(process.execPath,args,{stdio:'inherit'});
    if(run.status!==0)throw Error('failed physical rectangle '+i+','+j+' '+run.signal);
    row.push(JSON.parse(readFileSync(path)));
   }
   upper.push(row);
  }
  writeFileSync(output,JSON.stringify({starts,upper})+'\n');
 }finally{rmSync(dir,{recursive:true,force:true});}
 process.exit(0);
}
const sha=b=>createHash('sha256').update(b).digest('hex');
function checked(file,expected){
 const bytes=readFileSync(file);
 if(sha(bytes)!==expected)throw Error('different physical receipt '+file);
 return JSON.parse(bytes);
}
function swap(src,old,fresh){
 if(src.split(old).length!==2)throw Error('unmatched original source section '+old);
 return src.replace(old,fresh);
}
function part(src,first,last){
 const i=src.indexOf(first),j=src.indexOf(last,i);
 if(i<0||j<=i)throw Error('absent source section '+first);
 return src.slice(i,j);
}
function pinned(name,expected){
 const b=readFileSync(new URL(name,import.meta.url));
 const id=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
 if(id!==expected)throw Error(name);
 let s=b.toString();
 if(name.endsWith('-simultaneous-physical-signed-block.mjs')){
  s=swap(s,"price('1.6e11'","price('2013500000'");
  s=swap(s,"price('1.15e9'","price('14163000'");
 }
 if(name.endsWith('-the-joint-material-and-optical-exterior.mjs')){
  s=swap(s,'prior.single.length!==46','prior.single.length!==64');
  const marker="old.slice(old.indexOf('const X=prod('),old.indexOf('const capSquares='))";
  s=swap(s,marker,marker+`.replace('2150), Y=prod','1718), Y=prod').replace("'1.21582',8827)","'1.21582',3976)").replace("'1.21582',1902)","'1.21582',522)")`);
 }
 return s;
}
const prefix='2026-12-09-e68bc6c3-';
const lower=checked(lowerPath,'1913aa4ed86afb0b63304a3d7acb2c3813f7097351fa629c1eae2c4d680e297f');
const impulses=checked(derivativePath,'4d0ab04180fdd17fd645f4abd92bf65b3b4e9fbbcbb2fa3805d5b405387deb2f');
const derivativeBounds=[[5.485,4257],[.604,893]];
for(let side=0;side<2;side++){
 const p=impulses.endpoints[side],b=derivativeBounds[side];
 if(p.side!==side||p.arcs!==1024||!(p.m1<b[0]&&p.m2<b[1]))throw Error('root impulse derivatives');
}
function capInput(path,expected){
 const record=checked(path,expected);
 if(path.endsWith('two-complete-cap-price-tables.json')){
  if(record.single.length!==46||lower.single.length!==18)throw Error('two complete cap tables');
  record.single=[...record.single,...lower.single];
 }
 return record;
}
let ms=pinned(prefix+'R634-material-cap-reactions.mjs','a38eeb46ab96d55f05f6cc90edbdcd450a8ecbf1');
ms=part(ms,'const {I,U,Z,sq','const sha=').replaceAll('export ','');
ms=swap(ms,'function uniformPrimitive(j,sm,sc){','function uniformPrimitive(j,sm,sc,side){');
ms=swap(ms,"const key=j+'/'+sm[1]+'/'+sc[1]","const key=side+'/'+j+'/'+sm[1]+'/'+sc[1]");
ms=swap(ms,'uniformPrimitive(j,w,analytic);','uniformPrimitive(j,w,analytic,side);');
ms=swap(ms,'const a=min(sm,prod(two,sc,decay(j-h+1)));',`const gap=j-h+1;
  const old=min(sm,prod(two,sc,decay(gap)));
  const a=sc[1]===I(3)[1]?min(old,prod(two,derivativeTail(side,gap))):old;`);
ms=swap(ms,'const mean=min(sm,prod(two,sc,decay(j)));',`const old=min(sm,prod(two,sc,decay(j)));
 const mean=j&&sc[1]===I(3)[1]?min(old,derivativeTail(side,j)):old;`);
function derivativeTail(side,gap){
 const [a,b]=derivativeBounds[side],n=BigInt(gap);
 const x=A.div(A.I(String(a)),A.I(n)),y=A.div(A.I(b),A.I(n*n));
 return x[1]<y[1]?x:y;
}
const material=Function('A','derivativeTail',ms+';return {materialLaunch,rayPair};')(A,derivativeTail);
const flatName=prefix+'R634-two-strong-midpoint-and-flat-histories.mjs';
const flat=readFileSync(new URL(flatName,import.meta.url));
if(sha(flat)!=='890c78358b477578a31e9b7da3e7c235d09338d7e4cedeb3d715e02939afa95b')throw Error(flatName);
let ds=part(flat.toString(),'const {I,U,Z','if(process.argv[1]').replaceAll('export ','');
for(const [a,b] of [["product('1.21582',1902)","product('1.21582',522)"],
 ["product('1.21582',8827)","product('1.21582',3976)"],["candidate('2.25e8'","candidate('2815000'"],
 ["candidate('6e7'","candidate('780600'"]])ds=swap(ds,a,b);
const direct=Function('A',ds+';return directOrdered;')(A);
const ename=prefix+'R634-complete-eight-group-midpoint-exterior.mjs',eb=readFileSync(new URL(ename,import.meta.url));
if(sha(eb)!=='74a025c8f0433969a938ba7ac059ed0df28609862afdcb248ed948afa07b72ad')throw Error(ename);
let es=part(eb.toString(),'function swap','const old=api.workingPrices');
es=swap(es,'24576,30000,32768,35000,38000','24576,26000,27000,28000,29000,30000,31000,32000,32768,33000,34000,35000,36000,37000,38000');
es=swap(es,'return {workingPrices,pair,retainedArm,certify,enumerate};',
 'return {retainedArm,localBands,arm,finiteOne,repeat:(a,b)=>original.middle.repeat(edges(a),edges(b))};');
const api=Function('A','capRectangle','capData','capLift','materialLaunch','rayPair','directOrdered','loadPin','readInput','process',es+';return api;')(
 A,capRectangle,capData,capLift,material.materialLaunch,material.rayPair,direct,pinned,capInput,{argv:['','',caps]});

function twiceReflected(J,K,V,T){
 const n=api.localBands(J,K)[1],s=api.localBands(V,T)[0];
 function prepare(side,lo,hi,x){
  const cuts=[...new Set([...x.cuts[0],...x.cuts[1],lo,hi+1,x.end])].sort((a,b)=>a-b);
  return cuts.slice(0,-1).map((l,i)=>{
   const h=cuts[i+1]-1;
   return {l,h,fee:api.arm(side,lo,hi,l,h),impulse:material.materialLaunch(side,l,h)};
  });
 }
 const north=prepare(1,J,K,n),south=prepare(0,V,T,s);
 let total=A.Z;
 for(const a of north)for(const b of south){
  const p=Math.max(1,a.l),q=Math.max(1,b.l);
  const means=(a.l<1024?100:1)*(b.l<1024?100:1);
  const common=a.h>=b.l&&b.h>=a.l;
  const free=common?A.scale(A.U,means,Math.max(p,q)):A.Z;
  const history=A.add(A.I(6000),A.scale(api.repeat(a.l,b.l),3));
  const wave=A.add(free,A.scale(history,means,BigInt(p)*BigInt(q)));
  const physical=material.rayPair(a.impulse,b.impulse);
  const use=physical[1]<wave[1]?physical:wave;
  total=A.add(total,A.mul(A.mul(a.fee,b.fee),use));
 }
 const tail=[A.I('1e-25'),A.I('1e-25')];
 total=A.add(total,A.add(material.rayPair(n.state,tail),material.rayPair(tail,s.state)));
 const separate=material.rayPair(n.state,s.state);
 return separate[1]<total[1]?separate:total;
}
const [i,j]=cell.split(',').map(Number);
if(![i,j].every(n=>Number.isInteger(n)&&0<=n&&n<8)||Math.min(i,j)>=6)throw Error(cell);
{
  const J=starts[i],K=starts[i+1]-1,V=starts[j],T=starts[j+1]-1;
  let charge;
  if(Math.max(i,j)<6){
   charge=[api.finiteOne(1,J,K,V,T),api.finiteOne(0,V,T,J,K),api.repeat(J,V),twiceReflected(J,K,V,T)].reduce(A.add);
  }else if(i>=6)charge=api.retainedArm(V,T,J,K,true);
  else charge=api.retainedArm(J,K,V,T,false);
  writeFileSync(output,JSON.stringify(String(charge[1]))+'\n');
}
