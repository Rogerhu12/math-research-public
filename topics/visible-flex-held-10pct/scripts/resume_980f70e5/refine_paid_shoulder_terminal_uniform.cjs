"use strict";
/* Refine only the evaluation of an already-paid original terminal packet.
 * Preserve the complete original receipt and all 18 good weighted compositions.
 * Twelve body traces use exact finite high-mode C0 tails; no primal is solved.
 */
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const fr=require("./common_finite_collar_frenet.cjs"),dev=require("./certified_developable_terminal_series.cjs"),u=require("./uniform_shoulder_terminal_jets.cjs");
const C=require("./compose_original_finite_uniform.cjs"),saved=require("./certify_paid_shoulder_terminal.cjs");
const {canonical}=require("./joint_cap_extended_dirichlet.cjs");
const hash=x=>crypto.createHash("sha256").update(x).digest("hex"),encode=x=>JSON.stringify(x)+"\n",read=f=>JSON.parse(fs.readFileSync(f));
const FIELD="6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",CURVE="bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9";
const PACKET="7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc",RECEIPT="819f9e02b7a750cbcad6a4dd3d83b9f27c3aa95e3033c173aaa6555fa5c87338";
function atomic(f,x){fs.writeFileSync(f+".next",encode(x));fs.renameSync(f+".next",f);}
function requireHash(file,want){const data=fs.readFileSync(file);if(hash(data)!==want)throw Error("Changed paid bytes: "+file);return data;}
function run(parentDir,outDir){
 const packet=JSON.parse(requireHash(path.join(parentDir,"terminal-packet.json"),PACKET)),original=JSON.parse(requireHash(path.join(parentDir,"terminal.json"),RECEIPT)),book=read(path.join(parentDir,"terminal-cache.json"));
 if(packet.identity.field!==FIELD||packet.identity.curve!==CURVE||hash(encode(canonical(packet.raw)))!==CURVE||original.identity.input_packet_sha256!==PACKET||original.complete_original_terminal_circle!==true||book.complete_original_terminal_circle!==true||book.receipt_sha256!==RECEIPT||JSON.stringify(book.identity)!==JSON.stringify(original.identity)||JSON.stringify(book.entries)!==JSON.stringify(original.composition_sha256))throw Error("Original complete terminal identity differs");
 const originalSources={"extract_paid_shoulder_terminal_packet.cjs":"b8415fdf94b401886306970a83862622c5872e752b2b4d5139ddc6b05ee06463","certify_signed_polynomial_trial.cjs":"30c0aac1a7d0ec263975df0a7d4bcfee64347c714475058cba959d7924609410","certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88","cartesian_polynomial_trial_reader.cjs":"ec3aadab7459e9b638fb122fe997c0e4524cbc5222d37ca6f43c290cce184d41","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e","joint_cap_extended_dirichlet.cjs":"469599cae906a542b166b903a4bc271b0c893cf0aa507bffbe828929b2a79250"};
 if(JSON.stringify(Object.keys(originalSources).sort())!==JSON.stringify(Object.keys(packet.identity.sources).sort()))throw Error("Original source set differs");
 for(const [name,want]of Object.entries(originalSources))if(packet.identity.sources[name]!==want)throw Error("Absent or different original source: "+name);
 const pins={"uniform_shoulder_terminal_jets.cjs":"7988930b56ad36e9deab0da375ca6226d1989708f114b530a32f9dc13d431539","compose_original_finite_uniform.cjs":"d46fedbdef8ad88c69fd217d2603989c32458400770f5b3f4624f20c4c913814","certified_developable_terminal_series.cjs":"e44fb0d396d78924c4b68df51c033b6f5d15b09799d8dc0733f25d2c3a53a428","common_finite_collar_frenet.cjs":"658c530bdf3d3a68e8eb8733982df59aad9f67a801cc3f9cbc54cdcfd3727ecd","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e","raw100_inward_height.cjs":"e87bf1136434e4699a18a1f4cdc4fac9e4d3bc2bd61fc63ed61c0e3500ed0e85","certify_paid_shoulder_terminal.cjs":"c474ca627e215f6a50e4db2696f8d6797b3351185f83f586a6be4928619e76a2","joint_cap_extended_dirichlet.cjs":"469599cae906a542b166b903a4bc271b0c893cf0aa507bffbe828929b2a79250","verify_uniform_shoulder_terminal_jets.cjs":"bba353d292f8015d74124c298a481695c3287215672b715f3d44148bbdb1cacb"};
 for(const [name,want]of Object.entries(pins))requireHash(path.join(__dirname,name),want);
 for(const name of ["certified_developable_terminal_series.cjs","common_finite_collar_frenet.cjs","keep_macro_variable_anisotropy.cjs","raw100_inward_height.cjs"])if(original.identity.sources[name]!==pins[name])throw Error("Weighted composition algebra changed");
 const targetData=JSON.parse(requireHash(path.join(parentDir,"original-developable-target.json"),book.target));
 if(book.target!==original.target_sha256||book.phase_sha256!==original.phase_sha256||targetData.identity_sha256!==hash(JSON.stringify(original.identity)))throw Error("Original target identity differs");
 const target=saved.targetFrom(targetData.target);
 if(hash(encode(saved.ballJSON(target.phase)))!==book.phase_sha256)throw Error("Complete original phase changed");
 fs.mkdirSync(outDir,{recursive:true});fs.mkdirSync(path.join(outDir,"body-compositions"),{recursive:true});
 const identity={parent_packet_sha256:PACKET,parent_receipt_sha256:RECEIPT,field:FIELD,curve:CURVE,phase_sha256:book.phase_sha256,weighted_parent_identity:original.identity,sources:{...pins,"refine_paid_shoulder_terminal_uniform.cjs":hash(fs.readFileSync(__filename))},cutoff_policy:{levels:[96,128,160,192,224,256],high_C0_target:"1/100000000000000000000"},node:process.version,v8:process.versions.v8};
 const bindingHash=hash(encode(identity)),manifestFile=path.join(outDir,"uniform-terminal-cache.json");
 let manifest=fs.existsSync(manifestFile)?read(manifestFile):{identity,body_entries:{},complete:false};
 if(JSON.stringify(manifest.identity)!==JSON.stringify(identity))throw Error("Uniform recovery identity changed");
 if(manifest.complete){const r=JSON.parse(requireHash(path.join(outDir,"uniform-terminal.json"),manifest.receipt_sha256));console.log(JSON.stringify({stage:"reused_complete_uniform_terminal",sha256:manifest.receipt_sha256,display:r.actual.display}));return r;}
 atomic(manifestFile,manifest);
 const checks=require("./verify_uniform_shoulder_terminal_jets.cjs").run();
 let weightedCalls=0,bodyCalls=0;const inMemory=new Map(),bodyMemory=new Map(),tailRows=[];
 function weighted(trace,phase,order=0){
  weightedCalls++;if(hash(encode(saved.ballJSON(phase)))!==book.phase_sha256)throw Error("Different composed physical phase");
  const descriptor={trace,order},key=hash(encode(descriptor));
  if(inMemory.has(key))return inMemory.get(key);
  if(!book.entries[key])throw Error("Missing already-paid exact finite composition");
  const z=JSON.parse(requireHash(path.join(parentDir,"compositions",key+".json"),book.entries[key]));
  if(z.binding.identity_sha256!==hash(JSON.stringify(original.identity))||z.binding.phase_sha256!==book.phase_sha256||JSON.stringify(z.binding.descriptor)!==JSON.stringify(descriptor))throw Error("Different original weighted finite trace");
  const value=saved.ballFrom(z.value);inMemory.set(key,value);return value;
 }
 function selectCutoff(trace,order){
  const ladder=[96,128,160,192,224,256].map(cutoff=>({cutoff,tail:C.splitFinite(trace,order,cutoff).tail}));
  const goal=fr.q(1n,10n**20n),chosen=ladder.find(row=>row.tail.cmp(goal)<=0)||ladder.at(-1);
  return {cutoff:chosen.cutoff,ladder:ladder.map(row=>({cutoff:row.cutoff,tail_exact:row.tail.toString()}))};
 }
 function body(trace,phase,order=0){
  bodyCalls++;if(hash(encode(saved.ballJSON(phase)))!==book.phase_sha256)throw Error("Changed complete physical angle");
  const selection=selectCutoff(trace,order),cutoff=selection.cutoff;
  const descriptor={trace,order,cutoff},key=hash(encode(descriptor)),file=path.join(outDir,"body-compositions",key+".json");
  if(bodyMemory.has(key))return bodyMemory.get(key);
  let z;
  if(manifest.body_entries[key]){
   z=JSON.parse(requireHash(file,manifest.body_entries[key]));if(z.binding_sha256!==bindingHash||JSON.stringify(z.descriptor)!==JSON.stringify(descriptor)||z.semantics!=="uniform_c0")throw Error("Different saved original C0 trace");
  }else{
   if(fs.existsSync(file))throw Error("An unregistered body composition requires explicit recovery");
   const result=C.composeUniform(trace,phase,order,{cutoff,real_physical_angle:true});
   z={binding_sha256:bindingHash,descriptor,semantics:"uniform_c0",value:saved.ballJSON(result.value.value),tail_exact:result.tail_exact,low_weighted_error:result.low_weighted_error,high_original_modes:result.high_original_modes};
   atomic(file,z);manifest.body_entries[key]=hash(fs.readFileSync(file));atomic(manifestFile,manifest);
  }
  const value=new u.Uniform(saved.ballFrom(z.value));bodyMemory.set(key,value);
  const row={key,derivative:order,cutoff,finite_tail_selection:selection.ladder,high_original_modes:z.high_original_modes.length,tail_exact:z.tail_exact,low_weighted_error:z.low_weighted_error,total_C0_error:value.error().toString()};
  tailRows.push(row);console.log(JSON.stringify({stage:"original_finite_body_C0",...row,tail_display:u.parse(row.tail_exact).num(),total_C0_error_display:value.error().num()}));
  return value;
 }
 const callbacks={composeTrace:weighted,composeUniformTrace:body};
 const shoulder=u.posteriorSixJetBundles(packet,target,callbacks),actual=u.projectDifferenceBundles(shoulder,target,u.parse(packet.vertical_translation));
 if(weightedCalls!==18||bodyCalls!==12)throw Error("Incomplete original terminal components");
 const diagnosticPacket={...packet,posterior:{...packet.posterior,frame:"0/1",position:"0/1"}};
 const diagnostic=u.projectDifferenceBundles(u.posteriorSixJetBundles(diagnosticPacket,target,callbacks),target,u.parse(packet.vertical_translation));
 const receipt={identity,physical_end:packet.physical_end,radius_center:packet.radius_center,radius_error:packet.radius_error,vertical_translation:packet.vertical_translation,posterior:packet.posterior,checks,actual,body_tail_records:tailRows,body_sha256:manifest.body_entries,
  weighted_compositions_reused:18,new_body_compositions:12,
  zero_Cartesian_error_diagnostic:{...diagnostic,actual_endpoint_certificate:false,assumption:"frame and position posterior errors set to zero ONLY to diagnose their contribution; body bounds retained"},
  complete_original_terminal_circle:true,bridge_constructed:false,closed_surface_complete:false};
 atomic(path.join(outDir,"uniform-terminal.json"),receipt);manifest.complete=true;manifest.receipt_sha256=hash(fs.readFileSync(path.join(outDir,"uniform-terminal.json")));atomic(manifestFile,manifest);
 console.log(JSON.stringify({stage:"complete_uniform_terminal",receipt_sha256:manifest.receipt_sha256,field:FIELD,curve:CURVE,actual_display:actual.display,conditional_zero_Cartesian_display:diagnostic.display,conditional_is_certificate:false,bridge_constructed:false}));
 return receipt;
}
module.exports={run};
if(require.main===module)run(...process.argv.slice(2));
