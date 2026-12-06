import {closeSync,openSync,writeFileSync,writeSync} from 'node:fs';
import {join} from 'node:path';
import {timeBallAlgebra,upper} from './2026-12-06-e68bc6c3-R487-green-time-ball.mjs';
import {sampleAngularTimeModel} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
import {materialRitzCoefficients} from './2026-12-06-e68bc6c3-R487-low-schur-ritz-coefficients.mjs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
const [cache,sha,dir]=process.argv.slice(2),packet=readVerifiedPhysicalCache(cache,sha),O=6,B=timeBallAlgebra(O),e=8,
 fd=openSync(join(dir,'specific-load.bin'),'w'),head=[],ops=[],U=(a,b)=>upper(a+b);
function scalar(v){return B.fromIntervals(v.l.map((a,k)=>[a[0],v.h[k][0]]),v.error[0]);}
function point(s,i){return B.make(s.powers.map(a=>a[i]),typeof s.error==='number'?s.error:s.error[i]);}
function write(f,x){const b=Buffer.from(x.buffer);for(let i=0;i<b.length;){const n=writeSync(f,b,i,b.length-i);if(n<=0)throw Error('incomplete source stream');i+=n;}}
function observeLoad(l,r,fs,pr){
 const F=sampleAngularTimeModel(fs.F,pr.basis,O),W=sampleAngularTimeModel(fs.W,pr.basis,O),wi=scalar(fs.wi2),w2=B.inverse(wi),
  u=scalar(fs.u),out=new Float64Array(e*(O+2)),rad=new Float64Array(e),sums=new Float64Array(out.length);
 for(let i=0;i<pr.basis.size;i++){
  const a=B.sqrtInverse(point(W,i)),f=B.multiply(point(F,i),B.multiply(w2,B.multiply(a,B.multiply(a,a)))),norm=B.norm(f);
  for(let j=0;j<e;j++){
   const [coef,fee]=pr.weights[0][i][j],off=j*(O+2);
   for(let k=0;k<=O;k++){const x=coef*f.c[k];out[off+k]+=x;sums[off+k]+=Math.abs(x);}
   rad[j]=U(rad[j],upper(Math.abs(coef)*f.e+fee*norm));
  }
 }
 for(let j=0;j<e;j++){
  let er=U(upper(rad[j]*(1+4e-13)),upper(2e-7*pr.alias[j]));const off=j*(O+2);
  for(let k=0;k<=O;k++)er=U(er,upper(4e-13*sums[off+k]));out[off+O+1]=er;
 }
 write(fd,out);head.push([l,r,B.norm(wi),B.norm(u)]);
}
try{const model=materialRitzCoefficients(packet,dir,{observeLoad});if(head.length!==model.leaves)throw Error('unpaired time models');}
finally{closeSync(fd);}
writeFileSync(join(dir,'specific-load-head.json'),JSON.stringify(head));
