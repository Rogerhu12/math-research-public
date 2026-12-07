/* Actual second-jet products needed by the strong radial equation.
 * Every recorded coefficient is a full-time enclosure on an existing R522 leaf. */
import {openSync,closeSync,writeFileSync,writeSync} from 'node:fs';
import {join} from 'node:path';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {timeBallAlgebra,upper as up} from './2026-12-06-e68bc6c3-R487-green-time-ball.mjs';
import {sampleAngularTimeModel} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {materialRitzCoefficients} from './2026-12-07-e68bc6c3-R487-locked-metric-response-stream.mjs';
const B=timeBallAlgebra(2),s0=4.67141821484562,s1=6.23092033107799,E=4.e-13;
function radial(f){return B.fromIntervals(f.l.map((row,j)=>[row[0],f.h[j][0]]),f.error[0]);}
function at(s,i){return B.make(s.powers.map(v=>v[i]),s.error);}
function common(q){const l=Number(q[0])/2**128,r=Number(q[1])/2**128;
 return [l-Math.abs(l)*4e-15-1e-36,r+Math.abs(r)*4e-15+1e-36];}
function write(fd,array){const b=Buffer.from(array.buffer,array.byteOffset,array.byteLength);for(let i=0;i<b.length;){const n=writeSync(fd,b,i,b.length-i);if(!n)throw Error('short coefficient write');i+=n;}}
export function strongRadialCoefficients(P,dir){
 const R=P.makeRuntime(),metric=physicalRadiusOracle(P.metricData,R.state.gamma,R.state.lambda_metric),meta=[],fd=openSync(join(dir,'strong-jump-coefficients.bin'),'w');
 const shellStats=Object.fromEntries(['p','va','Bss','Bst','Btt','W','v'].map(k=>[k,[0,0]]));let shellLeaves=0;
 const add=B.add,sub=B.subtract,mul=B.multiply,sc=B.scale,F=B.constant(0,2.3400001e-9),tiny=B.constant(0,1.7918781e-10);
 function observeAux(l,r,fs,pr){if(r<=s0||l>=s1)return;
  const pmet=metric.atMaterial(l,r),u=B.fromIntervals([common(pmet.u)]);
  if(r>=s1-(1/256)*(1/256+4*(7/32)+1/1024)-5e-12 && l<=s1){
   shellLeaves++;
   for(const [key,pair] of Object.entries(shellStats)){const h=fs[key];let s=0,d=0;
    for(let j=0;j<h.error.length;j++){let mag=Math.abs(h.error[j]);
     for(let k=0;k<h.l.length;k++) mag=up(mag+Math.max(Math.abs(h.l[k][j]??0),Math.abs(h.h[k][j]??0)));
     s=up(s+mag);d=up(d+j*mag);}
    pair[0]=Math.max(pair[0],up(s));pair[1]=Math.max(pair[1],up(7.527*d));}
  }
  const vals=[fs.p,fs.va,fs.Bss,fs.Bst,fs.Btt,fs.W].map(x=>sampleAngularTimeModel(x,pr.basis,2)),
   wi=radial(fs.wi2),k=radial(fs.k),complex=[500,500,150],M=14,K=3,
   out=new Float64Array(K*(M+1)*2),err=new Float64Array(K*(M+1)),mag=new Float64Array(K*(M+1));
  for(let n=0;n<pr.basis.size;n++){const [p,a,X,Mix,C,Wb]=vals.map(v=>at(v,n)),W=add(Wb,tiny),b=B.sqrtInverse(W),iw=mul(b,b),f=mul(b,iw),
    vv=mul(f,add(sc(mul(k,wi),2),sc(mul(F,iw),3))),t0=add(mul(mul(u,f),sub(X,C)),mul(p,vv)),
    u1=add(sc(mul(mul(u,Mix),f),2),mul(a,vv)),g=mul(f,add(mul(p,X),mul(a,Mix)));
   for(const [i,x] of [t0,u1,g].entries()){const mean=x.c[0],rad=up(x.e+Math.abs(x.c[1])+Math.abs(x.c[2])+2e-298),
      weights=pr.weights[i===1?1:0][n];
    for(let j=0;j<=M;j++){const [w,we]=weights[j],id=i*(M+1)+j;
      out[2*id]+=w*mean;err[id]+=up(Math.abs(w)*rad+we*B.norm(x));mag[id]+=Math.abs(w*mean);}}
  }
  for(let i=0;i<K;i++)for(let j=0;j<=M;j++){const id=i*(M+1)+j;out[2*id+1]=up(err[id]*(1+E)+E*mag[id]+complex[i]*pr.alias[j]+1e-245);}
  const dc=common(pmet.dc),w=common(pmet.w);meta.push([l,r,...dc,...w,...common(pmet.u)]);write(fd,out);
 }
 try{materialRitzCoefficients(P,dir,{lockedResponse:true,observeAux});}finally{closeSync(fd);}
 if(!meta.length)throw Error('no covered negative leaf');
 if(!shellLeaves||Object.values(shellStats).flat().some(v=>!Number.isFinite(v)))throw Error('missing actual northern derivative rectangles');
 console.log('COMPLETE_NORTHERN_WEAK_METRIC_COEFFICIENTS '+JSON.stringify({state:P.stateSha256,shellLeaves,shellStats}));
 writeFileSync(join(dir,'strong-jump-clock.json'),JSON.stringify(meta));console.log('STRONG_COEFFICIENT_CLOCK',meta.length,P.stateSha256);
}
if(process.argv[1]?.endsWith('R487-strong-meridional-coefficients.mjs')){const [cache,sha,dir]=process.argv.slice(2);strongRadialCoefficients(readVerifiedPhysicalCache(cache,sha),dir);}
