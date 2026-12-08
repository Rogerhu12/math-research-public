/* Reuse the exact balanced R497 determinant and time arithmetic, changing only
 * the physical Fourier test range and its angular quadrature. */
import {readFileSync, writeFileSync, unlinkSync} from 'node:fs';
import {createHash} from 'node:crypto';
const file=new URL('./2026-12-07-e68bc6c3-R570-packed-force-stream.mjs',import.meta.url);
let s=readFileSync(file,'utf8');
const hash=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
if(hash!=='f9aa4ae5b1e2c408d8a0dbcfbafa5d8ded126778'||process.argv.length!==6)throw Error('unexpected source or arguments');
function replace(a,b){if(s.split(a).length!==2)throw Error('original source anchor');s=s.replace(a,b);}
replace("const start=high?25:0,tag=high?'tail-':'packed-';","const start=47,tag='force-';");
replace('half=512,E=high?22:25','half=1024,E=308');
const first=s.indexOf(',pr=physicalGalerkinWeights('),last=s.indexOf(',a=fromFloat(state.warp)',first);
if(first<0||last<first)throw Error('weight source slice');
s=s.slice(0,first)+`;
const physical=certifiedPhysicalBasis({size:half*2,degree:1,warp:-state.warp});
if(physical.ce[1]>5e-13||physical.se[1]>5e-13||geo.ce[1]>5e-13||state.warp!==.43)throw Error('angular disk width');
const weights=[];
for(let v=0;v<N;v++){
 const a=state.warp, den=1+a*a+2*a*geo.C[1][v],density=(1-a*a)/den;
 const w=density/((v===0||v===half)?2*half:half);
 const u=physical.C[1][v], z=physical.S[1][v], row=[];
 let c=1,h=0;
 for(let j=0;j<=354;j++){
  if(j>=47)row.push([w*c,upper(w*1e-9+1e-30)]);
  const re=c*u-h*z,im=c*z+h*u;c=re;h=im;
 }
 weights.push(row);
}
// On |Im y|=.045 the Mobius radius is <1.122 and twice its density is <6.
// 6(1.122)^354 exp(-2048*.045)/(1-exp(-2048*.045)) < 1e-20.
const alias=Array(E).fill(1e-20)`+s.slice(last);
s=s.replaceAll('4e-13','1e-12');
const tmp=new URL('./.r596-high-forcing-'+process.pid+'.mjs',import.meta.url);
writeFileSync(tmp,s);
try{await import(tmp.href);}finally{unlinkSync(tmp);}
