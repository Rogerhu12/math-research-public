"use strict";
// The identical Cartesian algebra, now fed by the rigorously complete first-order transport.
const g=require("./joint_positive_annulus_guard.cjs"),{verify}=require("./common_5d3a_signed_interface.cjs");
function run(action,paid,annulus,collar,out){
 const fs=require("node:fs"),path=require("node:path"),kit=require("./common_5d3a_spatial_annulus.cjs"),{hash,words}=require("./joint_positive_height.cjs"),read=p=>JSON.parse(fs.readFileSync(p)),encode=x=>JSON.stringify(x)+"\n";
 const data=kit.inputs(paid),w=read(path.join(annulus,"quintic.json"));kit.validate(w);
 const signedBytes=fs.readFileSync(path.join(annulus,"signed-transport-first-order.json")),signed=JSON.parse(signedBytes),state=read(path.join(annulus,"signed-transport-first-order.json.state.json"));
 const jet=hash(words(w.jets.flat(2))),source="1cb79369f664b4c00a4e8c296eb7ec487d2a129a2bf6d0a787cb4e21e51a17c4";
 if(signed.denominator_order!==1||signed.radial_center_degree!==18||!signed.complete||signed.completed_cells!==626||signed.expected_cells!==626||signed.records.length!==626||signed.canonical!==kit.ids.canonical||signed.jet_sha256!==jet||state.source!==source||state.jet!==jet||state.completed!==626)throw Error("Incomplete or different signed field");
 for(let i=0;i<626;i++)if(signed.records[i].index!==i||signed.records[i].scale!==g.SCALE.toString()||JSON.stringify(signed.records[i].radii)!==JSON.stringify(w.radial.slice(i,i+2)))throw Error("Changed exact signed cell grid");
 const max=k=>signed.records.reduce((s,r)=>{const n=BigInt(r.exact[k]);if(n<0n)throw Error("Negative bound");return n>s?n:s;},0n).toString(),end=signed.records.at(-1).exact;
 const transport={canonical:kit.ids.canonical,jet,source_sha256:source,file_sha256:hash(signedBytes),bounds:{v_global:max("v"),vtheta_global:max("vtheta"),x_outer:end.x,phase_outer:end.phase,phase_theta_outer:end.phase_theta}};
 // Weaker strict domain bounds already proved for this identical stored jet by
 // R281. This is a theorem reference, not a reconstruction of its old JSON.
 const receipt={canonical:kit.ids.canonical,jet_sha256:jet,gradient_upper:.082,target_E_upper:1.0045,maximum_connection_error:Number(BigInt(transport.bounds.v_global))/Number(g.SCALE),maximum_normalized_tangent_error:Number(BigInt(max("x")))/Number(g.SCALE)};
 const edge=kit.boundary(w);let target,core=null;
 if(action==="outer"){
  const f=fs.readFileSync(path.join(collar,"collar.json"));if(hash(f)!=="61415eb7f9b3630c3060640f8e7584bafd9402fcd2520df769a3c0c56e12cfa1")throw Error("Different actual 5d3a finite outer map");
  target=require("./common_finite_collar_verify.cjs").exactInner(data.rim,JSON.parse(f));target.canonical_curve=kit.ids.canonical;target.field_sha256=hash(f);
  if(encode(target)!==encode(read(path.join(collar,"inner-rational.json"))))throw Error("Changed exact physical inner restriction");
 }else if(action==="inner"){
  const P=require("./keep_extended_taylor_port.cjs"),scales=data.control.polar_delta_hex.map(hex),mean=w.jets[0][0][0];if(mean!==0)throw Error("Changed single physical core placement");
  target=P.exactCartesianTrace(scales,undefined,mean);target.canonical_curve=kit.ids.canonical;
  const pay=P.inner(scales,true);if(!pay.pass)throw Error("This actual six-pole core lost its metric bound");
  core={macro:target.macro,deep:P.deepGeometry(scales,mean),metric:pay,height_origin:target.physical_shift};
 }else throw Error("Expected inner or outer");
 const contact=verify(edge,target,data.raw,data.geo,receipt,{inner:action==="inner",signed:transport});
 const output={canonical:kit.ids.canonical,field:hash(words(w.jets.flat(2))),signed_transport:transport,domain_reference:"R281, same c317 field; gradient < .082 and E < 1.0045",contact,...(core?{core}:{})};fs.writeFileSync(out,encode(output));console.log(JSON.stringify({side:action,contact,...(core?{metric:core.metric}:{} )}));return output;
}
module.exports={run};
if(require.main===module)run(...process.argv.slice(2));
