/* Emit temporary directed metric Taylor cells on the physical negative band.
 * The two old q0 prices enter only as an independent anchoring/check of w.
 */
import {appendFileSync,readFileSync,writeFileSync,existsSync} from 'node:fs';
import {I,Z,U,add,sub,mul,div,log,exp,scale,abs,sym,toFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from '../2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';


const [metaFile,base]=process.argv.slice(2);
const p=JSON.parse(readFileSync(metaFile,'utf8'));
const read=n=>JSON.parse(readFileSync(new URL('../'+n,import.meta.url),'utf8'));
const data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const old=read('2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json'),bounds=old.result.bounds;
const N=11;
const M0=directedR487Metric(data,{eta:0,lambda:p.lambdaMetric,order:N}),M1=directedR487Metric(data,{eta:1,lambda:p.lambdaMetric,order:N});
const drows=[];
const roots=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json').roots,
 counter=read('2026-12-07-e68bc6c3-R508-material-transport-root-counterterms-receipt.json');


const M=directedR487Metric(data,{eta:p.eta,lambda:p.lambdaMetric,order:N});
const endModels=[];
for(let side=0;side<2;side++){
 const rr=roots[side],root=[BigInt(rr.lowerQ160),BigInt(rr.upperQ160)],e=side?-1:1,
  win=e>0?[root[0],root[1]+I('.00002')[1]]:[root[0]-I('.00002')[1],root[1]],dom=sub(win,M.southJoin),
  mm=M.evaluate(dom,U,dom);
 if(abs(mm.uError)||abs(mm.kError))throw Error('root Taylor requires the local smooth actual formula');
 const z0=M0.evaluate(dom,U,dom),z1=M1.evaluate(dom,U,dom);
 if([z0,z1].some(z=>abs(z.uError)||abs(z.kError)))throw Error('derivative has flat remainder');
 drows.push({du:z0.u.slice(0,3).map((a,j)=>toFloat(scale(sub(z1.u[j],a),j===2?2:1))),dk:z0.k.slice(0,3).map((a,j)=>toFloat(scale(sub(z1.k[j],a),j===2?2:1)))});
 const exact=sub(root,M.southJoin),rm=M.evaluate(exact,U,exact),r0=M0.evaluate(exact,U,exact),r1=M1.evaluate(exact,U,exact);
 if([rm,r0,r1].some(z=>abs(z.uError)||abs(z.kError)))throw Error('moving-root derivative has a flat remainder');
 const shift=scale(div(sub(r1.k[0],r0.k[0]),rm.k[1]),-1),dc=drows[drows.length-1];
 const total=(field,j)=>add(sub(z1[field][j],z0[field][j]),scale(mul(shift,mm[field][j+1]),j+1));
 dc.rootMotion=toFloat(shift);
 dc.alignedU=[0,1,2].map(j=>toFloat(scale(total('u',j),e**j)));
 dc.alignedKap=[0,1,2,3].map(j=>toFloat(scale(total('k',j+1),-(e**(j+1)))));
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

writeFileSync(base+'/eta-root-jets.json',JSON.stringify(drows));
