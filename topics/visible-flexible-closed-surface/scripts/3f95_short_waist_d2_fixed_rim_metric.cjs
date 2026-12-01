'use strict';

const proof=require('./3f95_short_waist_d2_equator_metric_taylor.cjs');
const rim=require('./3f95_short_waist_d2_analytic_equator_collar.cjs');
const input=require('./3f95_root_material_margin_d2_prefix.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');

function dyadic(x) {
  if(x===0)return 0n;
  const buffer=new DataView(new ArrayBuffer(8));
  buffer.setFloat64(0,x); const b=buffer.getBigUint64(0);
  const e=Number((b>>52n)&2047n), bits=(b&((1n<<52n)-1n))+(e?1n<<52n:0n);
  const p=(e?e-1075:-1074)+400;
  if(p<0 && bits% (1n<<BigInt(-p)))throw Error('coefficient below fixed-point lattice');
  const m=p<0 ? bits>>BigInt(-p) : bits<<BigInt(p);
  return b>>63n ? -m : m;
}
function analyze(body,r,angles=1024,width=1/8) {
  const scale=proof.SCALE, as=x=>Number(x)/2**400;
  const chosen={f:as((r.f[0]+r.f[1])/2n),K:as((r.K[0]+r.K[1])/2n)};
  const ff=dyadic(chosen.f);
  const uy=body.rows[0][1][0].reduce((s,x,k)=>s+BigInt(k)*dyadic(x),0n);
  const upper=r.f[1], lower=r.f[0];
  if(uy<=upper)throw Error('old equatorial point lower bound is unresolved');
  const oldLower=(uy*uy-upper*upper)*scale/(upper*upper);
  const high=(ff*ff-lower*lower)*scale/(lower*lower)+1n;
  const low=(upper*upper-ff*ff)*scale/(upper*upper)+1n;
  const newUpper=high>low?high:low;
  // The literal chosen curvature affects the true radial second trace.
  // The equatorial first form uses only the literal f and exact W.
  const correction=[0,0,0,0,0,0], off=[0,0,0,0,0,0];
  for(let j=0;j<angles;j++){
    const u=2*Math.PI*(j+.317)/angles;
    for(let i=0;i<=16;i++) {
      const v=1-width*i/16;
      rim.collar(body,chosen,v,u,width).forEach((a,k)=>{
        correction[k]=Math.max(correction[k],Math.hypot(...a));
        if(i===16)off[k]=Math.max(off[k],Math.hypot(...a));
      });
    }
  }
  // Exact twice the difference of two original support values. Only the
  // second and sixth harmonics contribute at u=0 and u=pi/2.
  const materialNumerator=2n*(35n*dyadic(body.c[0])+3n*dyadic(body.c[2]));
  return {chosen, metricBits:400, oldLower:String(oldLower),newUpper:String(newUpper),
    oldLowerDisplay:as(oldLower),newUpperDisplay:as(newUpper),
    materialLowerDisplay:Number(materialNumerator)/(105*2**400),
    materialStrictlyExceeds1929999999e10:materialNumerator*10000000000n>1929999999n*105n*scale,
    width,angles,radialSites:17,physicalCorrectionSamples:correction,innerSeam:off};
}
module.exports={analyze,dyadic};
if(require.main===module){
  const body=input.build(), coefficientSHA=observer.coefficientDigest(body);
  if(coefficientSHA!==input.registered)throw Error('original archived band SHA');
  const report=analyze(body,proof.integrate(),Number(process.argv[2]||1024));
  console.log(JSON.stringify({coefficientSHA,...report}));
}
