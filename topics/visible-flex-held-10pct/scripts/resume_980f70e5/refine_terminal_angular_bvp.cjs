"use strict";
/* Tighten only the posterior bookkeeping of one paid terminal packet.
 * Reuse all original frame residuals and primitive bounds. No primal, frame
 * integration, or original composition is repeated. Body modes stay complete.
 */
const p=require("./certified_signed_polynomial.cjs"),bvp=require("./certify_terminal_angular_bvp.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs");
const S=p.SCALE,q=(n,d=1n)=>new Q(BigInt(n),BigInt(d)),parse=x=>x instanceof Q?x:new Q(...String(x).split("/")),L=q(11,7);
const up=x=>{x=parse(x);if(x.n<0n)throw Error("Negative error");return p.ceil(x.n*S,x.d);},product=p.productUp,mulq=(a,b)=>p.ceil(a*b.n,b.d);
const min=(a,b)=>a<b?a:b,output=x=>({integer:x.toString(),scale_bits:240,decimal_upper:p.decimalUp(x,24)});
function interval(center,error){
 center=parse(center);error=parse(error);const a=p.rational(center.n,center.d);
 return new p.Poly(0,0,0,a.a,a.error+up(error));
}
function finitePrimitive(a,coordinate){
 if(a.degree!==0||a.a[a.order]!==0n)throw Error("A physical position residual must have exact zero mean");
 const parity=1-a.parity,words=Array.from({length:2*a.order+1},()=>q(0));
 for(let k=-a.order;k<=a.order;k++)if(k)words[k+a.order]=q(BigInt(a.parity?1:-1)*a.a[k+a.order],S*BigInt(k));
 const wanted=coordinate===2?0:1;
 if(parity!==(coordinate===1?1:0)||words.some((x,i)=>(Math.abs(i-a.order)%2)!==wanted&&x.n!==0n))throw Error("Physical axis or vertical-mean primitive anchor changed");
 // No integration constant is added: odd cos modes vanish at pi/2, sine
 // modes vanish at zero, and the even cosine vertical primitive has mean zero.
 return p.fromRationals(0,a.order,parity,words.map(x=>[x.n,x.d]));
}
function refine(packet,paid){
 const expected=bvp.evaluate; // the imported frozen definitions own restrictions
 if(packet.chart_inactive!==true||packet.rpp_exact_zero!==true||paid.position_order!==256)throw Error("Different terminal chart");
 const selected=packet.cartesian.map((t,i)=>bvp.restriction(t,i<3?256:paid.frame_order,i%3));
 const fs=selected.map(x=>bvp.toPoly(x.trace)),du=selected.slice(0,3).map(x=>bvp.toPoly(bvp.differentiated(x.trace)));
 const AA=fs.slice(3,6),TT=fs.slice(6,9),NN=fs.slice(9,12),body=packet.body.map(bvp.toPoly),r=interval(packet.radius_center,packet.radius_error);
 const vv=[body[3],p.add(r,body[4]),body[5]],velocity=p.normUp(vv.map(p.bound));
 const residual=du.map((x,i)=>p.sub(x,p.add(p.add(p.mul(vv[0],AA[i]),p.mul(vv[1],TT[i])),p.mul(vv[2],NN[i]))));
 if(p.normUp(residual.map(p.bound)).toString()!==paid.position_residual.integer)throw Error("Original position residual changed");
 const removed=p.normUp(selected.slice(3).map(x=>x.removed));
 if(removed.toString()!==paid.validation_frame_removed_frobenius.integer)throw Error("Original finite validation frame changed");
 const oldE=up(packet.posterior.frame),A=up(packet.posterior.A),B=up(packet.posterior.B);
 if(A.toString()!==paid.body_frame_posterior.integer||B.toString()!==paid.body_position_posterior.integer||oldE.toString()!==paid.prior_frame_bound.integer)throw Error("Original uniform states changed");
 const H=S+oldE+removed,cost=min(BigInt(paid.residual_integral_direct.integer),BigInt(paid.residual_integral_primitive.integer));
 const coefficient=product(H,A);
 const D=BigInt(paid.initial_orthogonalization.integer)+cost+mulq(coefficient,L),rotation=D+BigInt(paid.quarter_tangent_defect.integer),operatorCut=D+rotation,operatorOriginal=operatorCut+removed;
 const primitives=residual.map(finitePrimitive),primitiveXY=p.normUp(primitives.slice(0,2).map(p.bound)),primitiveZ=p.bound(primitives[2]),arithmeticResidual=p.normUp(residual.map(x=>x.error));
 const forcing=product(operatorCut,velocity)+B+arithmeticResidual;
 const deletedXY=p.normUp(selected.slice(0,2).map(x=>x.removed)),deletedZ=selected[2].removed;
 const horizontal=primitiveXY+mulq(forcing,L)+deletedXY,vertical=primitiveZ+p.ceil(mulq(forcing,L),2n)+deletedZ,position=p.normUp([horizontal,vertical]);
 return {
  kind:"HELD10-OPERATOR-AND-POSITION-PRIMITIVE-v1",frame_order:paid.frame_order,position_order:256,body_frequency_max:paid.body_frequency_max,all_body_words_retained:true,
  frame_residuals_recomputed:false,old_frame_residual_method:paid.selected_residual_method,
  old_frobenius_based_operator_bound:paid.original_frame_operator_bound,new_operator_body_forcing:output(coefficient),
  quarter_rotated_frame_operator_bound:output(D),rotation_operator_bound:output(rotation),validation_frame_operator_bound:output(operatorCut),original_frame_operator_bound:output(operatorOriginal),
  exact_position_primitive_horizontal:output(primitiveXY),exact_position_primitive_vertical:output(primitiveZ),
  position_residual_arithmetic_remainder:output(arithmeticResidual),position_nonresidual_forcing:output(forcing),
  original_centered_horizontal_position_bound:output(horizontal),original_centered_vertical_position_bound:output(vertical),original_centered_position_bound:output(position),
  finite_physical_vertical_mean:paid.finite_physical_vertical_mean,true_physical_vertical_mean_interval:paid.true_physical_vertical_mean_interval,
  centered_position_definition:paid.centered_position_definition,position_has_an_unfixed_vertical_mean:true,uniform_errors_are_C0_only:true,
  original_true_surface_unchanged:true,new_primal_solved:false,whole_shoulder_recomputed:false,closed_surface_complete:false
 };
}
function run(args){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 if(args.length!==5)throw Error("Expected PACKET PACKET_SHA PAID_BVP PAID_SHA OUT");
 const [packetFile,packetSHA,paidFile,paidSHA,out]=args,bb=fs.readFileSync(packetFile),pb=fs.readFileSync(paidFile);
 if(hash(bb)!==packetSHA||hash(pb)!==paidSHA)throw Error("Changed original packet or paid BVP");
 const packet=JSON.parse(bb),paid=JSON.parse(pb);
 if(packetSHA!=="7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc"||paid.packet_sha256!==packetSHA||JSON.stringify(paid.identity)!==JSON.stringify(packet.identity)||paid.source_sha256!=="7f88ae453886dbf056b8f568c968273d1425a222c0a8e38c69ce002a4cf51a9b")throw Error("Different actual original BVP identity");
 const sources={"certify_terminal_angular_bvp.cjs":"7f88ae453886dbf056b8f568c968273d1425a222c0a8e38c69ce002a4cf51a9b","certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e"};
 for(const [name,want]of Object.entries(sources))if(hash(fs.readFileSync(path.join(__dirname,name)))!==want)throw Error("Changed original source: "+name);
 const result={packet_sha256:packetSHA,paid_bvp_sha256:paidSHA,identity:paid.identity,sources,source_sha256:hash(fs.readFileSync(__filename)),results:paid.results.map(x=>refine(packet,x))};
 if(fs.existsSync(out))throw Error("Preserve existing refined result");fs.writeFileSync(out,JSON.stringify(result,null,2)+"\n");console.log(JSON.stringify(result));return result;
}
if(require.main===module)run(process.argv.slice(2));
module.exports={refine,finitePrimitive,run};
