"use strict";
/* Retain the already paid bf82 signed centers; preserve its first interface and bridge. */
const fs=require("node:fs"),path=require("node:path"),{hash}=require("./joint_positive_height.cjs"),domain=require("./common_bf82_geometry_domain.cjs"),G=require("./joint_positive_annulus_guard.cjs"),{Q,SCALE}=G;
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
const originalDriver="448370aac13b5706c4856fd0275a45ee0d1eb44f73139555fcf861fc755ee0d5",centerKernel="2b1a01f27ea62fbe01aca61c805f297bc9686a4e593efb7a58c00510d25603b7",bridgeKernel="c1048d4d1663fbfb0b29141794758b6b4c560b174398996c1b43c0d6327ce2c3";
function inputs(...args){
 const file=require.resolve("./common_bf82_spatial_interfaces.cjs"),source=fs.readFileSync(file,"utf8");if(hash(source)!==originalDriver)throw Error("Changed own full input validation");
 const cut=source.indexOf("function interfaceRun(");if(cut<0)throw Error("Changed input validation boundary");
 return new Function("require",source.slice(0,cut)+"\nreturn inputs;")(require)(...args);
}
function kernel(binding){
 const file=require.resolve("./common_5d3a_centered_signed_interface.cjs"),source=fs.readFileSync(file,"utf8");if(hash(source)!==centerKernel)throw Error("Changed proved centered interface algebra");
 const line=' const {ids}=require("./common_5d3a_spatial_annulus.cjs"),original=ids.canonical,field="c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e";',cut=source.indexOf("function run(");
 if(cut<0||source.slice(0,cut).split(line).length!==2)throw Error("Changed centered identity insertion point");
 return new Function("require","binding",source.slice(0,cut).replace(line," const original=binding.canonical,field=binding.stored_jet;")+"\nreturn verify;")(require,binding);
}
function run(rawPath,geoPath,controlPath,annulus,collar,outDir){
 const d=inputs(rawPath,geoPath,controlPath,annulus),signedPath=path.join(annulus,"signed-transport.json"),signed=read(signedPath),statePath=signedPath+".state.json",state=read(statePath);
 if(signed.denominator_order!==1||signed.radial_center_degree!==18||state.completed!==626)throw Error("Different own first-order signed state");
 const bytes=fs.readFileSync(path.join(collar,"collar.json")),raw=read(path.join(collar,"raw.json")),ci=read(path.join(collar,"identity.json"));
 if(hash(bytes)!==domain.ids.collar||ci.canonical!==d.binding.canonical||ci.control!==d.identity.control||ci.shared!==d.identity.shared||hash(encode(require("./joint_cap_extended_dirichlet.cjs").canonical(raw)))!==d.binding.canonical)throw Error("Different own collar");
 const target=require("./common_finite_collar_verify.cjs").exactInner(raw,JSON.parse(bytes));target.canonical_curve=d.binding.canonical;target.field_sha256=hash(bytes);
 if(encode(target)!==encode(read(path.join(collar,"inner-rational.json"))))throw Error("Changed exact outer material restriction");
 const oldPath=path.join(annulus,"outer-bridge.json"),old=read(oldPath),oldHash=sha(oldPath),oldInterface=sha(path.join(annulus,"outer-interface.json"));
 if(oldHash!=="ae59fbf6e8c40deb7b888a1f39ad4b52a2dd3242789a0fd6c31c3eedac300a68"||oldInterface!=="6f5383f2a42c6722682a6cf91a41f81673ad168ba5d0e6c2c82d94c51a7c65eb"||old.canonical!==d.binding.canonical||old.stored_jet!==d.binding.stored_jet||old.inputs.interface_sha256!==oldInterface||old.inputs.collar_sha256!==domain.ids.collar||old.inputs.collar_receipt_sha256!==sha(path.join(collar,"receipt.json"))||old.bridge_kernel_source!==bridgeKernel||old.driver_source!==originalDriver)throw Error("Different paid baseline bridge");
 const spin=read(path.join(annulus,"continuous-spins.json"))[0],transport={...d.transport,centered_state_sha256:sha(statePath)};
 const centers={J:state.J,double:state.double,scalars:state.scalars,sigma:[spin.scaled_lower,spin.scaled_upper]};
 const contact=kernel(d.binding)(require("./common_cap_quintic_trial.cjs").boundary(d.w),target,d.raw,d.geo,d.receipt,{inner:false,signed:transport,centers});
 const output={canonical:d.binding.canonical,field:d.binding.stored_jet,signed_transport:transport,domain_certificate_sha256:sha(path.join(annulus,"domain-certificate.json")),sources:{driver:sha(__filename),centered_kernel:centerKernel,original_input_guard:originalDriver},contact};
 fs.mkdirSync(outDir,{recursive:true});const ip=path.join(outDir,"outer-centered-interface.json");fs.writeFileSync(ip,encode(output));
 if(sha(require.resolve("./common_5d3a_interface_bridge.cjs"))!==bridgeKernel)throw Error("Changed generic bridge");
 const base=Object.fromEntries(Object.entries(old.base).map(([k,v])=>{if(v.den!==SCALE.toString()||BigInt(v.lo)>BigInt(v.hi))throw Error("Changed exact own base bound");return [k,Q.box(BigInt(v.lo),BigInt(v.hi))];}));
 const bridge={...require("./common_5d3a_interface_bridge.cjs").bridge(contact,base,d.binding),inputs:{interface_sha256:sha(ip),original_own_bridge_sha256:oldHash,collar_sha256:domain.ids.collar,collar_receipt_sha256:old.inputs.collar_receipt_sha256,signed_state_sha256:sha(statePath)},bridge_kernel_source:bridgeKernel,driver_source:sha(__filename)};
 const bp=path.join(outDir,"outer-centered-bridge.json");fs.writeFileSync(bp,encode(bridge));
 console.log(JSON.stringify({stage:"own_bf82_centered_interface",sha256:sha(ip),contact}));
 console.log(JSON.stringify({stage:"own_bf82_centered_bridge",sha256:sha(bp),result:Object.fromEntries(Object.entries(bridge).filter(([k])=>!["base","exact","normal_rate","first_factor"].includes(k)))}));return {output,bridge};
}
module.exports={inputs,kernel,run};
if(require.main===module)run(...process.argv.slice(2));
