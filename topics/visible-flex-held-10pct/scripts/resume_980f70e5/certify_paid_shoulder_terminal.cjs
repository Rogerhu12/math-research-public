"use strict";
/*
 * Consume one exact terminal packet and its paid Cartesian/body posteriors.
 * Each finite composition is checkpointed with the complete phase Ball and
 * exact input words. The procedure never solves the primal or changes a field.
 */
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const fr=require("./common_finite_collar_frenet.cjs"),dev=require("./certified_developable_terminal_series.cjs"),u=require("./uniform_shoulder_terminal_jets.cjs");
const {canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {EXPECTED}=require("./extract_paid_shoulder_terminal_packet.cjs");
const hash=b=>crypto.createHash("sha256").update(b).digest("hex"),read=f=>JSON.parse(fs.readFileSync(f));
const encode=x=>JSON.stringify(x)+"\n";
function atomic(file,data){fs.writeFileSync(file+".next",encode(data));fs.renameSync(file+".next",file);}
function ballJSON(a){return {re:a.re.map(String),im:a.im.map(String),err:String(a.err)};}
function ballFrom(a){
 if(a.re.length!==dev.LENGTH||a.im.length!==dev.LENGTH||BigInt(a.err)<0n)throw Error("Invalid saved series enclosure");
 return new fr.Ball(a.re.map(BigInt),a.im.map(BigInt),BigInt(a.err));
}
const scalarNames=["phase","V","b","bt","t","C","M","N"];
function targetJSON(x){return {jets:x.jets.map(v=>v.map(ballJSON)),normal:x.normal.map(ballJSON),...Object.fromEntries(scalarNames.map(k=>[k,ballJSON(x[k])])),branch:Object.fromEntries(Object.entries(x.branch).map(([k,v])=>[k,v.map(a=>a.toString())])),diagnostics:x.diagnostics};}
function targetFrom(x){return {jets:x.jets.map(v=>v.map(ballFrom)),normal:x.normal.map(ballFrom),...Object.fromEntries(scalarNames.map(k=>[k,ballFrom(x[k])])),branch:Object.fromEntries(Object.entries(x.branch).map(([k,v])=>[k,v.map(u.parse)])),diagnostics:x.diagnostics};}
function run(packetPath,outDir){
 const bytes=fs.readFileSync(packetPath),packet=JSON.parse(bytes);
 if(packet.version!=="HELD10-PAID-TERMINAL-PACKET-v1"||packet.identity.field!==EXPECTED.field||packet.identity.curve!==EXPECTED.curve||packet.identity.joint!==EXPECTED.joint||packet.identity.meridian!==EXPECTED.meridian||hash(encode(canonical(packet.raw)))!==EXPECTED.curve)throw Error("Unpaid or different complete terminal packet");
 if(packet.vertical_translation!=="-658234538667/144115188075855872"||packet.chart_inactive!==true||packet.rpp_exact_zero!==true)throw Error("Different original placement or terminal chart");
 const names=["certify_paid_shoulder_terminal.cjs","extract_paid_shoulder_terminal_packet.cjs","uniform_shoulder_terminal_jets.cjs","certified_developable_terminal_series.cjs","common_finite_collar_frenet.cjs","keep_macro_variable_anisotropy.cjs","raw100_inward_height.cjs","verify_uniform_shoulder_terminal_jets.cjs","audit_developable_terminal_series.cjs","joint_cap_extended_dirichlet.cjs"];
 const sources=Object.fromEntries(names.map(n=>[n,hash(fs.readFileSync(path.join(__dirname,n)))]));
 const required={"uniform_shoulder_terminal_jets.cjs":"47f8f721d9cf79951fee18939ff80e4c52fa634cb31d1c2d23cbf4020eaea62b","certified_developable_terminal_series.cjs":"e44fb0d396d78924c4b68df51c033b6f5d15b09799d8dc0733f25d2c3a53a428","common_finite_collar_frenet.cjs":"658c530bdf3d3a68e8eb8733982df59aad9f67a801cc3f9cbc54cdcfd3727ecd","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e","raw100_inward_height.cjs":"e87bf1136434e4699a18a1f4cdc4fac9e4d3bc2bd61fc63ed61c0e3500ed0e85","verify_uniform_shoulder_terminal_jets.cjs":"bba353d292f8015d74124c298a481695c3287215672b715f3d44148bbdb1cacb","audit_developable_terminal_series.cjs":"767ef69249a54c6e6b8caa63c4a768b971b5b5c23271cb4beda8608679f42c6e"};
 for(const [name,want]of Object.entries(required))if(sources[name]!==want)throw Error("Unreviewed terminal source: "+name);
 for(const [name,want]of Object.entries(packet.identity.sources)){if(!want||hash(fs.readFileSync(path.join(__dirname,name)))!==want)throw Error("Original packet source differs: "+name);}
 for(const name of ["extract_paid_shoulder_terminal_packet.cjs","joint_cap_extended_dirichlet.cjs"])if(!packet.identity.sources[name])throw Error("Original packet source is absent: "+name);
 const identity={input_packet_sha256:hash(bytes),field:EXPECTED.field,curve:EXPECTED.curve,sources,node:process.version,v8:process.versions.v8};
 fs.mkdirSync(outDir,{recursive:true});const cacheDir=path.join(outDir,"compositions");fs.mkdirSync(cacheDir,{recursive:true});
 const bookFile=path.join(outDir,"terminal-cache.json"),identityText=JSON.stringify(identity),identityHash=hash(identityText);
 let book=fs.existsSync(bookFile)?read(bookFile):{identity,checks:null,target:null,phase_sha256:null,entries:{}};
 if(JSON.stringify(book.identity)!==identityText)throw Error("Terminal recovery source or exact input changed");
 if(book.complete_original_terminal_circle){const file=path.join(outDir,"terminal.json"),old=fs.readFileSync(file);if(hash(old)!==book.receipt_sha256)throw Error("Completed terminal receipt changed");const receipt=JSON.parse(old);if(JSON.stringify(receipt.identity)!==identityText||receipt.complete_original_terminal_circle!==true)throw Error("Completed terminal identity differs");console.log(JSON.stringify({stage:"reused_complete_original_terminal_circle",receipt_sha256:book.receipt_sha256}));return receipt;}
 if(!book.checks){
  const report=require("./verify_uniform_shoulder_terminal_jets.cjs").run(),audit=require("./audit_developable_terminal_series.cjs");
  const checkedSources=audit.verifySources(),independent=audit.run();
  book.checks={explicit_jets:report,independent_source_guards:checkedSources,independent_audit:independent};
  atomic(bookFile,book);console.log(JSON.stringify({stage:"independent_checks",explicit:report,full_fourier_circle_components:independent.circle_full_fourier_sixjets}));
 }
 const targetFile=path.join(outDir,"original-developable-target.json");let target;
 if(book.target){
  const data=fs.readFileSync(targetFile);if(hash(data)!==book.target)throw Error("Paid original target changed");
  const saved=JSON.parse(data);if(saved.identity_sha256!==identityHash)throw Error("Different target source identity");target=targetFrom(saved.target);
 }else{
  if(fs.existsSync(targetFile))throw Error("An unregistered preserved target requires explicit recovery");
  target=dev.terminalSeries(packet.raw,u.parse(packet.radius_center),{radius_error:u.parse(packet.radius_error)});
  atomic(targetFile,{identity_sha256:identityHash,target:targetJSON(target)});
  book.target=hash(fs.readFileSync(targetFile));book.phase_sha256=hash(encode(ballJSON(target.phase)));atomic(bookFile,book);
  console.log(JSON.stringify({stage:"actual_original_target",sha256:book.target,phase_sha256:book.phase_sha256,branch:Object.fromEntries(Object.entries(target.branch).map(([k,v])=>[k,v.map(a=>a.num())])),radius_center:packet.radius_center,radius_error:packet.radius_error}));
 }
 if(hash(encode(ballJSON(target.phase)))!==book.phase_sha256)throw Error("Complete original phase enclosure changed");
 let calls=0;
 function cachedCompose(trace,phase,order=0){
  if(hash(encode(ballJSON(phase)))!==book.phase_sha256)throw Error("Changed physical radius or angular phase");
  const descriptor={trace,order},key=hash(encode(descriptor)),file=path.join(cacheDir,key+".json"),binding={identity_sha256:identityHash,phase_sha256:book.phase_sha256,descriptor};
  calls++;
  if(book.entries[key]){
   const data=fs.readFileSync(file);if(hash(data)!==book.entries[key])throw Error("A paid finite composition changed");
   const saved=JSON.parse(data);if(JSON.stringify(saved.binding)!==JSON.stringify(binding))throw Error("Exact original trace differs from its checkpoint");
   console.log(JSON.stringify({stage:"finite_composition",call:calls,key,reused:true,derivative:order,maximum_original_frequency:Math.max(0,...trace.modes)}));
   return ballFrom(saved.value);
  }
  if(fs.existsSync(file))throw Error("An unregistered preserved composition requires explicit recovery");
  const begin=Date.now(),value=u.composeTrace(trace,phase,order);
  atomic(file,{binding,value:ballJSON(value)});book.entries[key]=hash(fs.readFileSync(file));atomic(bookFile,book);
  console.log(JSON.stringify({stage:"finite_composition",call:calls,key,reused:false,derivative:order,maximum_original_frequency:Math.max(0,...trace.modes),milliseconds:Date.now()-begin,uniform_series_error:fr.q(value.err,dev.SCALE).num()}));
  return value;
 }
 const shoulder=u.posteriorSixJetBundles(packet,target,{composeTrace:cachedCompose}),result=u.projectDifferenceBundles(shoulder,target,u.parse(packet.vertical_translation));
 if(calls!==30)throw Error("Incomplete original terminal component set");
 const receipt={identity,target_sha256:book.target,phase_sha256:book.phase_sha256,composition_sha256:book.entries,physical_end:packet.physical_end,radius_center:packet.radius_center,radius_error:packet.radius_error,exact_mean_shift:packet.exact_mean_shift,vertical_translation:packet.vertical_translation,posterior:packet.posterior,axis:packet.axis,...result,complete_original_terminal_circle:true,bridge_constructed:false,closed_surface_complete:false};
 const outfile=path.join(outDir,"terminal.json");
 if(fs.existsSync(outfile)){if(fs.readFileSync(outfile,"utf8")!==encode(receipt))throw Error("A different terminal conclusion already exists");}else atomic(outfile,receipt);
 book.complete_original_terminal_circle=true;book.receipt_sha256=hash(fs.readFileSync(outfile));atomic(bookFile,book);
 console.log(JSON.stringify({stage:"complete_original_terminal_circle",receipt_sha256:book.receipt_sha256,field:EXPECTED.field,curve:EXPECTED.curve,display:result.display,normal_derivative_bounds:result.normal_derivative_bounds.map(x=>u.parse(x).num()),bridge_constructed:false,closed_surface_complete:false}));
 return receipt;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run,ballJSON,ballFrom,targetJSON,targetFrom};
