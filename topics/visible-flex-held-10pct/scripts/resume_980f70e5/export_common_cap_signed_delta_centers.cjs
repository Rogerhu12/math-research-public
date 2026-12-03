/* Export the full signed delta-jet centers without changing the frozen 2b1a algebra.
   CLI: RAW GEO CONTROL ANNULUS COLLAR PAID_CENTERED_INTERFACE OUT
   This exports necessary data; it does not certify a new bridge. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),{hash}=require("./joint_positive_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p)),same=(a,b)=>encode(a)===encode(b);
const frozen={center:"2b1a01f27ea62fbe01aca61c805f297bc9686a4e593efb7a58c00510d25603b7",inputs:"47110b490b7b1d59e036d13e7855686a44698a13951c236347d762cea99ab202",domain:"0826f37c2da2f50db3eab931946ff7f7aa97116d88a48edf43926a25d46511de",paid_center_driver:"74cc309e7c89a6beefac0f0144ac018e6f4007d5a78b76de9b790a37f6d479f4"};
function instrument(source,binding,capture){
 if(hash(source)!==frozen.center)throw Error("Changed frozen complete centered interface algebra");
 const cut=source.indexOf("function run("),oldIdentity=' const {ids}=require("./common_5d3a_spatial_annulus.cjs"),original=ids.canonical,field="c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e";',newIdentity=" const original=binding.canonical,field=binding.stored_jet;";
 if(cut<0)throw Error("Missing frozen mathematical boundary");
 const original=source.slice(0,cut);
 const anchor0=" const number=x=>Number(x.h)/Number(SCALE),records=[];\n";
 const anchor1="  const a=dot(d,nh),tan=d.map((z,k)=>sub(z,mul(a,nh[k]))),[e,et,ett]=err[i],theta=length(d,dsup).add(et);\n";
 const anchor2=" return {canonical:inside.canonical,inside:inside.jet,outer_R:";
 for(const word of [oldIdentity,anchor0,anchor1,anchor2])if(original.split(word).length!==2)throw Error("Changed exact frozen insertion point");
 const hook0=[
  " const packH=z=>({K,P:H.P.toString(),ph:z.ph,c:z.c.map(String),e:z.e.toString()});",
  " const packQ=z=>({lo:z.l.toString(),hi:z.h.toString(),scale:SCALE.toString()});",
  " const exported={schema:\"complete-signed-delta-centers-v1\",K,P:H.P.toString(),Q_scale:SCALE.toString(),weight:[\"1025\",\"1024\"],",
  "  delta:[D0,D1,D2].map(v=>v.map(packH)),normal:nh.map(packH),projections:[],",
  "  propagation_error:err.map(v=>v.map(packQ)),",
  "  target:{radial_rows:[0,1,2].map(b=>[0,1,2].map(i=>packH(C(i,b)))),Cr:cr.map(packH),Ctheta_over_r:cth.map(packH)},",
  "  metric:{radius:packQ(radius),E:packQ(E),Ep:packQ(Ep)},",
  "  centers:{phase_local:packH(phaseLocal),phase_correction:packH(phaseCorrection),space:packH(spaceCenter)},",
  "  transport_bounds:{phase:packQ(phaseError),phase_theta:packQ(phaseDerivative),phase_theta_theta:packQ(vtheta),space:packQ(spaceRemainder),normal_theta:packQ(nTheta),normal_theta_theta:packQ(nThetaTheta)},",
  "  definitions:{H:\"i^ph sum_{k=-K}^K c[k+K] exp(i k theta)/P, with weighted Wiener remainder at most e/P and weight (1025/1024)^abs(k)\",",
  "   delta:\"D0,D1,D2 are the complete centered annular-minus-target Cartesian radial jets in the same physical placement\",",
  "   projections:\"For each j: a = dot(Dj,nh), tan = Dj-a nh, computed by the identical frozen Wiener operations\",",
  "   propagation_error:\"Entry [j][d] is an interval evaluation of a nonnegative upper bound for the Euclidean norm of the d-th angular derivative of the additional true-chart propagation error. Only its upper endpoint is an error bound; it is not a signed error interval and is not part of any H.e.\",",
  "   target:\"radial_rows[b][i] = target Cartesian coordinate i after b radial derivatives; Cr is row 1; Ctheta_over_r is the actual normalized angular column\"}};",
 ].join("\n")+"\n";
 const hook1="  exported.projections.push({radial_derivative:i,a:packH(a),tan:tan.map(packH)});\n";
 const hook2=" capture(exported);\n";
 let modified=original.replace(oldIdentity,newIdentity).replace(anchor0,anchor0+hook0).replace(anchor1,anchor1+hook1).replace(anchor2,hook2+anchor2);
 const restored=modified.replace(hook0,"").replace(hook1,"").replace(hook2,"").replace(newIdentity,oldIdentity);
 if(restored!==original)throw Error("An original mathematical operation was changed");
 return new Function("require","binding","capture",modified+"\nreturn verify;")(require,binding,capture);
}
function run(rawPath,geoPath,controlPath,annulus,collar,paidPath,out){
 for(const [name,id]of [["common_bound_cap_interfaces.cjs",frozen.inputs],["common_bound_cap_domain.cjs",frozen.domain],["common_bound_cap_centered_interfaces.cjs",frozen.paid_center_driver]])if(sha(path.join(__dirname,name))!==id)throw Error("Changed complete input or paid interface driver "+name);
 const d=require("./common_bound_cap_interfaces.cjs").inputs(rawPath,geoPath,controlPath,annulus),statePath=path.join(annulus,"signed-transport.json.state.json"),state=read(statePath),signed=read(path.join(annulus,"signed-transport.json")),spin=read(path.join(annulus,"continuous-spins.json"))[0],paid=read(paidPath);
 if(signed.denominator_order!==1||signed.radial_center_degree!==18||state.completed!==626)throw Error("Missing full actual signed center");
 const bytes=fs.readFileSync(path.join(collar,"collar.json")),raw=read(path.join(collar,"raw.json")),ci=read(path.join(collar,"identity.json"));
 if(hash(bytes)!==d.ids.collar||ci.canonical!==d.binding.canonical||ci.control!==d.identity.control||ci.shared!==d.identity.shared||hash(encode(require("./joint_cap_extended_dirichlet.cjs").canonical(raw)))!==d.binding.canonical)throw Error("Different actual reference collar");
 const target=require("./common_finite_collar_verify.cjs").exactInner(raw,JSON.parse(bytes));target.canonical_curve=d.binding.canonical;target.field_sha256=hash(bytes);
 if(!same(target,read(path.join(collar,"inner-rational.json"))))throw Error("Different exact target restriction");
 const transport={...d.transport,centered_state_sha256:sha(statePath)},centers={J:state.J,double:state.double,scalars:state.scalars,sigma:[spin.scaled_lower,spin.scaled_upper]};
 if(paid.canonical!==d.binding.canonical||paid.field!==d.binding.stored_jet||!same(paid.signed_transport,transport)||paid.domain_certificate_sha256!==sha(path.join(annulus,"domain-certificate.json"))||paid.sources.driver!==frozen.paid_center_driver||paid.sources.centered_kernel!==frozen.center||paid.sources.original_input_guard!==frozen.inputs)throw Error("This paid centered contact does not belong to the same original complete field");
 let exported=null,calls=0;
 const source=fs.readFileSync(require.resolve("./common_5d3a_centered_signed_interface.cjs"),"utf8");
 const evaluate=instrument(source,d.binding,x=>{exported=x;calls++;}),contact=evaluate(require("./common_cap_quintic_trial.cjs").boundary(d.w),target,d.raw,d.geo,d.receipt,{inner:false,signed:transport,centers,order:paid.contact.order});
 if(calls!==1||!exported||!same(contact,paid.contact))throw Error("The export changed a previously paid exact complete contact");
 const output={identity:{...d.identity,quintic:d.ids.quintic,stored_jet:d.ids.jet,collar:d.ids.collar,paid_centered_interface:sha(paidPath),signed_transport:transport.file_sha256,signed_state:sha(statePath),own_binding:sha(path.join(annulus,"own-binding.json")),domain:sha(path.join(annulus,"domain-certificate.json"))},sources:{driver:sha(__filename),centered_kernel:frozen.center,interface_input_guard:frozen.inputs,own_domain:frozen.domain,paid_center_driver:frozen.paid_center_driver,wiener:sha(require.resolve("./joint_interface_wiener.cjs"))},contact,exported,verification:{original_math_prefix_restored_bitwise:true,paid_contact_identical:true,capture_calls:calls},scope:"Full original signed centers and their independent error classes. No new primal, transport integration, or bridge metric is evaluated here."};
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out+".tmp",encode(output));fs.renameSync(out+".tmp",out);
 console.log(JSON.stringify({stage:"complete_signed_delta_centers",canonical:d.binding.canonical,stored_jet:d.ids.jet,sha256:sha(out),order:exported.K,paid_contact_identical:true,H_scale:exported.P,Q_scale:exported.Q_scale,error_classes_separate:true}));return output;
}
module.exports={instrument,run};
if(require.main===module)run(...process.argv.slice(2));
