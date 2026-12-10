// All four optical reactions, with genuine ordered integrals and complete polar tails.
// Usage: node this.mjs caps.json reactions.json lower-caps.json impulse.json output.json [i,j]
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,mkdtempSync,rmSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
const [capFile,rayFile,lowerFile,impulseFile,output,cell]=process.argv.slice(2);
if(!output)throw Error('missing original material inputs or output file');
const starts=[22000,24576,27500,32000,38000,45000,64000,68500,75000,524288,268435456];
if(!cell){
 const tmp=mkdtempSync(join(tmpdir(),'e68-wider-twelve-'));
 try{
  const upper=[];
  for(let i=0;i<10;i++){
   const row=[];
   for(let j=0;j<10;j++){
    if(Math.min(i,j)>=8){row.push(null);continue;}
    const out=join(tmp,i+'-'+j+'.json');
    const status=spawnSync(process.execPath,[fileURLToPath(import.meta.url),capFile,rayFile,lowerFile,impulseFile,out,i+','+j],{stdio:'inherit'});
    if(status.status!==0)throw Error('ordered rectangle '+i+','+j+' failed');
    row.push(JSON.parse(readFileSync(out)));
   }
   upper.push(row);
  }
  writeFileSync(output,JSON.stringify({starts,upper})+'\n');
 }finally{rmSync(tmp,{recursive:true,force:true});}
 process.exit(0);
}
const dig=b=>createHash('sha256').update(b).digest('hex');
function checked(path,hash){
 const b=readFileSync(path);if(dig(b)!==hash)throw Error(path);return JSON.parse(b);
}
const impulse=checked(impulseFile,'4d0ab04180fdd17fd645f4abd92bf65b3b4e9fbbcbb2fa3805d5b405387deb2f');
for(const [side,m1,m2] of [[0,5.485,4257],[1,.604,893]]){
 const p=impulse.endpoints[side];if(p.side!==side||p.arcs!==1024||p.m1>=m1||p.m2>=m2)throw Error('actual turning impulse');
}
const cap=checked(capFile,'e1bd42aa577d9db22ac6a91e43db2d8a497f8c9e609dc254ba3dacf1102b3829');
const ray=checked(rayFile,'b1111559f7508677507875e3f8cbe66f09accfa8c1424fca07e2e161db981f77');
const lower=checked(lowerFile,'1913aa4ed86afb0b63304a3d7acb2c3813f7097351fa629c1eae2c4d680e297f');
if(cap.single.length!==46||ray.rectangles.length!==64||lower.single.length!==18)throw Error('incomplete physical tables');
const hashes={
 "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "57af12c7fd1169a990ac080fbac08bf8c31b776d7edf45829a400fd1ab2201f1",
 "2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs": "baaf7d2cc18d44176353feb068d3abb642974a6bcfd3fd211a668f97a6f246c2",
 "2026-12-08-e68bc6c3-R617-effective-matching.mjs": "12879968326a87a8366bc41d9abaa64b2f5ecff2ade80bb6ac6b7fd5eab35bb6",
 "2026-12-08-e68bc6c3-R617-jost-layer-bounds.mjs": "9b8c92cb06585e3d8f6928f57bc6d106c516517167877629f979318e421376f8",
 "2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs": "bb7d9ad647fe684276ca625184b742eabe86aca01b97bace5cb64d15cb6f848d",
 "2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.mjs": "a61d10b36ace1de59404fb50e05c4370270cd692af42d6e71389ce961b9a55ab",
 "2026-12-09-e68bc6c3-R617-wide-physical-jost-rectangles.mjs": "1535b871744f80ee0d732a2c58741d7208875afa285395ccd2153093c7d4622d",
 "2026-12-09-e68bc6c3-R634-common-sturm-finite-band.mjs": "9b0840e5d4a840673e6c690ed74654fbcbd8004f4995998dda2a3bc565a9bd90",
 "2026-12-09-e68bc6c3-R634-complete-eight-group-midpoint-exterior.mjs": "74a025c8f0433969a938ba7ac059ed0df28609862afdcb248ed948afa07b72ad",
 "2026-12-09-e68bc6c3-R634-material-cap-reactions.mjs": "2de028bba58a3e3d3c1a362ec17a06da85a57dc41672d179b89354b68d4262a9",
 "2026-12-09-e68bc6c3-R634-simultaneous-physical-signed-block.mjs": "0041c05ae13d3f89c527e9311c7e117a9929ec05de8266eb5207e07b247db5cb",
 "2026-12-09-e68bc6c3-R634-the-joint-material-and-optical-exterior.mjs": "09946dd125c351f83cfcf6710626ae53d3c5b2f192a3d707f811c381933e7ad4",
 "2026-12-09-e68bc6c3-R634-two-strong-midpoint-and-flat-histories.mjs": "890c78358b477578a31e9b7da3e7c235d09338d7e4cedeb3d715e02939afa95b"
};
const fullParents={
 "2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs": [
  "e869ed02c6941a5d2eaf02c29e567c1586225c996b9fa80a2948f1b61d5030ca",
  10204
 ],
 "2026-12-08-e68bc6c3-R617-effective-matching.mjs": [
  "26f7ebba4845bac8f0ccddc144757ef0cffd910970ba8cbab31617903b81492c",
  10350
 ]
};
const dep=n=>{
 if(!Object.hasOwn(hashes,n))throw Error(n);
 let b=readFileSync(new URL(n,import.meta.url));
 if(Object.hasOwn(fullParents,n)){
  const [full,end]=fullParents[n];
  if(dig(b)!==full)throw Error("full parent digest "+n);
  b=b.subarray(0,end);
 }
 if(dig(b)!==hashes[n])throw Error(n);return b.toString();
};
function materialDerivatives(code){
const rep=(a,b)=>{if(code.split(a).length!==2)throw Error(a);code=code.replace(a,b);};
rep("function uniformPrimitive(j,sm,sc){","function uniformPrimitive(j,sm,sc,side){");
rep(" const key=j+'/'+sm[1]+'/'+sc[1]"," const key=side+'/'+j+'/'+sm[1]+'/'+sc[1]");
rep(" const a=min(sm,prod(two,sc,decay(j-h+1)));"," const g=Math.max(1,j-h+1),der=side?[.604,893]:[5.485,4257]; const alt=min(qdiv(der[0].toString(),g),qdiv(der[1],BigInt(g)*BigInt(g))); const old=min(sm,prod(two,sc,decay(g))); const a=sc[1]===I(3)[1]?min(old,prod(two,alt)):old;");
rep(" const mean=min(sm,prod(two,sc,decay(j)));"," const g=Math.max(1,j),der=side?[.604,893]:[5.485,4257]; const old=min(sm,prod(two,sc,decay(j))); const mean=j&&sc[1]===I(3)[1]?min(old,min(qdiv(der[0].toString(),g),qdiv(der[1],BigInt(g)*BigInt(g)))):old;");
rep("uniformPrimitive(j,w,analytic);","uniformPrimitive(j,w,analytic,side);");
return code;
}
function flatHistories(A){
const {I,U,Z,rat,add,sub,mul,div,scale,sqrt,exp,log,toFloat}=A;
const sum=(...v)=>v.map(I).reduce(add);
const product=(...v)=>v.map(I).reduce(mul);
const least=(...v)=>v.reduce((a,b)=>a[1]<=b[1]?a:b);
const up=v=>toFloat(v)[1];
const southernMass=product('1.21582',522);
const totalMass=product('1.21582',3976);
const weightedMass=sum(product('.329',totalMass),product('.671',southernMass));
const halfStrong=['6.092','1.926'];
const shellEnds=[1,4,12,32,64,128,256,512,768,1024,1536,2048,3072,4096,5120,6144,8192,10240,12288,16384,20480,24576,32768,40960,49152,65536];
const qroots=new Map(), minorants=new Map();
function flatGain(k){
 if(!qroots.has(k))qroots.set(k,k===0?I('9.018'):
  least(I('9.018'),div(I('19.349'),I(k)),div(sum('6.922',div(I(54000),I(k))),I(k))));
 return qroots.get(k);
}
function flatEdge(j,k){
 if(k===Infinity)return weightedMass;
 if(!Number.isSafeInteger(k)||k<1)throw Error('invalid flat shell boundary');
 const key=j+'/'+k;
 if(!minorants.has(key)){
  // The full real mass always applies. Avoid asking the dyadic exponential
  // library for a huge positive value when the alternative cannot improve it.
  const choices=[weightedMass];
  function candidate(c,b,rank){
   const x=sub(product(b,k),product('.000650',j));
   if(x[0]>=0n)return;
   choices.push(product(c,exp(x),rank));
  }
  candidate('1292000','.001025',U);
  candidate('373000','.000975',sqrt(I(2*k-1)));
  minorants.set(key,least(...choices));
 }
 return minorants.get(key);
}
function shellPairs(cuts,j){
 if(cuts.length===0||cuts[0]!==0||!cuts.every((k,i)=>Number.isSafeInteger(k)&&k>=0&&(!i||k>cuts[i-1])))throw Error('invalid flat partition');
 return cuts.map((lo,i)=>({lo,price:flatEdge(j,cuts[i+1]??Infinity)}));
}
function evaluatePartition(a,b,left,right){
 const l=shellPairs(left,a),r=shellPairs(right,b);

 let rr=Z,cc=Z,rc=Z,cr=Z;
 for (const p of l) for (const q of r){
  const z=product(flatGain(Math.max(p.lo,q.lo)),p.price,q.price),pr=p.price[1]===weightedMass[1],qr=q.price[1]===weightedMass[1];
  if(pr&&qr)rr=add(rr,z);else if(!pr&&!qr)cc=add(cc,z);else if(pr)rc=add(rc,z);else cr=add(cr,z);
 }
 const value=add(scale(add(rr,cc),1,2),rc[1]>cr[1]?rc:cr);
 return product(scale(value,2,3),'1.000003');
}
// Upper endpoints in binary64 only select partitions. Every selected partition
// is checked again using the unrounded directed intervals in evaluatePartition.
const proposals=new Map();
function candidateCuts(j){
 if(proposals.has(j))return proposals.get(j);
 const eps=new Map(shellEnds.map(k=>[k,up(flatEdge(j,k))]));
 const g=k=>up(flatGain(k)), y=up(weightedMass);
 const candidates=[[0]];
 for(let i=0;i<shellEnds.length;i++){
  const high=shellEnds[i], nodes=[0,...shellEnds.slice(0,i+1)],plans=[{cost:0,cuts:[0]}];
  for(let p=1;p<nodes.length;p++){
   let best=null;
   for(let t=0;t<p;t++){
    const old=plans[t],e=eps.get(nodes[p]),low=nodes[t];
    let added=g(low)*e*e+2*g(high)*e*y;
    for(let h=0;h+1<old.cuts.length;h++)added+=2*g(Math.max(low,old.cuts[h]))*e*eps.get(old.cuts[h+1]);
    const cost=old.cost+added;
    if(best===null||cost<best.cost)best={cost,cuts:[...old.cuts,nodes[p]]};
   }
   plans.push(best);
  }
  candidates.push(plans[plans.length-1].cuts);
 }
 proposals.set(j,candidates);return candidates;
}
function floatingScore(a,b,left,right){

 let rr=0,cc=0,rc=0,cr=0;const mass=up(weightedMass);
 for(let i=0;i<left.length;i++)for(let j=0;j<right.length;j++){
 const p=up(flatEdge(a,left[i+1]??Infinity)),q=up(flatEdge(b,right[j+1]??Infinity));
 const z=up(flatGain(Math.max(left[i],right[j])))*p*q;if(p===mass&&q===mass)rr+=z;else if(p!==mass&&q!==mass)cc+=z;else if(p===mass)rc+=z;else cr+=z;
 }
 const v=(rr+cc)/2+Math.max(rc,cr);
 return v;
}
const records=new Map();
function directOrdered(a,b){
 if(![a,b].every(j=>Number.isSafeInteger(j)&&j>=1024))throw Error('high Sonin normalization requires threshold >=1024');
 if(a>b){const r=directOrdered(b,a);return {price:r.price,left:r.right,right:r.left};}
 const key=a+'/'+b;
 if(records.has(key))return records.get(key);
 let chosen=null;
 for(const l of candidateCuts(a))for(const r of candidateCuts(b)){
  const v=floatingScore(a,b,l,r);
  if(chosen===null||v<chosen.v)chosen={v,l,r};
 }
 const item={price:evaluatePartition(a,b,chosen.l,chosen.r),left:chosen.l,right:chosen.r};
 records.set(key,item);return item;
}

 return directOrdered;
}
function capGraph(){
const X=1718,Y=3976,S=522;
const F=n=>{
 let a=dep(n.endsWith('.mjs')?n:n+'.mjs');
 if(n.includes('flat-histories')) a=a.replace("candidate('2.25e8'","candidate('2815000'").replace("candidate('6e7'","candidate('780600'");
 if(n.includes('simultaneous-physical-signed-block')) a=a.replace("price('1.6e11'","price('2013500000'").replace("price('1.15e9'","price('14163000'");
 if(n.includes('R634-material-cap-reactions'))a=materialDerivatives(a).replace('if(J<20000||K>=750000','if(J<8192||K>=750000');
 if(n.includes('joint-material-and-optical-exterior'))a=a.replace('const leg=j=>{const k=side+', 'return globalThis.csp(side,J,m,M);const leg=j=>{const k=side+').replace('j>=35000&&j<=120000?Array.from({length:22},(_,i)=>(i+1)*750)','j>=1024&&j<=120000?Array.from({length:44},(_,i)=>(i+1)*400)');
 if(n.includes('joint-material-and-optical-exterior'))a=a.replace('prior.single.length!==46','prior.single.length!==64');
 if(n.includes('R634-complete-eight-group-midpoint-exterior'))a=a.replace('24576,30000,32768,35000,38000','8193,10000,12000,14000,15000,16000,17000,18000,19000,20000,21000,22000,23000,24000,24576,25000,26000,27000,28000,29000,30000,31000,32000,32768,33000,34000,35000,36000,37000,38000');return a;
};
const k='2026-12-09-e68bc6c3-';
const sA=F('2026-12-06-e68bc6c3-R487-directed-time-algebra');
const A=Function(sA.replaceAll('export ','')+';return {P,ONE,fd,cd,min,max,rat,fromFloat,fromHex,I,U,Z,add,neg,sub,mul,div,sq,scale,mid,sqrt,exp,log,up,down,toFloat,jets}')();
const keep=(s,a,b)=>s.slice(s.indexOf(a),s.indexOf(b,s.indexOf(a)));
const probe=F(k+'R617-separated-physical-cap-bands');
const pc=keep(probe,'const {I,U,add','function pinned(')+keep(probe,"pinned('2026",'if(process.argv').replaceAll('export ','');
const caps=Function('A','pinned',pc+';return {capData,capRectangle,capLift}')(A,F);
const longPort=Function('A','shift',F('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports').slice(F('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports').indexOf('export function widerPort'),F('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports').indexOf('function pinned')).replace('export ','').replace("side?'.000281':'.000284'","shift").replace("rr=I('.000865')","rr=I('.00141')")+';return widerPort;');
const shifts=[['.00025','.00030','.00034','.00036'],['.00025','.00029','.00031','.00032','.00033','.00034']];
const pairs=shifts.map((rows,side)=>rows.map(shift=>{const q=longPort(A,shift)(side,170000,0),legs=new Map(),expMemo=new Map();function leg(j){if(legs.has(j))return legs.get(j);const old=caps.capLift(side,j),n=3*j,l=old.ell,r=old.r,tot=A.add(A.div(A.U,l),A.add(A.scale(l,1,3),A.scale(A.mul(q.kt,A.sq(A.mul(A.I(n),l))),1,12)));const c=A.mul(r,A.add(A.mul(q.me,A.sqrt(tot)),A.mul(A.mul(q.dmRoot,l),A.sqrt(A.scale(q.kt,1,12)))));const z={r,c};legs.set(j,z);return z;}function expense(J,m,M){const h=leg(J),low=leg(m),c=m||low.c[1]>leg(1).c[1]?low.c:leg(1).c;const sum=A.add(A.mul(q.MU,A.mul(h.c,c)),A.scale(A.mul(A.sq(q.me),A.mul(h.r,low.r)),215));const gap=J-M;if(!expMemo.has(gap))expMemo.set(gap,A.exp(A.scale(A.I(shift),-3*gap)));return A.mul(sum,expMemo.get(gap));}return expense;}));
const capPref2=A.exp(A.scale(A.log(A.I('1.5')),2,3));
globalThis.csp=(side,J,m,M)=>A.mul(A.mul(A.sqrt(A.I(2*J*Math.max(1,M))),capPref2),pairs[side].map(f=>f(J,m,M)).reduce((a,b)=>a[1]<b[1]?a:b));

const m=F(k+'R634-material-cap-reactions');
const mat=Function('A',keep(m,'const {I,U,Z,sq','const sha=').replaceAll('export ','')+';return {materialLaunch,rayPair}')(A);
const flat=F(k+'R634-two-strong-midpoint-and-flat-histories');
const direct=flatHistories(A);
const tab=[...cap.single,...lower.single];
const arms=ray.rectangles;
const checked=p=>p.includes('cap-price')?{single:tab}:{rectangles:arms};
const src=F(k+'R634-complete-eight-group-midpoint-exterior');
let ep=keep(src,'function swap','const old=api.workingPrices');
ep=ep.replace('const b=body.indexOf(',`body=swap(body,"old.slice(old.indexOf('const X=prod('),old.indexOf('const capSquares='))","old.slice(old.indexOf('const X=prod('),old.indexOf('const capSquares=')).replace('2150), Y=prod', '"+X+"), Y=prod').replace(\\"'1.21582',8827)\\",\\"'1.21582',"+Y+")\\").replace(\\"'1.21582',1902)\\",\\"'1.21582',"+S+")\\")");\nconst b=body.indexOf(`);
ep=ep.replace("return {workingPrices,pair,retainedArm,certify,enumerate};","return {workingPrices,pair,retainedArm,certify,enumerate,localBands,arm,edges,finiteOne,repeat:(a,b)=>original.middle.repeat(edges(a),edges(b))};");
const api=Function('X','Y','S','A','U','Z','I','capRectangle','capData','capLift','materialLaunch','rayPair','directOrdered','loadPin','readInput','process',ep+';return api')(X,Y,S,A,A.U,A.Z,A.I,caps.capRectangle,caps.capData,caps.capLift,mat.materialLaunch,mat.rayPair,direct,F,checked,{argv:['','','fake','fake']});
return {api,A,direct,mat};
}
const {api,A,mat:material}=capGraph();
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

const [i,j]=cell.split(',').map(Number);if(![i,j].every(k=>Number.isInteger(k)&&k>=0&&k<10)||Math.min(i,j)>=8)throw Error(cell);
const J=starts[i],K=starts[i+1]-1,V=starts[j],T=starts[j+1]-1;
let charge;
if(Math.max(i,j)<8)charge=[api.finiteOne(1,J,K,V,T),api.finiteOne(0,V,T,J,K),api.repeat(J,V),twiceReflected(J,K,V,T)].reduce(A.add);
else if(i>=8)charge=api.retainedArm(V,T,J,K,true);
else charge=api.retainedArm(J,K,V,T,false);
writeFileSync(output,JSON.stringify(String(charge[1]))+'\n');
