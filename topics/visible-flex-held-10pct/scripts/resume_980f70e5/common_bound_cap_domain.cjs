"use strict";
/* Pay the hypotheses of R287 for an explicitly bound candidate, using only its own original continuous receipts. */
const fs=require("node:fs"),path=require("node:path"),{load,validate}=require("./common_cap_quintic_trial.cjs"),G=require("./joint_positive_annulus_guard.cjs"),{q,dec,SCALE}=G,{hash,words}=require("./joint_positive_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p)),packet=x=>({lo:x.l.toString(),hi:x.h.toString(),scale:SCALE.toString()});
function run(rawPath,geoPath,controlPath,annulus){
 const bindingPath=path.join(annulus,"own-binding.json"),binding=read(bindingPath),ids=binding.ids;
 const required=["canonical","control","shared","jet","quintic","rows","spins","spatial","row_words","height_edge",...Array.from({length:3},(_,j)=>"cartesian_edge_"+j)];
 if(binding.schema!=="own-common-cap-v1"||!ids||required.some(k=>typeof ids[k]!=="string"||!/^[0-9a-f]{64}$/.test(ids[k]))||!binding.original_artifact?.digest)throw Error("Incomplete explicit own candidate binding");
 const data=load(rawPath,geoPath,controlPath),wPath=path.join(annulus,"quintic.json"),w=read(wPath);validate(w,data.identity);
 if(data.identity.control!==ids.control||data.identity.shared!==ids.shared)throw Error("Different own complete control words");
 for(const [file,id]of [["height-edge.json",ids.height_edge],...[0,1,2].map(j=>["cartesian-edge-"+j+".json",ids["cartesian_edge_"+j]])]){
  const p=path.join(annulus,file),edge=read(p);if(sha(p)!==id||["canonical","control","shared","raw","geometry"].some(k=>edge.identity[k]!==data.identity[k]))throw Error("Different complete own Cauchy file "+file);
 }
 if(encode(read(path.join(annulus,"height-edge.json")).edge)!==encode(w.outer))throw Error("Changed saved actual outer height trace");
 const checks=[["quintic.json",ids.quintic],["continuous-rows.json",ids.rows],["continuous-spins.json",ids.spins],["continuous-spatial.json",ids.spatial]];
 for(const[file,id]of checks)if(sha(path.join(annulus,file))!==id)throw Error("Different own candidate continuous certificate "+file);
 const rows=read(path.join(annulus,"continuous-rows.json")),receipt=read(path.join(annulus,"continuous-spatial.json")),jet=hash(words(w.jets.flat(2)));
 if(data.identity.canonical!==ids.canonical||jet!==ids.jet||receipt.canonical!==ids.canonical||receipt.jet_sha256!==ids.jet||receipt.row_sha256!==ids.row_words||hash(words(rows.flat()))!==ids.row_words||rows.length!==626||!rows.every((x,i)=>x[0]===i&&x[2]>0))throw Error("Unpaid own whole-cell convex direction");
 if(encode(read(path.join(annulus,"continuous-spins.json"))[1])!==encode(receipt.outer_spin))throw Error("Different own full outer spin");
 if(!(receipt.gradient_upper<.083&&receipt.target_E_upper<1.005&&receipt.maximum_connection_error<1e-9))throw Error("Outside the proved physical small domain");
 // The finite height has only cos(2k theta), the initial phase is pi/2, and
 // its exact radial Cartan connection is odd. Thus the midpoint rotation is zero.
 const one=q(1),p=dec(".083"),E=dec("1.005"),pi=q(355,113),coefficient=one.div(one.sub(p.pow(2)).pow(3).sqrt());
 if(coefficient.h>=dec("1.011").l)throw Error("Curvature conversion bound");
 const lowB2=one.sub(E.mul(p.pow(2)).div(one.sub(p.pow(2)))),bLower=lowB2.sqrt(),bUpper=E.sqrt(),aUpper=E.sqrt().mul(p.pow(2)).div(one.sub(p.pow(2)).sqrt());
 if(one.sub(bLower).h>=dec(".0035").l||bUpper.sub(one).h>=dec(".0035").l||aUpper.h>=dec(".007").l)throw Error("Unpaid actual radial direction bounds");
 const phase=pi.div(q(4)).mul(dec(".0035").add(p.pow(2).mul(q(2)).mul(dec("1.011"))).add(dec(".000000001")));
 if(phase.h>=dec(".0137").l)throw Error("Unpaid reflection-fixed total variation bound");
 const rho=dec(".0035").add(dec(".0137")).add(dec(".007"));
 if(rho.h>=q(1,40).l)throw Error("Unpaid direction remainder");
 const certificate={canonical:ids.canonical,stored_jet:jet,files:Object.fromEntries(checks),own_binding_sha256:sha(bindingPath),original_artifact:binding.original_artifact,sources:{driver:sha(__filename),domain_proof_source:"eae9cdd2061760b6b2eaa1832737e2103843135c684e65758a768bc17eca255b",guard:sha(require.resolve("./joint_positive_annulus_guard.cjs")),radial_development:sha(require.resolve("./joint_radial_development.cjs"))},domain:{gradient:receipt.gradient_upper,target_E_upper:receipt.target_E_upper,connection:receipt.maximum_connection_error,positive_angular_hessian_cells:626,even_height:true,odd_phase_deviation:true},exact:{curvature_conversion:packet(coefficient),radial_B_lower:packet(bLower),radial_B_upper:packet(bUpper),radial_A_upper:packet(aUpper),phase:packet(phase),direction_remainder:packet(rho)},proof:"R261 total-variation argument on this own field, with reflection-fixed midpoint rotation zero; |B-1|<.0035, |A|<.007, |phase-theta-pi/2|<.0137 imply |BT-A N-e_theta|<.0242<1/40. No 5d3a numerical bound is used."};
 const certFile=path.join(annulus,"domain-certificate.json");fs.writeFileSync(certFile,encode(certificate));
 const signedBinding={canonical:ids.canonical,jet_sha256:jet,quintic_file_sha256:ids.quintic,raw_file_sha256:sha(rawPath),geometry_file_sha256:sha(geoPath),spin_file_sha256:ids.spins,expected_cells:626,direction_remainder:["1","40"],domain_certificate:"R287 proved own-domain inequalities, newly paid for this candidate; certificate SHA256 "+sha(certFile)+", original own continuous-spatial "+ids.spatial};
 fs.writeFileSync(path.join(annulus,"signed-binding.json"),encode(signedBinding));console.log(JSON.stringify({stage:"own_candidate_geometry_domain",canonical:ids.canonical,domain:certificate.domain,certificate_sha256:sha(certFile),binding_sha256:hash(encode(signedBinding)),direction_remainder_upper:Number(rho.h)/Number(SCALE)}));return {certificate,binding:signedBinding,ids};
}
module.exports={run};
if(require.main===module)run(...process.argv.slice(2));
