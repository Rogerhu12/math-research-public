"use strict";
/* Reprice the previously proved terminal bounds by exact scalar identities.
 * No finite polynomial, trace, composition, original field, or true bridge
 * coefficient is reconstructed. All angular order-two vector posteriors are
 * retained from the paid receipt. The real six-kernel surface is unchanged.
 *
 * CLI: node consume_repriced_bridge.cjs OLD_DIRECTIONAL_DIR REPRICED.json
 *                                    EXPECTED_REPRICED_SHA256 OUT_DIR
 * EXPECTED_REPRICED_SHA256 must be fixed by the published actual run binding.
 */
const fr=require("./common_finite_collar_frenet.cjs"),u=require("./uniform_shoulder_terminal_jets.cjs");
const q=fr.q,parse=u.parse,zero=q(0),two=q(2),four=q(4);
const min=(...xs)=>xs.reduce((a,b)=>a.cmp(b)<=0?a:b);
const same=(a,b,message)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(message);};
const nonnegative=(x,message)=>{if(x.n<0n)throw Error(message);return x;};
const integer=x=>{if(x?.scale_bits!==240||typeof x.integer!=="string"||!/^\d+$/.test(x.integer))throw Error("A paid nonnegative 240-bit bound is required");return q(BigInt(x.integer),1n<<240n);};
const IDS={
 field:"6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",
 curve:"bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9",
 packet:"7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc",
 old_receipt:"b3da4a3ff63dc3a32876d19a2b48bc53a2f8a55fdd8dd660185d9cff7f906cd9",
 old_finite:"31a499cad342e24abb6ee66c37032f4c04ba6f2d9ca136e81436cc15967dcd72",
 old_bridge:"72a84764e8418817d79802964547b79dfcd95837a08a01386445de6d2f1d2df1",
 repricer_source:"ac4740582c162bd5a25a922d898993fdf1fe4ce3861ba4463813a78f119b179b"
};
const PARENTS={
 packet:IDS.packet,
 bvp:"52fea863030f1de94da83a2f9b9f17bdf5e8e309f5ed27670c40d10125d84dbf",
 refined:"2a673e4d171414c06e227b4bade02d6ac1be01f26455cbad0494383c981e37e7",
 skew:"b407df7bad9722ab62b942c9f3a59bff95779747ca3cbf6f4624f741a3bdcd99",
 tangent:"b05d0053b33e84a47c63af64da00209a27851c30a7ac9988dc000bdfd479679b"
};
const PINS={
 "common_finite_collar_frenet.cjs":"658c530bdf3d3a68e8eb8733982df59aad9f67a801cc3f9cbc54cdcfd3727ecd",
 "keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e",
 "uniform_shoulder_terminal_jets.cjs":"99c7f907dd2d6991f9f323f183fc8ea3d6601b47f6b0979234a29ed0f33ffdcb",
 "structured_uniform_terminal_jets.cjs":"6a7ea9d76c2656375c46a5dd8fabeab8e3851cc4b72cbf2d3231c87c7ca79713",
 "segmented_cone_bridge.cjs":"139daf7921927efe045f41188acf01579dd71eb528ed5b1b8c113e77f51a53cb",
 "consume_directional_mean_terminal.cjs":"2a8529ddb785711a45bf2a4a82cf3516405b00877db1ba91367bf547f43a4eda",
 "reprice_terminal_paid_moments.cjs":IDS.repricer_source
};
function derive(old,finite,repriced){
 if(old.identity?.field!==IDS.field||old.identity?.curve!==IDS.curve||old.identity?.packet_sha256!==IDS.packet||
    old.complete_original_terminal_circle!==true||old.original_surface_unchanged!==true||
    old.centered_finite_package_sha256!==IDS.old_finite||old.bridge_enclosure_sha256!==IDS.old_bridge)throw Error("Different old actual terminal certificate");
 same(finite.identity,old.identity,"Different paid finite-center identity");
 same(finite.placement,old.placement,"Different paid physical mean");
 if(finite.kind!=="HELD10-ORIGINAL-CENTERED-TERMINAL-DIFFERENCES-v1")throw Error("Different finite bundle");
 if(repriced.kind!=="HELD10-BOUND-TERMINAL-PAID-MOMENT-REPRICING-v1"||repriced.source_sha256!==IDS.repricer_source||
    repriced.packet_sha256!==IDS.packet||repriced.identity?.field!==IDS.field||repriced.identity?.curve!==IDS.curve||
    repriced.external_body_proof_binding_verified!==true||repriced.complete_external_body_endpoint!==true)throw Error("Unpaid external endpoint or repricing");
 same(repriced.original_scalar_inputs,PARENTS,"Different original paid scalar moments");
 same(repriced.physical_end,old.identity.physical_end,"Different original physical cut");
 const before=Object.fromEntries(Object.entries(old.posterior).map(([k,v])=>[k,parse(v)]));
 const supplied=Object.fromEntries(Object.entries(repriced.posterior).map(([k,v])=>[k,parse(v)]));
 for(const key of ["frame","position","A","B","Au","Bu"])if(!before[key]||!supplied[key]||before[key].n<0n||supplied[key].n<0n)throw Error("Incomplete nonnegative posteriors");
 if(before.frame.n<=0n)throw Error("Cannot recover finite coefficients from a zero old frame bound");
 for(const key of ["Au","Bu"]){
  if(before[key].cmp(supplied[key])||repriced["original_"+key]!==old.posterior[key])throw Error("An original angular derivative posterior changed");
 }
 const H=min(parse(old.directional.centered_horizontal_error),integer(repriced.selected.original_centered_horizontal_position_bound));
 const V=min(parse(old.directional.centered_vertical_error),integer(repriced.selected.original_centered_vertical_position_bound));
 const E=min(before.frame,supplied.frame),Z=min(before.position,supplied.position,u.sqrtUp(H.pow(2).add(V.pow(2)))),A=min(before.A,supplied.A),B=min(before.B,supplied.B);
 const rho=finite.posterior_vectors.map(row=>row.map(parse));
 if(rho.length!==3||rho.some(row=>row.length!==3||row.some(x=>x.n<0n)))throw Error("Incomplete old vector posterior matrix");
 if(rho[0][0].cmp(before.position)||rho[1][0].cmp(before.frame))throw Error("Old scalar/vector posterior identity failed");
 const wn=parse(old.posterior_coefficients.position_body_norm);
 if(rho[0][1].cmp(before.B.add(before.frame.mul(wn))))throw Error("Old position derivative identity failed");
 const l=nonnegative(rho[2][0].div(before.frame),"Negative finite L norm");
 const c11=nonnegative(rho[1][1].sub(before.A).div(before.frame),"Negative finite first-connection norm");
 const c21=nonnegative(rho[2][1].sub(l.mul(before.A)).div(before.frame),"Negative finite Xss angular norm");
 const next=rho.map(row=>row.slice());
 next[0][0]=Z;next[0][1]=B.add(E.mul(wn));
 next[1][0]=E;next[1][1]=A.add(E.mul(c11));
 next[2][0]=l.mul(E);next[2][1]=l.mul(A).add(E.mul(c21));
 const delta=next.map((row,j)=>row.map((x,d)=>{nonnegative(x,"Negative new vector bound");if(x.cmp(rho[j][d])>0)throw Error("A selected new vector bound exceeds its paid old bound");return x.sub(rho[j][d]);}));
 const actual=JSON.parse(JSON.stringify(old.actual));
 if(actual.physical_vertical_mean_centered!==true)throw Error("The old exact placement is not physically centered");
 const [n1,n2]=actual.normal_derivative_bounds.map(parse);
 nonnegative(n1,"Negative n1");nonnegative(n2,"Negative n2");
 for(let j=0;j<3;j++){
  const z=delta[j],scalar=[z[0],z[1].add(n1.mul(z[0])),z[2].add(n1.mul(z[1]).mul(two)).add(n2.mul(z[0]))];
  const projection=[z[0],z[1].add(n1.mul(z[0]).mul(two)),z[2].add(n1.mul(z[1]).mul(four)).add(n2.add(n1.pow(2)).mul(z[0]).mul(two))];
  for(const key of ["ambient","normal_scalar","normal_vector","tangent_vector","separated_posterior_vector"]){
   for(let d=0;d<3;d++){
    if(j===0&&d===0&&["normal_scalar","normal_vector","tangent_vector"].includes(key))continue;
    if(j===1&&d===0&&key==="tangent_vector")continue;
    const change=key==="normal_scalar"?scalar[d]:["normal_vector","tangent_vector"].includes(key)?projection[d]:z[d];
    actual.bounds[j][key][d]=nonnegative(parse(old.actual.bounds[j][key][d]).add(change),"A frozen finite term became negative").toString();
   }
  }
 }
 const nxy=parse(old.directional.original_normal_horizontal_bound);
 const oldNP=parse(old.directional.normal_position_error),oldTP=parse(old.directional.tangent_position_error);
 const NP=min(oldNP,Z,V.add(nxy.mul(H))),TP=min(oldTP,Z,H.add(nxy.mul(V)));
 for(const [key,was,now]of [["normal_scalar",oldNP,NP],["normal_vector",oldNP,NP],["tangent_vector",oldTP,TP]]){
  const fixed=nonnegative(parse(old.actual.bounds[0][key][0]).sub(was),"Changed manually separated position term");
  actual.bounds[0][key][0]=fixed.add(now).toString();
 }
 const a=parse(old.directional.finite_target.a),beta=parse(old.directional.finite_target.beta),tau=parse(old.directional.finite_target.tau);
 const candidates=repriced.results.map(x=>{
  if(x.position_order!==256||x.original_true_surface_unchanged!==true||x.original_paid_moments_reused_exactly!==true||
     x.frozen_producer_sum_identities_verified!==true||x.finite_polynomials_reconstructed!==false||x.original_30_compositions_recomputed!==false)throw Error("Different repriced original-frame semantics");
  const EA=integer(x.original_A_error),constant=integer(x.angular_target_gap_constant),coefficient=integer(x.angular_target_gap_coefficient);
  const radial=a.add(EA).pow(2).div(two),angular=beta.add(constant).add(tau.mul(coefficient));
  return {frame_order:x.frame_order,original_A_error:EA.toString(),angular_constant:constant.toString(),angular_coefficient:coefficient.toString(),
   radial_unit_gram_projection:radial.toString(),angular_projection:angular.toString(),unit_gram_tangent:u.sqrtUp(radial.pow(2).add(angular.pow(2))).toString()};
 });
 if(candidates.length!==2||new Set(candidates.map(x=>x.frame_order)).size!==2||candidates.some(x=>![128,256].includes(x.frame_order)))throw Error("Missing paired paid repricing candidates");
 const baseT=nonnegative(parse(old.directional.old_radial_tangent).sub(before.frame),"Changed old radial tangent arithmetic").add(E);
 const newT=min(parse(old.actual.bounds[1].tangent_vector[0]),baseT,...candidates.map(x=>parse(x.unit_gram_tangent)));
 actual.bounds[1].tangent_vector[0]=newT.toString();
 for(let j=0;j<3;j++)for(const key of Object.keys(actual.bounds[j]))for(let d=0;d<3;d++){
  const now=parse(actual.bounds[j][key][d]),was=parse(old.actual.bounds[j][key][d]);
  if(now.n<0n||now.cmp(was)>0)throw Error("A claimed sharpened full jet bound increased");
 }
 actual.display=actual.bounds.map(row=>Object.fromEntries(Object.entries(row).map(([key,x])=>[key,x.map(v=>parse(v).num())])));
 return {actual,posterior:{...old.posterior,frame:E.toString(),position:Z.toString(),A:A.toString(),B:B.toString()},
  posterior_vectors:next.map(row=>row.map(x=>x.toString())),
  exact_recovered_finite_coefficients:{position_body_norm:wn.toString(),L_norm:l.toString(),first_connection_norm:c11.toString(),Xss_angular_norm:c21.toString()},
  directional:{original_normal_horizontal_bound:nxy.toString(),centered_horizontal_error:H.toString(),centered_vertical_error:V.toString(),
   normal_position_error:NP.toString(),tangent_position_error:TP.toString(),finite_target:old.directional.finite_target,
   original_independent_radial_tangent:old.actual.bounds[1].tangent_vector[0],repriced_base_radial_tangent:baseT.toString(),candidates,
   selected_radial_tangent:newT.toString(),second_angular_vector_posteriors_retained:true},
  all_bounds_no_larger_than_original:true,finite_physical_mean_unchanged:true,finite_centers_unchanged:true};
}
function run(oldDir,repricingFile,expectedSHA,outDir){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),hash=x=>crypto.createHash("sha256").update(x).digest("hex");
 if(typeof expectedSHA!=="string"||!/^[0-9a-f]{64}$/.test(expectedSHA))throw Error("Pin the actual repricing receipt SHA in the published run");
 const read=(file,want)=>{const bytes=fs.readFileSync(file);if(hash(bytes)!==want)throw Error("Changed paid file: "+file);return JSON.parse(bytes);};
 for(const [name,want]of Object.entries(PINS))if(hash(fs.readFileSync(path.join(__dirname,name)))!==want)throw Error("Changed paid scalar formula: "+name);
 const old=read(path.join(oldDir,"directional-mean-terminal.json"),IDS.old_receipt),finite=read(path.join(oldDir,"centered-finite-differences.json"),IDS.old_finite);
 const oldBridge=read(path.join(oldDir,"directional-cone-bridge.json"),IDS.old_bridge),repriced=read(repricingFile,expectedSHA);
 const result=derive(old,finite,repriced),bridge=require("./segmented_cone_bridge.cjs").certify(result.actual);
 same(bridge.base,oldBridge.base,"Different paid original cone geometry");
 same(bridge.widths,oldBridge.widths,"Different exact six bridge widths/kernels");
 if(bridge.rows.length!==120||parse(bridge.exact.metric).cmp(parse(oldBridge.exact.metric))>0)throw Error("Changed bridge domain or an increased metric bound");
 const source=hash(fs.readFileSync(__filename)),identity={field:IDS.field,curve:IDS.curve,packet_sha256:IDS.packet,
  parent_directional_receipt_sha256:IDS.old_receipt,parent_centered_finite_package_sha256:IDS.old_finite,parent_bridge_sha256:IDS.old_bridge,
  repriced_moments_sha256:expectedSHA,external_endpoint_sha256:repriced.external_endpoint_sha256,external_endpoint_identity:repriced.external_endpoint_identity,
  external_binding_sha256:repriced.external_binding_sha256,physical_end:old.identity.physical_end,sources:{...PINS,"consume_repriced_bridge.cjs":source},
  node:process.version,v8:process.versions.v8};
 bridge.identity=identity;bridge.actual_original_terminal_consumed=true;bridge.accurate_surface_definition_unchanged=true;
 bridge.true_coefficients="The same original real ODE two-jet differences and the same true physical-u mean as R298; no coefficient changes.";
 const write=(name,x)=>{const file=path.join(outDir,name);if(fs.existsSync(file))throw Error("Preserve an existing paid output");fs.writeFileSync(file,JSON.stringify(x,null,2)+"\n");return hash(fs.readFileSync(file));};
 fs.mkdirSync(outDir,{recursive:true});const bridgeSHA=write("repriced-cone-bridge.json",bridge);
 const receipt={kind:"HELD10-PAID-SCALAR-TERMINAL-AND-SAME-BRIDGE-REPRICING-v1",identity,placement:old.placement,...result,
  bridge_enclosure_sha256:bridgeSHA,bridge_metric_budget_met:bridge.metric_budget_met,bridge_geometry_budget_met:bridge.geometry_budget_met,
  original_scalar_inputs:PARENTS,old_vector_second_angular_posteriors_retained:true,original_Au_Bu_retained:true,
  weighted_compositions_reused_without_evaluation:18,uniform_compositions_reused_without_evaluation:12,new_compositions:0,new_finite_polynomial_evaluations:0,
  complete_original_terminal_circle:true,original_surface_unchanged:true,global_surface_proof:"R298; this receipt only sharpens its same accurate surface",
  closed_surface_complete:false};
 const receiptSHA=write("repriced-mean-terminal.json",receipt);
 write("outputs.json",{"repriced-mean-terminal.json":receiptSHA,"repriced-cone-bridge.json":bridgeSHA});
 console.log(JSON.stringify({stage:"same_accurate_bridge_scalar_repricing_complete",receipt_sha256:receiptSHA,bridge_enclosure_sha256:bridgeSHA,
  repriced_moments_sha256:expectedSHA,external_endpoint_sha256:repriced.external_endpoint_sha256,source_sha256:source,
  placement_unchanged:true,actual_display:result.actual.display,posterior:result.posterior,directional:result.directional,
  bridge_display:bridge.display,bridge_metric_budget_met:bridge.metric_budget_met,bridge_geometry_budget_met:bridge.geometry_budget_met,
  continuous_bridge_intervals:bridge.rows.length,new_compositions:0,new_finite_polynomial_evaluations:0,accurate_surface_definition_unchanged:true}));
 return receipt;
}
module.exports={derive,run,IDS,PARENTS,PINS};
if(require.main===module)run(...process.argv.slice(2));
