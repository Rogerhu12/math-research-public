"use strict";
/* Complete interfaces and bridges for one explicit own-field binding. All numeric geometry and transport are read from that candidate. */
const fs=require("node:fs"),path=require("node:path"),{load,validate,boundary}=require("./common_cap_quintic_trial.cjs"),domain=require("./common_bound_cap_domain.cjs"),{hash,words}=require("./joint_positive_height.cjs"),G=require("./joint_positive_annulus_guard.cjs"),{q,Q,fl,SCALE}=G,{hex}=require("./raw100_inward_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p)),one=q(1),rational=s=>q(...s.split("/")),max=(a,b)=>a.h>b.h?a:b;
const kernelSHA="a9d90da5400d4e4df8c52b9ebdf9ce40e9d742b5275b2ec40aa4d133b79214f1",bridgeSHA="c1048d4d1663fbfb0b29141794758b6b4c560b174398996c1b43c0d6327ce2c3";
function interfaceKernel(binding){
 const f=require.resolve("./common_5d3a_signed_interface.cjs"),s=fs.readFileSync(f,"utf8");if(hash(s)!==kernelSHA)throw Error("Changed proved whole-chart interface algebra");
 const cut=s.indexOf("function run("),line=' const {ids}=require("./common_5d3a_spatial_annulus.cjs"),original=ids.canonical,field="c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e";';
 if(cut<0||s.slice(0,cut).split(line).length!==2)throw Error("Changed identity insertion point");
 const code=s.slice(0,cut).replace(line," const original=binding.canonical,field=binding.stored_jet;")+"\\nreturn verify;".replace("\\n","\n");
 return new Function("require","binding",code)(require,binding);
}
function inputs(rawPath,geoPath,controlPath,annulus){
 const checked=domain.run(rawPath,geoPath,controlPath,annulus),ids=checked.ids,data=load(rawPath,geoPath,controlPath),w=read(path.join(annulus,"quintic.json"));validate(w,data.identity);
 if(data.identity.canonical!==ids.canonical||sha(path.join(annulus,"quintic.json"))!==ids.quintic||hash(words(w.jets.flat(2)))!==ids.jet)throw Error("Different actual candidate field");
 const signedFile=path.join(annulus,"signed-transport.json"),signedBytes=fs.readFileSync(signedFile),signed=JSON.parse(signedBytes),state=read(signedFile+".state.json"),bindingSHA=sha(path.join(annulus,"signed-binding.json")),driverSHA=sha(require.resolve("./common_bound_signed_transport.cjs"));
 if(!signed.complete||signed.completed_cells!==626||signed.expected_cells!==626||signed.records.length!==626||signed.canonical!==ids.canonical||signed.jet_sha256!==ids.jet||state.source!==driverSHA||state.kernel_source!=="1cb79369f664b4c00a4e8c296eb7ec487d2a129a2bf6d0a787cb4e21e51a17c4"||state.binding_sha256!==bindingSHA||state.jet!==ids.jet||state.completed!==626||signed.binding_sha256!==bindingSHA)throw Error("Incomplete or different own signed transport");
 for(let i=0;i<626;i++)if(signed.records[i].index!==i||signed.records[i].scale!==SCALE.toString()||encode(signed.records[i].radii)!==encode(w.radial.slice(i,i+2)))throw Error("Changed own exact signed cells");
 const upper=k=>signed.records.reduce((x,r)=>{const y=BigInt(r.exact[k]);if(y<0n)throw Error("Negative directed bound");return y>x?y:x;},0n).toString(),end=signed.records.at(-1).exact,binding={canonical:ids.canonical,stored_jet:ids.jet};
 const transport={canonical:binding.canonical,jet:binding.stored_jet,source_sha256:driverSHA,file_sha256:hash(signedBytes),binding_sha256:bindingSHA,bounds:{v_global:upper("v"),vtheta_global:upper("vtheta"),x_outer:end.x,phase_outer:end.phase,phase_theta_outer:end.phase_theta}};
 return {...data,w,ids,binding,transport,receipt:read(path.join(annulus,"continuous-spatial.json"))};
}
function interfaceRun(side,rawPath,geoPath,controlPath,annulus,collar,out){
 const d=inputs(rawPath,geoPath,controlPath,annulus),edge=boundary(d.w);let target,core=null;
 if(side==="outer"){
  const bytes=fs.readFileSync(path.join(collar,"collar.json"));if(hash(bytes)!==d.ids.collar)throw Error("Different actual candidate finite collar");
  const raw=read(path.join(collar,"raw.json")),control=read(path.join(collar,"identity.json"));if(control.canonical!==d.binding.canonical||control.control!==d.identity.control||control.shared!==d.identity.shared||hash(encode(require("./joint_cap_extended_dirichlet.cjs").canonical(raw)))!==d.binding.canonical)throw Error("Different own collar raw");
  target=require("./common_finite_collar_verify.cjs").exactInner(raw,JSON.parse(bytes));target.canonical_curve=d.binding.canonical;target.field_sha256=hash(bytes);
  if(encode(target)!==encode(read(path.join(collar,"inner-rational.json"))))throw Error("Changed complete physical collar restriction");
 }else if(side==="inner"){
  const P=require("./keep_extended_taylor_port.cjs"),scales=d.control.polar_delta_hex.map(hex),mean=d.w.jets[0][0][0];if(mean!==0)throw Error("Changed physical core placement");
  target=P.exactCartesianTrace(scales,undefined,mean);target.canonical_curve=d.binding.canonical;const metric=P.inner(scales,true);if(!metric.pass)throw Error("Own polar metric failed");
  core={macro:target.macro,deep:P.deepGeometry(scales,mean),metric,height_origin:target.physical_shift};
 }else throw Error("Expected inner or outer");
 const contact=interfaceKernel(d.binding)(edge,target,d.raw,d.geo,d.receipt,{inner:side==="inner",signed:d.transport}),result={canonical:d.binding.canonical,field:d.binding.stored_jet,signed_transport:d.transport,domain_certificate_sha256:sha(path.join(annulus,"domain-certificate.json")),kernel_source:kernelSHA,contact,...(core?{core}:{})};
 fs.writeFileSync(out,encode(result));console.log(JSON.stringify({stage:"own_candidate_interface",side,sha256:hash(encode(result)),contact}));return result;
}
function bridgeRun(side,rawPath,geoPath,controlPath,annulus,collar,out){
 const d=inputs(rawPath,geoPath,controlPath,annulus),file=path.join(annulus,side+"-interface.json"),v=read(file);if(v.canonical!==d.binding.canonical||v.field!==d.binding.stored_jet||v.signed_transport.file_sha256!==d.transport.file_sha256||v.kernel_source!==kernelSHA)throw Error("Different own Cartesian interface");
 if(sha(require.resolve("./common_5d3a_interface_bridge.cjs"))!==bridgeSHA)throw Error("Changed generic Hermite bounds");
 const R=fl(hex(d.raw.R_hex)),W=fl(hex(d.raw.W_hex)),co=d.geo.coefficients_hex.map(x=>fl(hex(x)));let base,boundInputs={interface_sha256:sha(file)};
 if(side==="inner"){
  if(v.contact.outer_R!=="9/500"||!v.core.metric.pass||v.core.height_origin!=="0/1")throw Error("Different own polar placement");
  const m=v.core.macro,eta=rational(m.horizontal_error),slope=rational(m.horizontal_graph_slope),xy=rational(m.horizontal_position),rho=q(9,500).add(xy),nz=one.div(one.add(slope.pow(2)).sqrt()),E=G.metricRange(Q.box(0n,q(9,500).h),R,W,co,.009)[1];
  base={K:rational(m.curvature),eta,spectral:rational(m.macro_gram),nz,support:rational(m.vertical_min).sub(rho.mul(slope)).mul(nz),radius:rho.pow(2).add(rational(m.vertical_max).pow(2)).sqrt(),det:q(11,2000).mul(one.sub(eta)).sub(xy.mul(one.add(eta))),E};
 }else if(side==="outer"){
  const receipt=read(path.join(collar,"receipt.json")),field=read(path.join(collar,"collar.json"));if(receipt.canonical_curve!==d.binding.canonical||receipt.field!==d.ids.collar||receipt.field!==sha(path.join(collar,"collar.json"))||!receipt.passes_metric||!receipt.passes_geometry)throw Error("Unpaid own finite collar");
  const knot=x=>x===.28?q(7,25):x===.285?q(57,200):fl(x);let E=one;
  for(let i=0;i+1<field.knots.length;i++){const a=knot(field.knots[i]),b=knot(field.knots[i+1]);E=max(E,G.metricRange(Q.box(a.l,b.h),R,W,co,(field.knots[i]+field.knots[i+1])/2)[1]);}
  base={...Object.fromEntries(Object.entries(receipt.geometry).map(([k,v])=>[k,rational(v)])),spectral:rational(receipt.gram),E};boundInputs={...boundInputs,collar_sha256:receipt.field,collar_receipt_sha256:sha(path.join(collar,"receipt.json"))};
 }else throw Error("Expected inner or outer");
 const result={...require("./common_5d3a_interface_bridge.cjs").bridge(v.contact,base,d.binding),inputs:boundInputs,bridge_kernel_source:bridgeSHA,driver_source:sha(__filename)};
 fs.writeFileSync(out,encode(result));console.log(JSON.stringify({stage:"own_candidate_bridge",side,sha256:hash(encode(result)),metric:result.metric_spectral,curvature:result.curvature,support:result.support,det:result.star_determinant,widths:result.widths}));return result;
}
module.exports={inputs,interfaceKernel,interfaceRun,bridgeRun};
if(require.main===module){const[action,...args]=process.argv.slice(2);if(action==="interface")interfaceRun(...args);else if(action==="bridge")bridgeRun(...args);else throw Error("Expected interface or bridge");}
