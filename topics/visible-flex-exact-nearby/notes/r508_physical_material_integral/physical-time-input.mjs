/* Emit temporary directed metric Taylor cells on the physical negative band.
 * The two old q0 prices enter only as an independent anchoring/check of w.
 */
import {appendFileSync,readFileSync,writeFileSync,existsSync} from 'node:fs';
import {I,Z,U,add,sub,mul,div,log,exp,scale,abs,sym,toFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from '../2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from '../2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {readVerifiedPhysicalCache} from '../2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {packBalancedJets} from '../2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
const a=process.argv.slice(2),base=a[1],N=11,read=(n)=>JSON.parse(readFileSync(new URL('../'+n,import.meta.url),'utf8'));
if(!base||!a[0])throw Error('supply verified physical cache and temporary working directory');
const q=readVerifiedPhysicalCache(a[0],'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb'),
  old=read('2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json'),
  bounds=old.result.bounds,rt=q.makeRuntime(),p=packBalancedJets(rt);
const meta={e:p.e,times:p.times,eta:p.eta,lambdaMetric:p.lambdaMetric,start:Array.from(p.start),end:Array.from(p.end)};
const roots=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json').roots,
 counter=read('2026-12-07-e68bc6c3-R508-material-transport-root-counterterms-receipt.json');
writeFileSync(base+'/meta.json',JSON.stringify(meta));writeFileSync(base+'/jets.bin',Buffer.from(p.jets.buffer,p.jets.byteOffset,p.jets.byteLength));
if(a[2]==="--jets-only")process.exit(0);
const M=directedR487Metric(q.metricData,{eta:p.eta,lambda:p.lambdaMetric,order:N});
const s=4.671418214845624,n=6.230920331077977,grid=[s,...q.currentTimes.filter(x=>s<x&&x<n),n];
const endModels=[];
for(let side=0;side<2;side++){
 const rr=roots[side],root=[BigInt(rr.lowerQ160),BigInt(rr.upperQ160)],e=side?-1:1,
  win=e>0?[root[0],root[1]+I('.00002')[1]]:[root[0]-I('.00002')[1],root[1]],dom=sub(win,M.southJoin),
  mm=M.evaluate(dom,U,dom);
 if(abs(mm.uError)||abs(mm.kError))throw Error('root Taylor requires the local smooth actual formula');
 const ub=mm.u[0],wi=mul(radiusTmp(side),exp(sym(I('.0000201'))));
 const uk=[ub,scale(mm.u[1],e),mm.u[2]],wk=[wi,scale(mul(wi,ub),e),scale(mul(wi,add(mul(ub,ub),mm.u[1])),1,2)];
 const kap=Array(4);
 for(let j=0;j<4;j++)kap[j]=scale(mm.k[j+1],-(e**(j+1)));
 const kk=[mm.k[0],scale(mm.k[1],e),mm.k[2]];
 endModels.push({root:toFloat(root),d0:counter.result[side].d0,d1:counter.result[side].d1,
  u:uk.map(toFloat),w:wk.map(toFloat),k:kk.map(toFloat),kap:kap.map(toFloat)});
}
function radiusTmp(j){return [I(bounds[j].physicalW[0])[0],I(bounds[j].physicalW[1])[1]];}
writeFileSync(base+'/roots.json',JSON.stringify(endModels));
const file=base+'/metric.ndjson',checkpoint=base+'/metric-state.json';
const radius=(j)=>[I(bounds[j].physicalW[0])[0],I(bounds[j].physicalW[1])[1]];
let lw=add(log(radius(0)),sym(I('3e-15'))),rows=0,i0=0;
if(existsSync(checkpoint)){
 const c=JSON.parse(readFileSync(checkpoint));lw=c.lw.map(BigInt);rows=c.rows;i0=c.i;
 const {truncateSync}=await import('node:fs');truncateSync(file,c.size);
}else writeFileSync(file,'');
const {statSync}=await import('node:fs');
for(let i=i0;i<grid.length-1;i+=24){
 const local=prepareDirectedMetricClock(M,grid.slice(i,Math.min(i+25,grid.length)),{tolerance:'1e-16'});
 let batch='';
 for(const y of local.pieces){
  const {model:m}=y;let half=Z,whole=Z;
  for(let j=0;j<N;j++){
   const h=scale(mul(m.h,m.u[j]),1,j+1);
   half=add(half,j%2?[-h[1],-h[0]]:h);if(!(j%2))whole=add(whole,scale(h,2));
  }
  const rem=mul(m.h,add(scale([0n,abs(m.range.u[N])],1,N+1),m.flatUError));
  const logmid=add(add(lw,half),sym(rem)),lc=[logmid,...m.u.map((a,j)=>scale(mul(m.h,a),1,j+1))];
  const kp=m.k.slice(1).map((a,j)=>scale(div(a,m.h),j+1));
  const fee=add(div(scale([0n,abs(m.range.k[N])],N),m.h),abs(m.flatKError)>0n?I('1e-7'):Z);
  const row={l:y.a,r:y.b,u:m.u.map(toFloat),k:m.k.map(toFloat),kp:kp.map(toFloat),lw:lc.map(toFloat),
   remainder:[m.uRemainder,m.kRemainder,fee,rem].map(a=>toFloat(a)[1])};
  batch+=JSON.stringify(row)+'\n';rows++;lw=add(lw,add(whole,sym(scale(rem,2))));
 }
 appendFileSync(file,batch);
 writeFileSync(checkpoint,JSON.stringify({i:Math.min(i+24,grid.length-1),lw:lw.map(String),rows,size:statSync(file).size}));
 if(i%240===0)console.log(JSON.stringify({metricInput:i,rows,t:grid[i]}));
}
const end=exp(add(lw,sym(I('3e-15')))),v=radius(1);
if(end[1]<v[0]||v[1]<end[0])throw Error('primitive does not reach the independently priced northern root');
console.log(JSON.stringify({rows,physicalEnd:toFloat(end),old:toFloat(v),phase:'complete directed metric stream'}));
