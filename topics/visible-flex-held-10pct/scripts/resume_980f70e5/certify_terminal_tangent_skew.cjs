"use strict";
/*
 * Tangential action of the actual terminal-frame error.
 * Frozen spatial-skew mathematics is read-only captured; removing the capture
 * insertion must recover its exact source. The already-paid scalar result
 * must remain byte-for-byte equal after JSON serialization.
 */
const p=require("./certified_signed_polynomial.cjs"),skew=require("./certify_terminal_spatial_skew.cjs");
const S=p.SCALE,prod=p.productUp,out=x=>({integer:x.toString(),scale_bits:240,decimal_upper:p.decimalUp(x,24)});
const expected="fb1c228afee6aca90d01627eb27e49329e9d162b4947c4a1338370c9fdd0bcb4";
function captured(packet,bvp,refined,paid){
 const fs=require("node:fs"),crypto=require("node:crypto"),source=fs.readFileSync(require.resolve("./certify_terminal_spatial_skew.cjs"),"utf8");
 if(crypto.createHash("sha256").update(source).digest("hex")!==expected)throw Error("Changed frozen spatial-skew mathematics");
 const marker=" const t0=bvp.atQuarter(sel[7].trace,0).sub(ONE),tq=bvp.atQuarter(sel[6].trace,1).add(ONE);";
 if(source.split(marker).length!==2)throw Error("Ambiguous read-only capture");
 const insertion=" __held10_capture({AA,TT,K,gram,w,symmetric,inv,bestCut,forcing,sel});\n";
 const instrumented=source.replace(marker,insertion+marker);
 if(instrumented.replace(insertion,"")!==source)throw Error("Capture altered scientific source");
 let data;const module={exports:{}};
 new Function("require","module","__held10_capture",instrumented)(require,module,x=>{if(data)throw Error("Repeated capture");data=x;});
 const result=module.exports.evaluate(packet,bvp,refined);
 if(!data||JSON.stringify(result)!==JSON.stringify(paid))throw Error("Changed actual paid spatial-skew posterior");
 return data;
}
function evaluate(packet,bvp,refined,paid){
 const d=captured(packet,bvp,refined,paid),dot=(a,b)=>a.map((x,i)=>p.mul(x,b[i])).reduce(p.add);
 const V=skew.cross(d.AA,d.TT),xy=skew.norm(V.slice(0,2)),zz=p.bound(V[2]);
 // For x=2t(1-t) in [0,1/2], maximize xy*sqrt(1-x)+zz*x.
 // If 2zz^2>=xy^2 its derivative is nonnegative on this whole interval.
 const monotone=2n*zz*zz>=xy*xy;
 const envelope=monotone?p.ceil(p.normUp([xy,xy]),2n)+p.ceil(zz,2n):xy+p.ceil(zz,2n);
 const known=p.bound(dot(d.K,V)),unknown=p.ceil(prod(d.forcing,envelope)*11n,7n),tNorm=skew.norm(d.TT);
 const correction=prod(prod(d.w,d.gram)+d.symmetric,d.inv),quadratic=prod(correction,tNorm);
 const finiteTangentAction=known+unknown+quadratic;
 const deletedA=p.normUp(d.sel.slice(3,6).map(x=>x.removed)),deletedT=p.normUp(d.sel.slice(6,9).map(x=>x.removed));
 const constant=finiteTangentAction+prod(deletedT,d.bestCut)+deletedA,coefficient=d.bestCut,originalAError=d.bestCut+deletedA;
 return {
  kind:"HELD10-TANGENTIAL-SPATIAL-SKEW-v1",frame_order:paid.frame_order,position_order:256,all_body_words_retained:true,body_frequency_max:paid.body_frequency_max,
  original_spatial_skew_result_reproduced_exactly:true,frozen_source_capture_was_read_only:true,
  finite_A_cross_T_horizontal:out(xy),finite_A_cross_T_vertical:out(zz),two_axis_direction_envelope:out(envelope),direction_envelope_monotone:monotone,
  finite_tangent_known_spatial_skew:out(known),finite_tangent_unknown_spatial_skew:out(unknown),finite_tangent_gram_and_quadratic:out(quadratic),
  finite_tangent_projection_of_true_A_error:out(finiteTangentAction),deleted_original_A:out(deletedA),deleted_original_T:out(deletedT),
  original_A_error:out(originalAError),angular_target_gap_constant:out(constant),angular_target_gap_coefficient:out(coefficient),
  required_target_gap_definition:"tau >= sup_u |t_C(u)-That_original_packet256(u)|; t_C is an exactly unit cone angular tangent",
  resulting_true_angular_error:"|t_C dot (A-Ahat_original256)| <= angular_target_gap_constant + tau*angular_target_gap_coefficient",
  exact_radial_gram_identity:"C_s dot (A-C_s) = -|A-C_s|^2/2, provided |A|=|C_s|=1",
  target_cone_gap_has_not_been_paid_here:true,original_true_surface_unchanged:true,new_primal_solved:false,whole_shoulder_recomputed:false,closed_surface_complete:false
 };
}
function tangentBound(result,nominalAngular,nominalVector,targetGap){
 const x=[nominalAngular,nominalVector,targetGap].map(BigInt);if(x.some(y=>y<0n))throw Error("Negative upper bound");
 const [angular,vector,tau]=x,realVector=vector+BigInt(result.original_A_error.integer);
 const radial=p.ceil(prod(realVector,realVector),2n),tangent=angular+BigInt(result.angular_target_gap_constant.integer)+prod(tau,BigInt(result.angular_target_gap_coefficient.integer));
 return {radial:out(radial),angular:out(tangent),tangential_norm:out(p.normUp([radial,tangent])),true_vector:out(realVector)};
}
function run(args){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 if(args.length!==9)throw Error("Expected PACKET SHA BVP SHA REFINED SHA SKEW SHA OUT");
 const [packetFile,packetSHA,bvpFile,bvpSHA,refinedFile,refinedSHA,skewFile,skewSHA,outfile]=args;
 const bytes=[packetFile,bvpFile,refinedFile,skewFile].map(f=>fs.readFileSync(f)),hashes=[packetSHA,bvpSHA,refinedSHA,skewSHA];
 if(bytes.some((b,i)=>hash(b)!==hashes[i]))throw Error("Changed already-paid terminal input");
 const [packet,bvp,refined,paid]=bytes.map(b=>JSON.parse(b));
 if(packetSHA!=="7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc"||bvp.packet_sha256!==packetSHA||refined.packet_sha256!==packetSHA||paid.packet_sha256!==packetSHA||refined.paid_bvp_sha256!==bvpSHA||paid.paid_bvp_sha256!==bvpSHA||paid.paid_refinement_sha256!==refinedSHA||paid.source_sha256!==expected||[bvp,refined,paid].some(r=>JSON.stringify(r.identity)!==JSON.stringify(packet.identity)))throw Error("Different original-field identities");
 const sources={"certify_terminal_spatial_skew.cjs":expected,"certify_terminal_angular_bvp.cjs":"7f88ae453886dbf056b8f568c968273d1425a222c0a8e38c69ce002a4cf51a9b","refine_terminal_angular_bvp.cjs":"142850ac958dc8cc414414d69c26975edbbaf7e2ce7b5583265b52ea0f7380a4","certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e"};
 for(const [name,want]of Object.entries(sources))if(hash(fs.readFileSync(path.join(__dirname,name)))!==want)throw Error("Changed scientific source: "+name);
 const result={packet_sha256:packetSHA,paid_bvp_sha256:bvpSHA,paid_refinement_sha256:refinedSHA,paid_spatial_skew_sha256:skewSHA,identity:packet.identity,sources,source_sha256:hash(fs.readFileSync(__filename)),results:paid.results.map(z=>{
  const b=bvp.results.find(x=>x.frame_order===z.frame_order),r=refined.results.find(x=>x.frame_order===z.frame_order);if(!b||!r)throw Error("Missing paired posterior");return evaluate(packet,b,r,z);
 })};
 if(fs.existsSync(outfile))throw Error("Preserve original directional result");fs.writeFileSync(outfile,JSON.stringify(result,null,2)+"\n");console.log(JSON.stringify(result));return result;
}
if(require.main===module)run(process.argv.slice(2));
module.exports={evaluate,tangentBound,run};
