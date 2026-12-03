"use strict";
/* Synthetic I/O test only: no bf5e field is evaluated or certified. */
function fixture(f){
 const flat="1/50000000000000000000000000000000000",peak="1/4000000000000000000000000000000000000";
 const rings=[{chart:"r",coordinate_exact:"1/64000000000000000000000000000000000000"},{chart:"r",coordinate_exact:peak},{chart:"r",coordinate_exact:flat},{chart:"r",coordinate_exact:"1/1000"},{chart:"r",coordinate_exact:"1/4"},{chart:"r",coordinate_exact:"1/2"},{chart:"ell",coordinate_exact:"1"},{chart:"ell",coordinate_exact:"1/2"},{chart:"ell",coordinate_exact:"1/8"}];
 const provider={exactFlatRadius:flat,poleHeight:1,unmarkedAt(p,u){const q=f.number(p.coordinate_exact),r=p.chart==="r"?q:Math.cos(q),z=p.chart==="r"?Math.sqrt(1-r*r):Math.sin(q);return [1.1*r*Math.cos(u),.9*r*Math.sin(u),z];}};
 return {flat,rings,provider};
}
function gates(writer,familySha,flat){
 const hash="1".repeat(64),ref={path:"synthetic-structural-reference",sha256:hash},inputs={source:ref,proof:ref},r={schema:"HELD10-REGISTERED-CLOSED-FAMILY-v1",...writer.EXPECTED,time_interval_exact:["0","1"],material_angle:"physical_u",alpha:"pi*t/2",family_source_sha256:familySha,exact_flat_radius:flat,provider:ref,marked_definition:ref,closure_certificate:ref,inputs,coverage:writer.COMPONENTS.map(component=>({component,definition_id:"synthetic-structure-only",source_input:"source"})),shoulder_cone_seam:{certificate_id:"synthetic-structure-only",definition_input:"source",parameters:{trial_only:true},widths_exact:{test:"1/100"}},placement:{test_north_z:"0"}};
 writer.registryShape(r);const c={schema:"HELD10-CLOSED-SURFACE-LEDGER-v1",...writer.EXPECTED,complete_unmarked_c2_surface:true,whole_spatial_domain:true,all_material_angles:true,time_interval_exact:["0","1"],exact_flat_radius:flat,shoulder_cone_certificate_id:r.shoulder_cone_seam.certificate_id,shoulder_cone_parameters:r.shoulder_cone_seam.parameters,shoulder_cone_widths_exact:r.shoulder_cone_seam.widths_exact,placement:r.placement,proof_files:[{input:"proof",sha256:hash,result_id:"synthetic-structure-only"}],covered_components:writer.COMPONENTS};
 writer.verifyClosure(r,c);let rejected=0;const copy=x=>JSON.parse(JSON.stringify(x)),fails=fn=>{let yes=false;try{fn();}catch(e){yes=true;}if(!yes)throw Error("A required guard did not reject");rejected++;};
 let v=copy(r);v.shoulder_cone_seam=null;fails(()=>writer.registryShape(v));
 v=copy(r);v.closure_certificate=null;fails(()=>writer.registryShape(v));
 v=copy(r);v.canonical_curve="0".repeat(64);fails(()=>writer.registryShape(v));
 v=copy(r);v.coverage.pop();fails(()=>writer.registryShape(v));
 v=copy(r);v.shoulder_cone_seam.widths_exact.test="0";fails(()=>writer.registryShape(v));
 v=copy(c);v.complete_unmarked_c2_surface=false;fails(()=>writer.verifyClosure(r,v));
 v=copy(c);v.cap_field_sha256="4818682c2e09e178c9f7b4d2321898b4a5be0ea093122ca917678aab9e7f0ad4";fails(()=>writer.verifyClosure(r,v));
 v=copy(c);v.proof_files=[];fails(()=>writer.verifyClosure(r,v));
 return {required_guard_rejections:rejected,scope:"Schema branches only; no synthetic certificate is written or accepted by the registered file consumer."};
}
function test(f,w,readback,original,sha){
 const z=fixture(f),out=w.render(f.meshStates(z.provider,z.rings,96,original),z.flat);out.report.synthetic_only=true;
 out.report.files.forEach((r,i)=>r.sha256=sha(out.files[i].content));const get=n=>out.files.find(x=>x.name===n).content;
 const receipt=readback.verify(out.report,get,original,sha),guard=gates(w,sha("source-not-read-in-schema-test"),z.flat);
 return {out,receipt,guard};
}
module.exports={fixture,gates,test};
if(require.main===module){const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),[marked,outdir]=process.argv.slice(2);if(!marked||!outdir)throw Error("Usage: synthetic-checker ORIGINAL_MARKED_JSON OUTDIR");
 const f=require("./registered_closed_family.cjs"),w=require("./registered_family_mesh.cjs"),reader=require("./verify_registered_family_mesh.cjs"),sha=s=>crypto.createHash("sha256").update(s).digest("hex"),z=test(f,w,reader,JSON.parse(fs.readFileSync(marked,"utf8")),sha);fs.mkdirSync(outdir,{recursive:true});
 for(const file of z.out.files)fs.writeFileSync(path.join(outdir,file.name),file.content);
 fs.writeFileSync(path.join(outdir,"mesh.json"),JSON.stringify(z.out.report,null,2)+"\n");
 const actual=reader.verify(z.out.report,n=>fs.readFileSync(path.join(outdir,n),"ascii"),JSON.parse(fs.readFileSync(marked,"utf8")),sha);fs.writeFileSync(path.join(outdir,"readback.json"),JSON.stringify(actual,null,2)+"\n");
 fs.writeFileSync(path.join(outdir,"guards.json"),JSON.stringify(z.guard,null,2)+"\n");process.stdout.write(JSON.stringify({synthetic_only:true,readback:actual,guards:z.guard})+"\n");
}
