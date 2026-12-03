"use strict";
/* Consume only already-paid original terminal/cache/BVP artifacts.
 * All finite centers and every source word are retained; no primal is solved.
 * The true free vertical placement is mean_u(X_z-C_z), never a binary shift.
 */
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const fr=require("./common_finite_collar_frenet.cjs"),u=require("./uniform_shoulder_terminal_jets.cjs");
const v=require("./structured_uniform_terminal_jets.cjs"),saved=require("./certify_paid_shoulder_terminal.cjs");
const {canonical}=require("./joint_cap_extended_dirichlet.cjs");
const hash=x=>crypto.createHash("sha256").update(x).digest("hex"),encode=x=>JSON.stringify(x)+"\n",read=f=>JSON.parse(fs.readFileSync(f));
const FIELD="6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",CURVE="bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9";
const PACKET="7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc",RECEIPT="819f9e02b7a750cbcad6a4dd3d83b9f27c3aa95e3033c173aaa6555fa5c87338";
const BODY_RECEIPT="093e7febe6cda254b3efb92a4d3bb61fb842d77756554e7fc129137b88782370",BVP_RECEIPT="2a673e4d171414c06e227b4bade02d6ac1be01f26455cbad0494383c981e37e7";
function requireHash(file,want){const data=fs.readFileSync(file);if(hash(data)!==want)throw Error("Changed paid bytes: "+file);return data;}
function atomic(f,x){fs.writeFileSync(f+".next",encode(x));fs.renameSync(f+".next",f);}
function equal(a,b,label){if(JSON.stringify(a)!==JSON.stringify(b))throw Error("Different "+label);}
function integerBound(x){if(x.scale_bits!==240||!/^[0-9]+$/.test(x.integer))throw Error("Invalid paid posterior integer");return fr.q(BigInt(x.integer),1n<<240n);}
function run(parentDir,bodyDir,bvpFile,outDir){
 const packet=JSON.parse(requireHash(path.join(parentDir,"terminal-packet.json"),PACKET)),original=JSON.parse(requireHash(path.join(parentDir,"terminal.json"),RECEIPT)),book=read(path.join(parentDir,"terminal-cache.json"));
 if(packet.identity.field!==FIELD||packet.identity.curve!==CURVE||hash(encode(canonical(packet.raw)))!==CURVE||original.identity.input_packet_sha256!==PACKET||original.complete_original_terminal_circle!==true||book.complete_original_terminal_circle!==true||book.receipt_sha256!==RECEIPT)throw Error("Original complete terminal identity differs");
 equal(book.identity,original.identity,"weighted parent identity");equal(book.entries,original.composition_sha256,"weighted entries");equal(packet.posterior,original.posterior,"original posterior");
 const originalSources={"extract_paid_shoulder_terminal_packet.cjs":"b8415fdf94b401886306970a83862622c5872e752b2b4d5139ddc6b05ee06463","certify_signed_polynomial_trial.cjs":"30c0aac1a7d0ec263975df0a7d4bcfee64347c714475058cba959d7924609410","certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88","cartesian_polynomial_trial_reader.cjs":"ec3aadab7459e9b638fb122fe997c0e4524cbc5222d37ca6f43c290cce184d41","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e","joint_cap_extended_dirichlet.cjs":"469599cae906a542b166b903a4bc271b0c893cf0aa507bffbe828929b2a79250"};
 equal(Object.keys(packet.identity.sources).sort(),Object.keys(originalSources).sort(),"original source set");
 for(const [name,want]of Object.entries(originalSources))if(packet.identity.sources[name]!==want)throw Error("Absent original source: "+name);
 const pins={"uniform_shoulder_terminal_jets.cjs":"99c7f907dd2d6991f9f323f183fc8ea3d6601b47f6b0979234a29ed0f33ffdcb","structured_uniform_terminal_jets.cjs":"6a7ea9d76c2656375c46a5dd8fabeab8e3851cc4b72cbf2d3231c87c7ca79713","certified_developable_terminal_series.cjs":"e44fb0d396d78924c4b68df51c033b6f5d15b09799d8dc0733f25d2c3a53a428","common_finite_collar_frenet.cjs":"658c530bdf3d3a68e8eb8733982df59aad9f67a801cc3f9cbc54cdcfd3727ecd","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e","raw100_inward_height.cjs":"e87bf1136434e4699a18a1f4cdc4fac9e4d3bc2bd61fc63ed61c0e3500ed0e85","certify_paid_shoulder_terminal.cjs":"c474ca627e215f6a50e4db2696f8d6797b3351185f83f586a6be4928619e76a2","joint_cap_extended_dirichlet.cjs":"469599cae906a542b166b903a4bc271b0c893cf0aa507bffbe828929b2a79250","verify_uniform_shoulder_terminal_jets.cjs":"bba353d292f8015d74124c298a481695c3287215672b715f3d44148bbdb1cacb","verify_structured_terminal_vectors.cjs":"46d9a58ee30b7922a03bf3ee4a637b0fd11999e85159ee15350fff19e4cc3d08","verify_physical_mean_terminal.cjs":"fe728821087ad37cf01474f2fe317cef9b8bda3e891f005b441f1c7c339d59b4"};
 for(const [name,want]of Object.entries(pins))requireHash(path.join(__dirname,name),want);
 const bodyReceipt=JSON.parse(requireHash(path.join(bodyDir,"uniform-terminal.json"),BODY_RECEIPT)),bodyBook=read(path.join(bodyDir,"uniform-terminal-cache.json"));
 if(bodyBook.complete!==true||bodyBook.receipt_sha256!==BODY_RECEIPT||bodyReceipt.complete_original_terminal_circle!==true||bodyReceipt.identity.parent_packet_sha256!==PACKET||bodyReceipt.identity.parent_receipt_sha256!==RECEIPT||bodyReceipt.identity.phase_sha256!==book.phase_sha256||bodyReceipt.identity.field!==FIELD||bodyReceipt.identity.curve!==CURVE)throw Error("Unpaid finite body cache");
 equal(bodyBook.identity,bodyReceipt.identity,"body cache identity");equal(bodyBook.body_entries,bodyReceipt.body_sha256,"body cache entries");
 equal(bodyReceipt.identity.weighted_parent_identity,original.identity,"body parent identity");
 if(bodyReceipt.identity.sources["refine_paid_shoulder_terminal_uniform.cjs"]!=="b184746bf3a129cd976581b5831678c55307558bfa6589e9abd552d3fdf664a2"||bodyReceipt.identity.sources["compose_original_finite_uniform.cjs"]!=="d46fedbdef8ad88c69fd217d2603989c32458400770f5b3f4624f20c4c913814"||bodyReceipt.identity.sources["uniform_shoulder_terminal_jets.cjs"]!=="7988930b56ad36e9deab0da375ca6226d1989708f114b530a32f9dc13d431539")throw Error("Different historical finite body evaluation");
 const bvp=JSON.parse(requireHash(bvpFile,BVP_RECEIPT));
 if(bvp.packet_sha256!==PACKET||bvp.paid_bvp_sha256!=="52fea863030f1de94da83a2f9b9f17bdf5e8e309f5ed27670c40d10125d84dbf"||bvp.source_sha256!=="142850ac958dc8cc414414d69c26975edbbaf7e2ce7b5583265b52ea0f7380a4")throw Error("Different paid BVP source");
 equal(bvp.identity,packet.identity,"BVP original identity");
 const refined=bvp.results.find(x=>x.frame_order===128);
 if(!refined||refined.position_order!==256||refined.body_frequency_max!==384||refined.all_body_words_retained!==true||refined.position_has_an_unfixed_vertical_mean!==true||refined.uniform_errors_are_C0_only!==true||refined.original_true_surface_unchanged!==true||refined.new_primal_solved!==false)throw Error("Wrong centered posterior semantics");
 const targetData=JSON.parse(requireHash(path.join(parentDir,"original-developable-target.json"),book.target));
 if(book.target!==original.target_sha256||book.phase_sha256!==original.phase_sha256||targetData.identity_sha256!==hash(JSON.stringify(original.identity)))throw Error("Different original target");
 const target=saved.targetFrom(targetData.target);
 if(hash(encode(saved.ballJSON(target.phase)))!==book.phase_sha256)throw Error("Different physical phase");
 const nextPacket={...packet,posterior:{...packet.posterior,frame:integerBound(refined.original_frame_operator_bound).toString(),position:integerBound(refined.original_centered_position_bound).toString()}};
 const weightedMemo=new Map(),bodyMemo=new Map();
 function weighted(trace,phase,order=0){
  if(hash(encode(saved.ballJSON(phase)))!==book.phase_sha256)throw Error("Different weighted physical angle");
  const descriptor={trace,order},key=hash(encode(descriptor));if(weightedMemo.has(key))return weightedMemo.get(key);
  if(!book.entries[key])throw Error("Missing paid weighted finite trace");
  const z=JSON.parse(requireHash(path.join(parentDir,"compositions",key+".json"),book.entries[key]));
  if(z.binding.identity_sha256!==hash(JSON.stringify(original.identity))||z.binding.phase_sha256!==book.phase_sha256)throw Error("Wrong weighted binding");equal(z.binding.descriptor,descriptor,"weighted trace");
  const value=saved.ballFrom(z.value);weightedMemo.set(key,value);return value;
 }
 function body(trace,phase,order=0){
  if(hash(encode(saved.ballJSON(phase)))!==book.phase_sha256)throw Error("Different uniform physical angle");
  const descriptor={trace,order,cutoff:256},key=hash(encode(descriptor));if(bodyMemo.has(key))return bodyMemo.get(key);
  if(!bodyBook.body_entries[key])throw Error("Missing paid original body trace");
  const z=JSON.parse(requireHash(path.join(bodyDir,"body-compositions",key+".json"),bodyBook.body_entries[key]));
  if(z.binding_sha256!==hash(encode(bodyReceipt.identity))||z.semantics!=="uniform_c0")throw Error("Body trace lost C0 provenance");equal(z.descriptor,descriptor,"body trace");
  const value=new u.Uniform(saved.ballFrom(z.value));bodyMemo.set(key,value);return value;
 }
 const checks={vectors:require("./verify_structured_terminal_vectors.cjs").run(),mean:require("./verify_physical_mean_terminal.cjs").run()};
 const shoulder=v.posteriorSixJetBundles(nextPacket,target,{composeTrace:weighted,composeUniformTrace:body});
 shoulder.position_posterior_is_physically_centered=true;
 const actual=u.projectDifferenceBundles(shoulder,target,fr.q(0),{center_physical_vertical_mean:true});
 if(weightedMemo.size!==18||bodyMemo.size!==12)throw Error("Incomplete original terminal cache");
 const d0=u.parse(packet.vertical_translation),margin=fr.q(619n,500000000000n),oldPosition=u.parse(packet.posterior.position);
 if(u.parse(original.bounds[0].ambient[0]).cmp(margin)>=0)throw Error("Old mean placement interval not paid");
 const meanCenter=u.parse(actual.finite_vertical_mean.center),meanError=u.parse(actual.finite_vertical_mean.error);
 const candidate=[meanCenter.sub(meanError).sub(oldPosition),meanCenter.add(meanError).add(oldPosition)];
 const legacy=[d0.sub(margin),d0.add(margin)],lo=candidate[0].cmp(legacy[0])>0?candidate[0]:legacy[0],hi=candidate[1].cmp(legacy[1])<0?candidate[1]:legacy[1];
 if(lo.cmp(hi)>0||lo.abs().cmp(fr.q(1,200000))>=0||hi.abs().cmp(fr.q(1,200000))>=0)throw Error("Inconsistent true vertical placement interval");
 const identity={field:FIELD,curve:CURVE,packet_sha256:PACKET,parent_receipt_sha256:RECEIPT,body_receipt_sha256:BODY_RECEIPT,posterior_receipt_sha256:BVP_RECEIPT,physical_end:packet.physical_end,phase_sha256:book.phase_sha256,sources:{...pins,"consume_structured_mean_terminal.cjs":hash(fs.readFileSync(__filename))},node:process.version,v8:process.versions.v8};
 const placement={kind:"true_terminal_physical_mean_difference",definition:"d_*=(1/(2*pi))*integral_0^(2*pi)[X_z(s_m,u)-C_z(r_m,u)]du; one fixed constant for the full family",mean_measure:"du/(2*pi)",interval:[lo.toString(),hi.toString()],absolute_bound:"1/200000",legacy_display_reference:d0.toString(),legacy_distance_bound:margin.toString(),finite_mean:actual.finite_vertical_mean,packet_sha256:PACKET,source_sha256:identity.sources["consume_structured_mean_terminal.cjs"],canonical:CURVE,shoulder_field:FIELD,physical_end:packet.physical_end,true_geometry_changed_only_by_free_vertical_placement:true};
 const targetBundles=[target.jets[0],target.jets[1],target.jets[3]].map(a=>u.physicalBundle(a,target.V));
 const differences=shoulder.bundles.map((rows,j)=>rows.map((a,d)=>u.vectorSub(a,targetBundles[j][d])));
 const finiteMean=u.physicalMean(differences[0][0][2],target.phase);
 equal({center:fr.q(finiteMean.value.re[512],1n<<150n).toString(),error:finiteMean.error().toString()},{center:actual.finite_vertical_mean.center,error:actual.finite_vertical_mean.error},"exported centered finite mean");
 differences[0][0][2]=differences[0][0][2].sub(finiteMean);
 const finitePackage={kind:"HELD10-ORIGINAL-CENTERED-TERMINAL-DIFFERENCES-v1",identity,placement,bundles:differences.map(rows=>rows.map(a=>a.map(x=>saved.ballJSON(x.value)))),posterior_vectors:shoulder.posterior_vectors,normal:u.physicalBundle(target.normal,target.V).map(a=>a.map(x=>saved.ballJSON(x.value))),semantics:"Each finite value has its full C0 arithmetic error; add the separate Euclidean posterior once. True Hermite coefficients are original ODE two-jet differences, not these centers."};
 fs.mkdirSync(outDir,{recursive:true});atomic(path.join(outDir,"centered-finite-differences.json"),finitePackage);
 const finiteSha=hash(fs.readFileSync(path.join(outDir,"centered-finite-differences.json")));
 const receipt={identity,placement,checks,posterior:nextPacket.posterior,posterior_coefficients:shoulder.posterior_coefficients,body_bounds_retained_from_original:packet.posterior,actual,centered_finite_package_sha256:finiteSha,weighted_compositions_reused:18,uniform_compositions_reused:12,new_compositions:0,complete_original_terminal_circle:true,original_surface_unchanged:true,bridge_constructed:false,closed_surface_complete:false};
 atomic(path.join(outDir,"structured-mean-terminal.json"),receipt);const receiptSha=hash(fs.readFileSync(path.join(outDir,"structured-mean-terminal.json")));
 atomic(path.join(outDir,"outputs.json"),{"structured-mean-terminal.json":receiptSha,"centered-finite-differences.json":finiteSha});
 console.log(JSON.stringify({stage:"complete_structured_mean_terminal",receipt_sha256:receiptSha,centered_finite_package_sha256:finiteSha,placement,actual_display:actual.display,posterior:nextPacket.posterior,normal_derivative_bounds:actual.normal_derivative_bounds,bridge_constructed:false,closed_surface_complete:false}));
 return receipt;
}
module.exports={run};
if(require.main===module)run(...process.argv.slice(2));
