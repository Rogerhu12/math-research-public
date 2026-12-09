// Assemble the original ordered exterior with a new ordinary interval [45000,63999].
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {capRectangle,capLift,capData} from './2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs';
import {materialLaunch,rayPair} from './2026-12-09-e68bc6c3-R634-material-cap-reactions.mjs';
import {directOrdered} from './2026-12-09-e68bc6c3-R634-two-strong-midpoint-and-flat-histories.mjs';
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {createHash} from 'node:crypto';
const {I,U,ONE,fd,rat,add,mul,div,sqrt,toFloat}=A;
const inputs=process.argv[2],dst=process.argv[3];
if(!inputs||!dst)throw Error('usage: node consumer.mjs prior-cap-directory output-directory');
mkdirSync(dst,{recursive:true});
function loadPin(name,ref){
 const bytes=readFileSync(new URL(name,import.meta.url));
 const hash=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
 if(hash!==ref)throw Error('pinned source changed '+name);
 return bytes.toString();
}
function readInput(path,ref){
 const bytes=readFileSync(path);
 if(createHash('sha256').update(bytes).digest('hex')!==ref)throw Error('upstream artifact changed '+path);
 return JSON.parse(bytes);
}
function swap(s,from,to){
 if(!s.includes(from)||s.indexOf(from)!==s.lastIndexOf(from))throw Error('invalid source section '+from.slice(0,60));
 return s.replace(from,to);
}
const prior='2026-12-09-e68bc6c3-R634-the-joint-material-and-optical-exterior.mjs';
let body=loadPin(prior,'c0bcfe01275a56839502ab987d057a403c5991f1');
body=body.slice(body.indexOf('const {I,U,Z,ONE'),body.indexOf('const csv='));
const b=body.indexOf('const topic=new URL'),e=body.indexOf('const old=pinned');
if(!(b>0&&e>b))throw Error('old source graph');
body=body.slice(0,b)+body.slice(e);
body=swap(body,'esc.set(j,z);return z;', 'z=[...z];z.cutoff=j;esc.set(j,z);return z;');
body=swap(body,'const native=physicalSource.slice',[
 'const oldRepeat=original.middle.repeat;',
 'original.middle.repeat=(a,b)=>{const old=oldRepeat(a,b);',
 ' return a.cutoff>=1024 && b.cutoff>=1024 ? min(old,directBand(a.cutoff,b.cutoff)) : old;};',
 'const native=physicalSource.slice'].join('\n'));
body=swap(body,'i===j&&i<4?2126:0','i===j&&lo[i]<2**28?2126:0');
const lattice=[1024,8192,16384,24576,30000,32768,35000,38000,40000,42000,45000,48000,50000,53000,55000,58000,60000,62000,64000,68500,75000,90000,131072,196608,262144,524288,1048576,2097152,4194304,16777216];
const nested=j=>lattice.filter(k=>k<=j).at(-1);
const records=new Map();
function directBand(a,b){
 const l=nested(Math.min(a,b)),h=nested(Math.max(a,b)),key=l+'/'+h;
 if(!records.has(key))records.set(key,directOrdered(l,h));
 return records.get(key).price;
}
const api=Function('A','capRectangle','capLift','capData','materialLaunch','rayPair','pinned',
 'checked','directBand','process',body+'\nreturn {workingPrices,pair,retainedArm,certify,enumerate};')(
 A,capRectangle,capLift,capData,materialLaunch,rayPair,loadPin,readInput,directBand,process);
const old=api.workingPrices(64000,1),lo=[45000,...old.lo],hi=63999;
const first=api.pair(lo[0],hi,lo[0],hi);
const row=[first],column=[first];
for(let i=0;i<old.lo.length-1;i++){
 const j=old.lo[i],k=old.lo[i+1]-1;
 if(j>=2**28){row.push(I('1e-8'));column.push(I('1e-8'));continue;}
 if(i<2){
  row.push(api.pair(lo[0],hi,j,k));column.push(api.pair(j,k,lo[0],hi));
 }else{
  row.push(api.retainedArm(lo[0],hi,j,k,false));column.push(api.retainedArm(lo[0],hi,j,k,true));
 }
}
const prices=[row,...old.prices.map((r,i)=>[column[i+1],...r])];
const plans=[
 {name:'strong',th:[7400,6628,4354,850,425,99,44],weak:'.070',relative:'.005',
  total:62181,positive:14572,additionalPositive:7095},
 {name:'smaller',th:[7190,6887,4464,850,425,100,38],weak:'.020',relative:'.001',
  total:61970,positive:14676,additionalPositive:7199}
];
const original=api.enumerate([75000,2**28,2**34,2**48],[850,135,65]);
const previous=api.enumerate(old.lo,[6888,6298,850,425,100,45]),previousSet=new Set(previous);
if(original.length!==91313||previous.length!==76371)throw Error('old trace counts');
const alpha=div(add(I(-1114),mul(I(3),sqrt(I(3)))),I(1693));
function sign(j){const x=add(mul(I(j),alpha),rat(1n,2n)),t=fd(x[0],ONE);if(t!==fd(x[1],ONE))throw Error('ambiguous Wronskian orientation');return t%2n===0n?1:-1;}
const csv=x=>x.join('\n')+'\n',receipts=[];
for(const p of plans){
 const piv=api.certify({lo,prices,th:p.th},p.weak,p.relative);
 if(!piv||piv.x.length!==8||piv.y.length!==8)throw Error('full eight-group comparison');
 const list=api.enumerate(lo,p.th),set=new Set(list);
 if(list.length+3!==p.total||list[0]!==0||set.size!==list.length||list.some((n,i)=>!previousSet.has(n)||(i>0&&list[i-1]>=n)))throw Error('exact subset and controls');
 const rem=original.filter(n=>!set.has(n)),added=previous.filter(n=>!set.has(n));
 if(rem.length+list.length!==original.length||added.length+list.length!==previous.length)throw Error('incomplete complement');
 const r=rem.map(n=>[n,sign(n)]),a=added.map(n=>[n,sign(n)]);
 if(r.filter(x=>x[1]===1).length!==p.positive||a.filter(x=>x[1]===1).length!==p.additionalPositive)throw Error('signed lists');
 writeFileSync(dst+'/'+p.name+'-retained.txt',csv(list));
 writeFileSync(dst+'/'+p.name+'-removed-signed.txt',csv(r.map(x=>x.join(' '))));
 receipts.push({...p,pivots:piv,negative:r.length-p.positive,newSigns:[p.additionalPositive,a.length-p.additionalPositive],
  shellCounts:lo.slice(0,-1).map((l,i)=>r.filter(x=>l<=x[0]&&x[0]<lo[i+1]).length),first:list[0],last:list.at(-1)});
}
const graph={lo,prices:prices.map(r=>r.map(x=>x.map(String))),receipts,
 flatRectangles:[...records].map(([key,r])=>({key,left:r.left,right:r.right,price:r.price.map(String)}))};
writeFileSync(dst+'/complete-eight-group-exterior.json',JSON.stringify(graph)+'\n');
console.log('R634_FULL_MIDPOINT_EXTERIOR',JSON.stringify(receipts));
