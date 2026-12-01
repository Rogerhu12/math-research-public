'use strict';
// Browser-independent production, with literal dyadic finite-field identity.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const H=require('./3f95_strong_waist_equator_bearing_physical.cjs');
const T=require('./3f95_strong_waist_outer_metric_panel_taylor.cjs');
const Q=require('./3f95_strong_waist_equator_bearing_continuous_gram.cjs');
function scaled(x){if(!Number.isFinite(x))throw Error('nonfinite trace');const b=Buffer.alloc(8);b.writeDoubleLE(x);const a=b.readBigUInt64LE(),E=Number(a>>52n&2047n);let m=a&((1n<<52n)-1n);if(E)m=(m+(1n<<52n))<<BigInt(E-1);return a>>63n?-m:m;}
function compareSeams(a,b,h,degree){let bound=0n;
 for(let ax=0;ax<3;ax++){let sum=0n;for(let l=0;l<a.length;l++){for(let k=0;k<=2*degree;k++){
 if(scaled(a[l][0][ax][k])!==scaled(b[l][0][ax][k])||scaled(a[l][1][ax][k])!==-scaled(b[l][1][ax][k]))throw Error('broken first seam');
 let d=391n*(scaled(b[l][2][ax][k])-scaled(a[l][2][ax][k]))-800n*scaled(b[l][1][ax][k]);sum+=d<0n?-d:d;
 }}if(sum>bound)bound=sum;}
 // Convert the exact numerator outward and divide by 391*2^1074.
 const q=Number((bound>>600n)+1n)*2**-474/391*(1+1e-14);
 // The positive-side seam acceleration alone is adjusted by -d/391.
 // A quintic with zero other Hermite data has last-cell amplitude <= h^2*q,
 // first v derivative <= 6*h*q, angular first derivative <= degree*h^2*q.
 return{component_acceleration:q,dv:6*h*q,du:degree*h*h*q};}
function run(root){fs.mkdirSync(root,{recursive:true});const model=C.shooting(),results=[],tab=T.tableWith(T.arithmetic(),16,25,65,10,1024);
 for(const [td,N,M,degree,nt] of [[8,128,40,53,32],[16,256,80,103,64]]){
 const opts={end:.64,startNum:16,startDen:25,N,M,degree,cells:65,sub:12,b4:.015,b8:0,six:0},grid=Q.grid(32,1024,nt,degree,td,10);let neg;const row=[];
 for(const side of [-1,1]){const fields=Array.from({length:td+1},(_,j)=>H.produce(model,(1-Math.cos(Math.PI*j/td))/2,side,opts));
 const trace=Q.timeTrace(fields),digest=crypto.createHash('sha256');if(require('node:os').endianness()!=='LE')throw Error('requires little endian');
 for(const node of trace)for(const time of node)for(const rad of time)for(const axis of rad)digest.update(Buffer.from(axis.buffer,axis.byteOffset,axis.byteLength));
 const id=digest.digest('hex');const box=Q.cover(side,opts,fields,tab,grid,r=>console.log(JSON.stringify(r)));
 const rec={...box,physical_sha:id,shape_order:'descending v, Chebyshev order, v derivative, Cartesian, real Fourier',model,metric:'b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db'};
 if(side<0)neg=trace[0];else{const fix=compareSeams(neg,trace[0],.36/65,degree);rec.seam=fix;
 // Conservative unwhitened-to-whitened correction: E, G lower norms > 1 on this band.
 // This last condition is checked on all target cells below.
 if(tab.polynomials.some(t=>Q.target(t).lod.some(v=>v<1)))throw Error('seam rank floor');
 const d=Math.sqrt(3)*Math.hypot(fix.dv,fix.du);rec.seam_gram_padding=(2*Math.sqrt(1+box.upper)+d)*d*(1+1e-14);
 rec.upper_after_exact_glue=box.upper+rec.seam_gram_padding+1e-16;rec.point_after_exact_glue=Math.max(0,box.point-rec.seam_gram_padding-1e-16);}
 const name='layer-'+td+'-'+(side<0?'negative':'positive')+'.json';fs.writeFileSync(path.join(root,name),JSON.stringify(rec,null,2)+'\n');console.log(JSON.stringify(rec));row.push(rec);
 }results.push({td,peak:Math.max(row[0].upper,row[1].upper_after_exact_glue),point:Math.max(row[0].point,row[1].point_after_exact_glue)});
 fs.writeFileSync(path.join(root,'summary.json'),JSON.stringify(results,null,2)+'\n');
 }}
if(require.main===module)run(process.argv[2]);module.exports={run,compareSeams};
