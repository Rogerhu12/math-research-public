"use strict";
/*
 * Scalar-only reuse of paid terminal residual/primitive/Gram moments.
 * New A/B must come from a complete same-trial endpoint certificate.
 * No finite matrix, Cartesian trace, composition, or primal is reconstructed.
 */
const p=require("./certified_signed_polynomial.cjs");
const S=p.SCALE,prod=p.productUp,min=(a,b)=>a<b?a:b,L=x=>p.ceil(11n*x,7n),half=x=>p.ceil(x,2n),out=x=>({integer:x.toString(),scale_bits:240,decimal_upper:p.decimalUp(x,24)});
const val=x=>{if(!x||x.scale_bits!==240)throw Error("A paid 240-bit bound is required");const a=BigInt(x.integer);if(a<0n)throw Error("Negative bound");return a;};
const nonnegative=(x,what)=>{if(x<0n)throw Error("Inconsistent frozen sum: "+what);return x;};
const same=(a,b,what)=>{if(a!==b)throw Error("Changed frozen identity: "+what);};
function derive(b,r,s,t){
 if([r,s,t].some(x=>x.frame_order!==b.frame_order||x.position_order!==256))throw Error("Different paired terminal validations");
 const oldA=val(b.body_frame_posterior),oldB=val(b.body_position_posterior),oldE=val(r.validation_frame_operator_bound),oldH=S+oldE,rho=val(b.residual_frobenius),G=val(s.finite_frame_gram_frobenius),K=val(s.known_spatial_skew_primitive);
 if(oldE>=S)throw Error("The paid prior does not prove an invertible validation frame");
 same(oldE,val(s.old_validation_frame_operator_bound),"old frame prior");
 const oldForcing=val(s.unknown_spatial_skew_forcing),epsilonK=nonnegative(oldForcing-prod(prod(oldH,oldH),oldA)-prod(oldE,prod(oldH,oldA)+rho),"epsilon_k");
 const oldW=K+L(oldForcing),oldSym=half(G+prod(oldE,oldE)),oldInv=p.quotientUp(S,S-oldE);
 same(oldW,val(s.actual_spatial_skew_vector),"spatial primitive sum");same(oldSym,val(s.symmetric_D_minus_Gram_bound),"symmetric Gram sum");
 same(prod(oldW+oldSym,oldInv),val(s.new_validation_frame_operator_bound),"old skew frame result");
 const oldCA=prod(prod(oldW,G)+oldSym,oldInv),oldGeom=val(s.position_quadratic_and_gram_remainder),arithmetic=val(s.position_finite_arithmetic_remainder);
 const oldRest=oldB+oldGeom+arithmetic,knownXY=val(s.exact_position_primitive_horizontal),knownZ=val(s.exact_position_primitive_vertical),uxy=val(s.horizontal_velocity),uz=val(s.vertical_velocity);
 same(p.ceil(prod(oldForcing,p.ceil(uxy,3n)+uz)*121n,49n),val(s.horizontal_directional_skew_fee),"horizontal skew fee");
 same(half(p.ceil(prod(oldForcing,uxy)*121n,49n)),val(s.vertical_directional_skew_fee),"vertical skew fee");
 const deletedXY=nonnegative(val(s.original_centered_horizontal_position_bound)-knownXY-val(s.horizontal_directional_skew_fee)-L(oldRest),"original horizontal projection");
 const deletedZ=nonnegative(val(s.original_centered_vertical_position_bound)-knownZ-val(s.vertical_directional_skew_fee)-half(L(oldRest)),"original vertical projection");
 const removed=val(b.validation_frame_removed_frobenius),priorE=min(oldE,val(s.new_validation_frame_operator_bound));
 same(priorE+removed,val(s.best_original_frame_operator_bound),"best original frame return");
 const removedA=val(t.deleted_original_A),removedT=val(t.deleted_original_T);
 same(removedA,val(b.validation_frame_removed_columns[0]),"A return");same(removedT,val(b.validation_frame_removed_columns[1]),"T return");
 same(val(t.angular_target_gap_coefficient),priorE,"old target-gap coefficient");
 same(val(t.original_A_error),priorE+removedA,"old A return");
 same(val(t.angular_target_gap_constant),val(t.finite_tangent_projection_of_true_A_error)+prod(removedT,priorE)+removedA,"old angular return");
 same(val(t.finite_tangent_unknown_spatial_skew),L(prod(oldForcing,val(t.two_axis_direction_envelope))),"old angular unknown fee");
 // Exact frozen product implies oldGeom*S/oldCA >= the old finite |vhat| bound.
 // The independent U/inverse estimate also works in the exact-zero case.
 const priorInv=p.quotientUp(S,S-priorE),velocityFromU=prod(p.normUp([uxy,uz]),priorInv);
 const velocity=oldCA>0n?min(velocityFromU,p.ceil(oldGeom*S,oldCA)):velocityFromU;
 return{oldA,oldB,oldE,priorE,rho,G,K,epsilonK,knownXY,knownZ,uxy,uz,arithmetic,deletedXY,deletedZ,removed,removedA,removedT,velocity,
  knownAngular:val(t.finite_tangent_known_spatial_skew),envelope:val(t.two_axis_direction_envelope),meanZ:val(s.known_z_forcing_mean_absolute)};
}
function reprice(b,r,s,t,newA,newB){
 const d=derive(b,r,s,t);newA=BigInt(newA);newB=BigInt(newB);if(newA<0n||newB<0n)throw Error("Negative external body posterior");
 const A=min(d.oldA,newA),B=min(d.oldB,newB),E=d.priorE,H=S+E,inv=p.quotientUp(S,S-E);
 const forcing=prod(prod(H,H),A)+prod(E,prod(H,A)+d.rho)+d.epsilonK;
 if(d.meanZ>forcing)throw Error("External posterior violates the exact two-axis mean compatibility");
 const W=d.K+L(forcing),symmetric=half(d.G+prod(E,E)),newFrame=prod(W+symmetric,inv),bestFrame=min(E,newFrame);
 const CA=prod(prod(W,d.G)+symmetric,inv),geometry=prod(CA,d.velocity),rest=B+geometry+d.arithmetic;
 const hfee=p.ceil(prod(forcing,p.ceil(d.uxy,3n)+d.uz)*121n,49n),vfee=half(p.ceil(prod(forcing,d.uxy)*121n,49n));
 const horizontal=d.knownXY+hfee+L(rest)+d.deletedXY,vertical=d.knownZ+vfee+half(L(rest))+d.deletedZ;
 // Every finite column norm is <=1+the already-paid prior operator error.
 const angular=d.knownAngular+L(prod(forcing,d.envelope))+prod(CA,H),constant=angular+prod(d.removedT,bestFrame)+d.removedA;
 return{
  kind:"HELD10-PAID-TERMINAL-SCALAR-REPRICING-v1",frame_order:b.frame_order,position_order:256,body_frequency_max:b.body_frequency_max,all_body_words_retained:true,
  supplied_body_A:out(newA),supplied_body_B:out(newB),adopted_body_A:out(A),adopted_body_B:out(B),old_independent_frame_prior:out(E),
  recovered_finite_skew_arithmetic_remainder:out(d.epsilonK),finite_velocity_upper_from_paid_scalar_moments:out(d.velocity),
  unknown_spatial_skew_forcing:out(forcing),actual_spatial_skew_vector:out(W),new_validation_frame_operator_bound:out(newFrame),validation_frame_operator_bound:out(bestFrame),
  original_frame_operator_bound:out(bestFrame+d.removed),original_centered_horizontal_position_bound:out(horizontal),original_centered_vertical_position_bound:out(vertical),original_centered_position_bound:out(p.normUp([horizontal,vertical])),
  position_quadratic_and_gram_remainder:out(geometry),horizontal_directional_skew_fee:out(hfee),vertical_directional_skew_fee:out(vfee),
  original_A_error:out(bestFrame+d.removedA),angular_target_gap_constant:out(constant),angular_target_gap_coefficient:out(bestFrame),
  finite_physical_vertical_mean:s.finite_physical_vertical_mean,true_physical_vertical_mean_interval:s.true_physical_vertical_mean_interval,centered_position_definition:s.centered_position_definition,
  position_has_an_unfixed_vertical_mean:true,uniform_errors_are_C0_only:true,finite_polynomials_reconstructed:false,original_30_compositions_recomputed:false,
  original_paid_moments_reused_exactly:true,frozen_producer_sum_identities_verified:true,external_body_bounds_require_a_complete_same_trial_proof:true,angular_derivative_posteriors_not_replaced:true,original_true_surface_unchanged:true,new_primal_solved:false,whole_shoulder_recomputed:false,closed_surface_complete:false
 };
}
const originals={
 packet:"7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc",
 bvp:"52fea863030f1de94da83a2f9b9f17bdf5e8e309f5ed27670c40d10125d84dbf",
 refined:"2a673e4d171414c06e227b4bade02d6ac1be01f26455cbad0494383c981e37e7",
 skew:"b407df7bad9722ab62b942c9f3a59bff95779747ca3cbf6f4624f741a3bdcd99",
 tangent:"b05d0053b33e84a47c63af64da00209a27851c30a7ac9988dc000bdfd479679b"
};
function validateEndpoint(packet,endpoint,binding,hash){
 if(binding.kind!=="HELD10-SAME-TRIAL-ENDPOINT-BODY-BINDING-v1"||binding.original_packet_sha256!==originals.packet||binding.endpoint_sha256!==hash||!binding.endpoint_source_sha256||Object.keys(binding.endpoint_source_sha256).length===0)throw Error("Missing explicit external proof binding");
 if(endpoint.complete_original_domain!==true||endpoint.scale_bits!==240||endpoint.completed_cells!==1182)throw Error("A probe/prefix is not a complete endpoint proof");
 for(const key of ["physical_end","covered_end"])if(JSON.stringify(endpoint[key])!==JSON.stringify(packet.physical_end))throw Error("External certificate ends at a different true physical cut");
 if(JSON.stringify(endpoint.initial?.exact_mean_shift)!==JSON.stringify(packet.exact_mean_shift))throw Error("External original mean normalization differs");
 const id=endpoint.identity||{},metric=packet.identity.metric_files;
 if(id.field_sha256!==packet.identity.field||id.trial_sha256!==metric["original.trial"]||id.partition_sha256!==metric["true-partition.jsonl.gz"])throw Error("External finite body trial or true closed-cell partition differs");
 if(endpoint.parent_metric_sha256!==metric["metric.json"]||endpoint.parent_rows_sha256!==metric["metric.json.rows.jsonl"]||endpoint.certificate_manifest_sha256!==packet.identity.metric_manifest_sha256)throw Error("External proof parent metric/rows/manifest differ from the original packet");
 if(JSON.stringify(id.source_sha256)!==JSON.stringify(binding.endpoint_source_sha256))throw Error("External proof source set differs");
 const vals=[endpoint.frame_error_upper,endpoint.body_error_upper];if(vals.some(x=>typeof x!=="string"||!/^\d+$/.test(x)))throw Error("External posterior requires nonnegative 2^-240 integers");
 return vals.map(BigInt);
}
function run(args){
 const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path"),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 if(args.length!==8)throw Error("Expected PACKET BVP REFINED SKEW TANGENT ENDPOINT BINDING OUT");
 const [packetFile,bvpFile,refFile,skewFile,tangentFile,endpointFile,bindingFile,outfile]=args,bytes=[packetFile,bvpFile,refFile,skewFile,tangentFile].map(x=>fs.readFileSync(x));
 const names=["packet","bvp","refined","skew","tangent"];
 bytes.forEach((x,i)=>{if(hash(x)!==originals[names[i]])throw Error("Changed paid scalar input "+names[i]);});
 const [packet,bvp,refined,skew,tangent]=bytes.map(x=>JSON.parse(x)),endpointBytes=fs.readFileSync(endpointFile),bindingBytes=fs.readFileSync(bindingFile),endpoint=JSON.parse(endpointBytes),binding=JSON.parse(bindingBytes);
 for(const x of [bvp,refined,skew,tangent])if(JSON.stringify(x.identity)!==JSON.stringify(packet.identity)||x.packet_sha256!==originals.packet)throw Error("Different original terminal identity");
 if(refined.paid_bvp_sha256!==originals.bvp||skew.paid_bvp_sha256!==originals.bvp||skew.paid_refinement_sha256!==originals.refined||tangent.paid_spatial_skew_sha256!==originals.skew)throw Error("Changed paid posterior chain");
 const sources={"certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88","certify_terminal_spatial_skew.cjs":"fb1c228afee6aca90d01627eb27e49329e9d162b4947c4a1338370c9fdd0bcb4","certify_terminal_tangent_skew.cjs":"1e8ae29172b96986b1cd6f99d308458914ed7a85ec74024c35589676f56d9f1b"};
 for(const [n,h]of Object.entries(sources))if(hash(fs.readFileSync(path.join(__dirname,n)))!==h)throw Error("Changed scalar formula source "+n);
 if(skew.source_sha256!==sources["certify_terminal_spatial_skew.cjs"]||tangent.source_sha256!==sources["certify_terminal_tangent_skew.cjs"])throw Error("Changed frozen scalar producer");
 if(typeof packet.posterior.Au!=="string"||typeof packet.posterior.Bu!=="string")throw Error("Original derivative posteriors must be preserved explicitly");
 const [A,B]=validateEndpoint(packet,endpoint,binding,hash(endpointBytes));
 const results=bvp.results.map(b=>{
  const r=refined.results.find(x=>x.frame_order===b.frame_order),s=skew.results.find(x=>x.frame_order===b.frame_order),t=tangent.results.find(x=>x.frame_order===b.frame_order);
  if(!r||!s||!t)throw Error("Missing paired paid validation");return reprice(b,r,s,t,A,B);
 });
 const select=key=>results.reduce((best,x)=>val(x[key])<val(best[key])?x:best,results[0]);
 const selectedFrame=select("original_frame_operator_bound"),selectedHorizontal=select("original_centered_horizontal_position_bound"),selectedVertical=select("original_centered_vertical_position_bound");
 const H=val(selectedHorizontal.original_centered_horizontal_position_bound),V=val(selectedVertical.original_centered_vertical_position_bound),position=p.normUp([H,V]);
 const adoptedA=val(results[0].adopted_body_A),adoptedB=val(results[0].adopted_body_B);
 for(const x of results)if(val(x.adopted_body_A)!==adoptedA||val(x.adopted_body_B)!==adoptedB)throw Error("Different adopted body bounds across the same field");
 const fraction=x=>x.toString()+"/"+S.toString();
 const posterior={...packet.posterior,A:fraction(adoptedA),B:fraction(adoptedB),frame:fraction(val(selectedFrame.original_frame_operator_bound)),position:fraction(position)};
 const result={
  kind:"HELD10-BOUND-TERMINAL-PAID-MOMENT-REPRICING-v1",identity:packet.identity,packet_sha256:originals.packet,
  paid_bvp_sha256:originals.bvp,paid_refinement_sha256:originals.refined,paid_spatial_skew_sha256:originals.skew,paid_tangent_skew_sha256:originals.tangent,
  original_scalar_inputs:originals,external_endpoint_sha256:hash(endpointBytes),external_binding_sha256:hash(bindingBytes),external_endpoint_identity:endpoint.identity,
  external_body_proof_binding_verified:true,complete_external_body_endpoint:true,physical_end:packet.physical_end,exact_mean_shift:packet.exact_mean_shift,
  original_Au:packet.posterior.Au,original_Bu:packet.posterior.Bu,posterior,
  posterior_semantics:"Only A/B and terminal C0 frame/physically-centered position bounds are repriced; finite original packet and all finite trace/cache descriptors are unchanged; Au/Bu are retained.",
  selected:{
   frame_order:selectedFrame.frame_order,horizontal_frame_order:selectedHorizontal.frame_order,vertical_frame_order:selectedVertical.frame_order,
   original_frame_operator_bound:selectedFrame.original_frame_operator_bound,original_centered_horizontal_position_bound:out(H),
   original_centered_vertical_position_bound:out(V),original_centered_position_bound:out(position),
   tangent_candidates:"Use the same results array with the paid target tau; each original_A_error/angular_target_gap_constant/angular_target_gap_coefficient is already returned to original packet256."
  },
  sources,source_sha256:hash(fs.readFileSync(__filename)),results};
 if(fs.existsSync(outfile))throw Error("Preserve existing repricing receipt");fs.writeFileSync(outfile,JSON.stringify(result,null,2)+"\n");console.log(JSON.stringify(result));return result;
}
if(require.main===module)run(process.argv.slice(2));
module.exports={derive,reprice,validateEndpoint,run,originals};
