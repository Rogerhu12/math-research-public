/* Finite-value and original-label checks; the whole frame proof is not repeated. */
"use strict";
function run(file,out){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),sha=x=>crypto.createHash("sha256").update(x).digest("hex"),sampler=require("./sample_registered_shoulder_trial.cjs"),w=JSON.parse(fs.readFileSync(file)),Q=sampler.rationalHelpers();
 let assertions=0,maximumResidual=0;const check=(v,m)=>{assertions++;if(!v)throw Error(m);};
 check(w.identity.field===sampler.FIELD&&w.identity.canonical===sampler.CURVE,"Actual finite shoulder identity");
 let previous=null,maximumBound=0n;const rows=[];
 for(const ring of w.rings){
  const ell=Q.rat(ring.ell_exact);check(previous===null||Q.cmp(ell,previous)>0,"Strictly ordered original ell labels");previous=ell;
  check(ring.coefficients.length===3&&ring.coefficients.every(a=>a.length===257&&a.every(Number.isFinite)),"All original 256 modes retained");
  const bound=BigInt(ring.certified_trial_to_true_position_bound.scaled_integer);check(bound>=0n&&ring.certified_trial_to_true_position_bound.scale_bits===240,"Original proof bound");
  if(bound>maximumBound)maximumBound=bound;
  const points=[];
  for(let j=0;j<64;j++)for(const t of[0,.25,.5,.75,1]){
   const u=2*Math.PI*j/64-t*Math.PI/2,v=sampler.evaluateRing(w,ring,u);check(v.xyz.every(Number.isFinite),"Finite physical-angle value");maximumResidual=Math.max(maximumResidual,Math.abs(v.finite_inverse_residual));
   if(Q.cmp(ell,[0n,1n])===0)check(v.xyz[2]===0,"The original equator is exactly z=0, never flattened");
   if(t===0)points.push(v.xyz);
  }
  rows.push({ell_exact:ring.ell_exact,points});
 }
 check(Q.cmp(Q.rat(w.rings[0].ell_exact),[0n,1n])===0,"Original equator included");
 check(Q.cmp(Q.rat(w.rings.at(-1).ell_exact),Q.rat("7182982917234425/4503599627370496"))===0,"Accurate fixed physical cut included");
 check(maximumResidual<3e-14,"Finite inverse residual");
 const result={schema:"HELD10-PAID-SHOULDER-PREVIEW-CHECK-v1",identity:w.identity,source_packet_sha256:sha(fs.readFileSync(file)),assertions,radial_rings:w.rings.length,angular_count:64,
  maximum_observed_physical_angle_inverse_residual:maximumResidual,maximum_certified_trial_to_true_position_bound:{scaled_integer:String(maximumBound),scale_bits:240},
  original_equator_exactly_zero:true,rows,source_sha256:sha(fs.readFileSync(__filename)),
  scope:"Finite all-mode point evaluation and material-label checks only. The original trial-to-true bound is copied from its same-field frame certificate and is not a total floating vertex-error bound."};
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(result)+"\n");console.log(JSON.stringify({same_paid_shoulder_preview:true,assertions,radial_rings:w.rings.length,maximum_inverse_residual:maximumResidual,maximum_trial_to_true_position_display:Number(maximumBound)/2**240,sha256:sha(fs.readFileSync(out))}));return result;
}
module.exports={run};if(require.main===module)run(...process.argv.slice(2));
