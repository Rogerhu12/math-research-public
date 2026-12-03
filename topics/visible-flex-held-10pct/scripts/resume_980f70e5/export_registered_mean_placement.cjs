/* Export the exact selected physical-mean placement definition.
   Only the named already completed mean receipt is read; no field is solved.
   The exported configuration contains its symbolic definition and proof links,
   while the display midpoint is reported separately. */
"use strict";
const RECEIPT="fc6ca1333d461c4e37e5340621fefc94d761ed2080dd041ec1fd175cc9aa4a38";
const PACKET="7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc";
const SOURCE="574b341156b2adf2746b3809a0720af372a3d573dc7a42d4a9428efd605788c2";
function run(file,out,proofInput="mean_terminal_receipt"){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 const bytes=fs.readFileSync(file),receipt=JSON.parse(bytes),placement=require("./registered_family_vertical_placement.cjs"),id=require("./registered_family_mesh.cjs").EXPECTED;
 if(hash(bytes)!==RECEIPT||receipt.placement?.packet_sha256!==PACKET||receipt.placement?.source_sha256!==SOURCE)throw Error("Different actual selected physical-mean receipt");
 const definition={convention:placement.CONVENTION,north_cap_cone_z_shift:{
  kind:"true_terminal_physical_mean_difference",canonical_curve:id.canonical_curve,shoulder_field_sha256:id.shoulder_field_sha256,
  cut_s_exact:placement.CUT,mean_measure:"du/(2*pi)",integrand:"original_shoulder_X_z_minus_unshifted_original_cone_C_z",
  proof_input:proofInput,proof_sha256:RECEIPT,original_packet_sha256:PACKET,mean_consumer_source_sha256:SOURCE,
  interval_format:"rational_pair",interval_path:["placement","interval"],packet_identity_path:["placement","packet_sha256"],source_identity_path:["placement","source_sha256"]
 }};
 const recipe={inputs:{[proofInput]:{sha256:RECEIPT}}},paths={[proofInput]:path.resolve(file)},proofLinks={proof_files:[{input:proofInput,sha256:RECEIPT,result_id:"R295"}]};
 // proofLinks is only a list of source links; it deliberately is not a complete
 // closed-surface ledger. The final writer requires the genuine complete one.
 const bound=placement.bind(definition,recipe,paths,proofLinks);
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(definition,null,2)+"\n");
 const result={schema:"HELD10-ACTUAL-MEAN-PLACEMENT-EXPORT-v1",definition_sha256:hash(fs.readFileSync(out)),receipt_sha256:RECEIPT,packet_sha256:PACKET,source_sha256:SOURCE,
  finite_preview_value_exact:bound.finite_preview_value_exact,finite_preview_value:bound.finite_preview_value,exact_parameter_uncertainty_radius:bound.exact_parameter_uncertainty_radius,
  true_value_interval_exact:bound.true_value_interval_exact,exporter_source_sha256:hash(fs.readFileSync(__filename)),
  closed_surface_complete:false,scope:"One exact original physical-mean parameter and a separate finite display value; no shoulder-cone bridge or full family is certified."};
 fs.writeFileSync(out+".preview.json",JSON.stringify(result,null,2)+"\n");console.log(JSON.stringify(result));return result;
}
module.exports={RECEIPT,PACKET,SOURCE,run};if(require.main===module)run(...process.argv.slice(2));
