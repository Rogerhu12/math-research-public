/* A new common input on the original macro-aligned quintic equations; the old field is only a seed. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),kernel=require("./raw100_inward_height.cjs"),common=require("./joint_common_positive_annulus.cjs");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),{inner}=require("./keep_extended_taylor_port.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function write(p,x){fs.mkdirSync(path.dirname(p),{recursive:true});const content=encode(x),tmp=p+".tmp";for(;;){try{fs.writeFileSync(tmp,content);fs.renameSync(tmp,p);return;}catch(e){if(e.code!=="ENOSPC")throw e;try{fs.unlinkSync(tmp);}catch{}console.log(JSON.stringify({waiting_for_disk:true,file:path.basename(p)}));Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,5000);}}}
function saveField(file,w){const before=w.jets.flat(2);write(file,w);const stored=read(file),after=stored.jets.flat(2);let zeros=0;if(before.length!==after.length)throw Error("Changed saved quintic shape");for(let j=0;j<before.length;j++)if(!Object.is(before[j],after[j])){if(!Object.is(before[j],-0)||!Object.is(after[j],0))throw Error("Changed nonzero quintic word");zeros++;}write(file.replace(/\.json$/,"-identity.json"),{memory_jet:hash(words(before)),stored_jet:hash(words(after)),negative_zero_words:zeros});return stored;}
function load(rawPath,geoPath,controlPath){
 const c=read(controlPath),shared=path.resolve(path.dirname(controlPath),c.shared_definition.file);
 if(sha(rawPath)!==c.base_raw||sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(shared)!==c.shared_definition.sha256||c.marked_metric!=="8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991")throw Error("Changed common physical metric or control definition");
 const raw=install(read(rawPath),c,read(shared)),curve=hash(encode(canonical(raw)));if(curve!==c.complete_cartesian_words_sha256)throw Error("Wrong common Cartesian raw");
 return {raw,geo:read(geoPath),control:c,identity:{canonical:curve,control:sha(controlPath),shared:sha(shared),raw:sha(rawPath),geometry:sha(geoPath),marked_metric:c.marked_metric}};
}
function validate(w,identity){
 for(const k of ["canonical","control","shared","raw","geometry"])if(w[k]!==identity[k])throw Error("Changed quintic input: "+k);
 if(encode(w.radial)!==encode(common.nested(2))||w.jets.length!==627||!w.jets.every(n=>n.length===3&&n.every(a=>a.length===97&&a.every(Number.isFinite))))throw Error("Changed original 626-cell representation");
 for(let k=0;k<=96;k++){if(w.jets[0][0][k]!== (k?(w.inner[0][k]||0):0)||w.jets.at(-1)[0][k]!== (k?(w.outer.height[k]||0):w.outer.height[0]-w.base))throw Error("Changed original Dirichlet words");}
}
function boundary(w){
 const first=w.jets[0],last=w.jets.at(-1),difference=(a,b)=>a.map((v,k)=>v-(b[k]||0)),inner=difference(first[1],w.inner[1]),outer=difference(last[1],w.outer.radial);
 const sizes=a=>({l2:Math.hypot(...a),rms:Math.hypot(...a.map((v,k)=>v*(k?Math.SQRT1_2:1))),l1:a.reduce((s,v)=>s+Math.abs(v),0),theta_l1:a.reduce((s,v,k)=>s+Math.abs(2*k*v),0)});
 return {canonical:w.canonical,jet:hash(words(w.jets.flat(2))),base:w.base,first,last,inner:w.inner,outer:w.outer,inner_slope_difference:inner,outer_slope_difference:outer,difference_sizes:{inner:sizes(inner),outer:sizes(outer)}};
}
function trial(rawPath,geoPath,controlPath,seedPath,out){
 const data=load(rawPath,geoPath,controlPath),{raw,geo,control,identity}=data,old=read(seedPath),options={nodes:1024,modes:224,step:.000035,stop:.2566,orders:224};
 if(old.geometry!==identity.geometry||old.raw!==identity.raw||encode(old.radial)!==encode(common.nested(2))||old.jets.length!==627||old.jets[0][0].length!==97)throw Error("Incompatible warm seed");
 const sources=Object.fromEntries(["raw100_inward_height.cjs","common_cap_cartesian_cauchy.cjs","joint_quintic_equation.cjs","keep_extended_taylor_port.cjs"].map(f=>[f,sha(path.join(__dirname,f))])),key={...identity,sources,runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null}};
 write(path.join(out,"identity.json"),key);
 function memo(name,fn){const file=path.join(out,name+".json");if(fs.existsSync(file)){const q=read(file);if(encode(q.identity)!==encode(key))throw Error("Wrong actual Cauchy checkpoint");return q.edge;}const edge=fn();write(file,{identity:key,options,edge});return edge;}
 const edge=memo("height-edge",()=>kernel.solve(raw,geo,options).records.at(-1));
 for(let axis=0;axis<3;axis++)memo("cartesian-edge-"+axis,()=>require("./common_cap_cartesian_cauchy.cjs").solve(raw,geo,{...options,axis}).records.at(-1));
 const port=inner(control.polar_delta_hex.map(kernel.hex)),base=port[0][0],jets=old.jets.map(n=>n.map(a=>a.slice()));
 for(const node of jets)node[0][0]+=old.base-base;
 for(let k=0;k<=96;k++){jets[0][0][k]=k?(port[0][k]||0):0;jets.at(-1)[0][k]=k?(edge.height[k]||0):edge.height[0]-base;}
 const seed={...identity,radial:old.radial,jets,inner:port,outer:edge,base,initial_guess:{canonical:old.canonical,field:sha(seedPath),jet:hash(words(old.jets.flat(2))),role:"warm starting guess only; all new original rows are solved"}};
 validate(seed,identity);write(path.join(out,"seed.json"),seed);
 const ret=require("./joint_quintic_equation.cjs").collocationTrial({rat:seed.radial,jets:seed.jets},raw,geo,kernel,{angles:256,steps:24});
 const field=saveField(path.join(out,"quintic.json"),{...seed,jets:ret.jets,collocation:{input_jet:hash(words(seed.jets.flat(2))),history:ret.history,angular_nodes:256,maximum_steps:24}});validate(field,identity);
 const b=boundary(field);write(path.join(out,"edge.json"),b);console.log(JSON.stringify({canonical:identity.canonical,jet:b.jet,history:ret.history,boundary:b.difference_sizes}));return field;
}
function verify(rawPath,geoPath,controlPath,out){
 const data=load(rawPath,geoPath,controlPath),w=read(path.join(out,"quintic.json"));validate(w,data.identity);
 const g=require("./joint_positive_annulus_guard.cjs"),selection=Array.from({length:626},(_,j)=>j),rows=g.measure(w.jets,w.radial,data.raw,data.geo,kernel.hex,selection,1024,128);write(path.join(out,"continuous-rows.json"),rows);
 const spins=g.endTurns(w.jets,w.radial,data.raw,data.geo,kernel.hex,[[0,"0"],[626,"0"]]);write(path.join(out,"continuous-spins.json"),spins);
 const gradient=g.closure(rows,w.radial,w.jets).trial_gradient_upper,dev=require("./joint_radial_development.cjs"),transfer=dev.integrate(w,rows,spins[0],gradient);
 Object.assign(transfer,{canonical:w.canonical,target_E_upper:dev.metricUpper(w.radial,data.raw,data.geo),outer_spin:spins[1],boundary:boundary(w).difference_sizes});write(path.join(out,"continuous-spatial.json"),transfer);console.log(JSON.stringify(transfer));return transfer;
}
if(require.main===module){const [action,...args]=process.argv.slice(2);if(action==="return")trial(...args);else if(action==="verify")verify(...args);else throw Error("Expected return or verify");}
module.exports={load,validate,boundary,trial,verify};
