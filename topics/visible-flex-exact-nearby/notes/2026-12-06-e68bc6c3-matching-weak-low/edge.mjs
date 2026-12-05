import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import {fixed,profileFour} from '../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs';
import {makeLibrary} from '../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs';
import {rootProjected} from '../2026-12-06-e68bc6c3-matching-weak-first/weak-root.mjs';
const [work,scratch,pArg,qArg,out]=process.argv.slice(2),pidx=Number(pArg),qidx=Number(qArg),hash=b=>crypto.createHash('sha256').update(b).digest('hex'),bytes=f=>gunzipSync(fs.readFileSync(f)),orig=bytes(path.join(scratch,'inner-trial.json.gz')),o=JSON.parse(orig);
if(hash(orig)!=='a8ba6973314a79c0ad76a022c116dccbf768c0be86b3b5d5043c8eb5ceae6775')throw Error('R445 annular trial');
const rawCommon=fs.readFileSync(new URL('../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs',import.meta.url),'utf8'),rawSource=rawCommon.slice(rawCommon.indexOf('export function makeLibrary('),rawCommon.indexOf('export function localWeights(')).replace('export ','').replace('2.9944369909','2.99397907231').replace('2.9944369913','2.99397907532').replace('profileFour(y,interval(0),interval(0))','profileFour(y,interval(0),interval(".0625"))');
const {read,requireSHA256}=await import('../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs'),vm=(await import('node:vm')).default;
const L0=Function('read','requireSHA256','fixed','profileFour','vm',rawSource+';return makeLibrary;')(read,requireSHA256,fixed,profileFour,vm)(),tb=fs.readFileSync(path.join(scratch,'edge-table-orig.json')),tab=JSON.parse(tb).map(r=>r.map(z=>z.map(BigInt)));
const gap=.0003125,shift=fixed.rational(1,3200),y1=.04000773303589903-gap,lower=.0446875,upper=.5596875,wts=[fixed.rational(-1,8),fixed.rational(3,4),fixed.rational(3,8)],I=fixed.interval;
const sum=v=>v.reduce((z,k,i)=>fixed.add(z,fixed.mul(wts[i],k)),I(0));
function index(a,y,fn){let i=0,j=a.length-1;while(j-i>1){let k=(i+j)>>1;if(fn(a[k])<=y)i=k;else j=k;}return i;}
if(hash(tb)!=='369b14ce3b9b07874c8abf43794cf17a6f78209d84294bfa126d48c32cca017f')throw Error('s=1/16 true geometry');
const bc=JSON.parse(fs.readFileSync(new URL('../2026-12-06-e68bc6c3-matching-inner/budget-1200-receipt.json',import.meta.url))),mesh=[[.0396930675426871,9.798e-6],[bc.lo,Number(bc.qLeft)/1e30+1e-15],...bc.trace.map(r=>[r[0],Number(r[1])/1e30+1e-15])].sort((a,b)=>a[0]-b[0]);
const X=[...new Set([y1,lower,upper,...o.Y,...o.W,...mesh.map(r=>r[0])].filter(y=>y>=y1&&y<=upper))].sort((a,b)=>a-b);
const nodes=o.Y.map((y,j)=>({y,j,u:[0],uy:[0],uyy:[0]})),nodeFor=[],extra=[],weights=X.map(y=>{const value=sum(o.weightCurves.map(c=>{const i=index(c,y,r=>r[0]),l=c[i],r=c[i+1],x=fixed.div(fixed.sub(L0.fi(y),L0.fi(l[0])),fixed.sub(L0.fi(r[0]),L0.fi(l[0])));return fixed.add(L0.fi(l[1]),fixed.mul(x,fixed.sub(L0.fi(r[1]),L0.fi(l[1]))));}));return [y,Number(value[1])/1e30+1e-13];});
for(let j=0;j<X.length-1;j++){const m=(X[j]+X[j+1])/2,n=index(o.Y,m,v=>v),k=index(mesh,m,v=>v[0]);if(X[j]<mesh[k][0]-1e-16||X[j+1]>mesh[k+1][0]+1e-16||X[j]<o.Y[n]-1e-16||X[j+1]>o.Y[n+1]+1e-16)throw Error('material seam');nodeFor.push(n);extra.push(mesh[k][1]);}
const v={nodes,nodeFor,weights,extra},L={...L0,metricLocal:(tab,l,r)=>L0.metricLocal(tab,fixed.add(l,shift),fixed.add(r,shift))};
let last=-1,old;L.onSegment=(a,b)=>{if(a.j===last)return old;const n=a.j,A=o.nodes.map(c=>[c[n],c[n+1]]),m=Math.max(...A.flatMap(r=>r.map(q=>q.u.length)));
const pad=q=>({...q,...Object.fromEntries(['u','uy','uyy'].map(k=>[k,Array.from({length:m},(_,l)=>q[k][l]??0)]))}),ss=A.map(([p,q])=>L0.onSegment(pad(p),pad(q),null)),seg={left:ss[0].left,h:ss[0].h};
for(const k of ['js','djs','ddjs'])seg[k]=ss[0][k].map((p,j)=>p.map((_,r)=>sum(ss.map(q=>q[k][j][r]))));for(const k of ['mean','dmean'])seg[k]=ss[0][k].map((_,r)=>sum(ss.map(q=>q[k][r])));last=n;old=seg;return seg;};
const change=(file,name)=>{let s=fs.readFileSync(new URL('../2026-12-06-e68bc6c3-matching-weak-first/'+file+'.mjs',import.meta.url),'utf8').replace('export ','').replaceAll('y1=.04000786875623167','y1='+String(y1)).replaceAll('bandL=.08,bandR=.5','bandL='+lower+',bandR='+upper).replaceAll('lower=.08,upper=.5','lower='+lower+',upper='+upper).replaceAll('Math.floor(j/5)','v.nodeFor[j]').replaceAll('rho*2.75903e-7','rho*v.extra[j]').replaceAll('profileFour(yr,fI(1),fI(0))','profileFour(fix.add(yr,fix.rational(1,3200)),fI(0),fI(".0625"))').replaceAll('3.513769631','2.99397907231').replaceAll('3.513769640','2.99397907532');
 return Function(s+';return '+name)();};
const i0=Math.max(0,pidx),i1=Math.min(qidx,X.length-1);if(!out){console.log(JSON.stringify({cells:X.length-1,bounds:[X[0],X.at(-1)]}));process.exit(0);}
const ls=change('weak-leaves','weakLeaves')(v,L,tab,Array.from({length:i1-i0},(_,j)=>j+i0),1024),qs=change('weak-projection','weakProxy')(v,L,tab,fixed,profileFour,ls,1024,24);
fs.writeFileSync(out,JSON.stringify({j0:i0,j1:i1,n:X.length-1,initial:1.409e-6,rootY:y1,ell:upper-lower,ls,qs}));
