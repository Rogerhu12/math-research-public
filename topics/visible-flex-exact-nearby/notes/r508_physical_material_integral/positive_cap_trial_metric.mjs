/* Temporary, directed R540 metric data on the two active positive collars. */
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import {I,Z,add,sub,neg,mul,div,log,exp,scale,abs,sym,toFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from '../2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from '../2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
const [folder,sideStr,out]=process.argv.slice(2),side=Number(sideStr),N=9;
if(![0,1].includes(side)||!out)throw Error('supply meta folder, side 0/1 and temporary ndjson output');
const read=n=>JSON.parse(fs.readFileSync(new URL('../'+n,import.meta.url),'utf8'));
const raw=fs.readFileSync(folder+'/meta.json');
if(createHash('sha256').update(raw).digest('hex')!=='ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b')throw Error('different material clock');
const meta=JSON.parse(raw),data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const radial=read('2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json').result.bounds;
const roots=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json').roots;
const turn=side?6.230920331077978:4.671418214845624, near=turn+(side?-1:1)*2e-14;
const exact=[BigInt(roots[side].lowerQ160),BigInt(roots[side].upperQ160)];
if(abs(sub(I(String(near)),exact))>I('3e-14')[0])throw Error('root anchor outside the charged fee');
const r=radial[side].physicalW,radius=[I(r[0])[0],I(r[1])[1]];
const extension=process.argv.includes('--turn-extension'),extra=turn+(side?-1:1)*1e-9;
const start=extension?(side?extra:near):(side?near:turn-1.30);
const end=extension?(side?near:extra):(side?turn+1.30:near);
const grid=[start,...meta.times.filter(x=>start<x&&x<end),end];
const m=directedR487Metric(data,{eta:meta.eta,lambda:meta.lambdaMetric,order:N}),size=24;
const path=out+'.checkpoint',anchor=add(log(radius),sym(I(extension?'2e-9':'3.1e-14'))),batch=8;
let cursor=0,rows=0,lw=anchor;
if(fs.existsSync(path)){
 const c=JSON.parse(fs.readFileSync(path));cursor=c.cursor;rows=c.rows;lw=c.lw.map(BigInt);
 if(c.side!==side)throw Error('wrong restart direction');
 fs.truncateSync(out,c.size);
}else fs.writeFileSync(out,'');
while(cursor<grid.length-1){
 const next=Math.min(grid.length-1,cursor+batch);
 const g=side?grid.slice(cursor,next+1):grid.slice(grid.length-1-next,grid.length-cursor);
 const local=prepareDirectedMetricClock(m,g,{tolerance:'1e-15'});let toWrite='';
 if(!side)local.pieces.reverse();
 for(const y of local.pieces){
  const m=y.model;let half=Z,whole=Z;
  for(let j=0;j<N;j++){
   const a=scale(mul(m.h,m.u[j]),1,j+1);half=add(half,j%2?neg(a):a);if(!(j%2))whole=add(whole,scale(a,2));
  }
  const rem=mul(m.h,add(scale([0n,abs(m.range.u[N])],1,N+1),m.flatUError));
  const jump=add(whole,sym(scale(rem,2))),left=side?lw:sub(lw,jump);
  const lc=[add(add(left,half),sym(rem)),...m.u.map((a,j)=>scale(mul(m.h,a),1,j+1))];
  const row={l:y.a,r:y.b,u:m.u.map(toFloat),k:m.k.map(toFloat),lw:lc.map(toFloat),
    remainder:[m.uRemainder,m.kRemainder,rem].map(a=>toFloat(a)[1])};rows++;
  toWrite+=JSON.stringify(row)+'\n';lw=side?add(lw,jump):left;
 }
 fs.appendFileSync(out,toWrite);cursor=next;
 fs.writeFileSync(path,JSON.stringify({side,cursor,rows,lw:lw.map(String),size:fs.statSync(out).size}));
}
console.log(JSON.stringify({side,wholeCells:rows,range:[start,end],anchoredOnTrueTurningRadius:toFloat(radius),
 outerLogWidth:toFloat(lw),fields:['u','k','logw']}));
