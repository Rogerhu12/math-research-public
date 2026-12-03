/* Recover the original shared cap once, retaining each paid Cauchy edge and linear response. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const height=require("./raw100_inward_height.cjs"),cartesian=require("./common_cap_cartesian_cauchy.cjs");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {changedRaw,changedPlanar}=require("./joint_cap_raw_dirichlet.cjs");
const {dirichlet}=require("./keep_positive_cap_dirichlet.cjs");
const {calculate:develop}=require("./common_cap_cartesian_development.cjs");
const {measure}=require("./common_cap_axial_variations.cjs"),{guards}=require("./common_cap_spatial_guard_rows.cjs");
const encode=x=>JSON.stringify(x)+"\n",digest=x=>crypto.createHash("sha256").update(x).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>digest(fs.readFileSync(p));
const MODES=[...Array.from({length:24},(_,i)=>2*i+2),64,66,68,70,72];
function atomic(p,data){fs.mkdirSync(path.dirname(p),{recursive:true});const t=p+".tmp-"+process.pid;fs.writeFileSync(t,data);fs.renameSync(t,p);}
function create(rawPath,geoPath,controlPath,out){
 const control=read(controlPath),sharedPath=path.resolve(path.dirname(controlPath),control.shared_definition.file);
 if(sha(rawPath)!==control.base_raw||sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(sharedPath)!==control.shared_definition.sha256)throw Error("Changed original physical input");
 const raw=install(read(rawPath),control,read(sharedPath)),geo=read(geoPath),curveID=digest(encode(canonical(raw)));
 if(curveID!==control.complete_cartesian_words_sha256||curveID!=="0d6f634586fcc67777d2277371e5fffca0adbe9cb09ea60e72871e180087e8f4")throw Error("This recovery requires the complete 0d6f curve");
 const files=["raw100_inward_height.cjs","common_cap_cartesian_cauchy.cjs","joint_cap_extended_dirichlet.cjs","joint_cap_raw_dirichlet.cjs","joint_cap_signed_response.cjs","joint_cap_fine_response.cjs","common_cap_axial_variations.cjs","common_cap_spatial_guard_rows.cjs","common_cap_cartesian_development.cjs","keep_extended_taylor_port.cjs","keep_positive_cap_dirichlet.cjs"];
 const sources=Object.fromEntries(files.map(f=>[f,sha(path.join(__dirname,f))]));
 const values=[];for(let i=1;i<=2048;i++){const t=2*Math.PI*i/1024*(1+i%175),x=(i-1000)/329,z=1.1+i*.001122334455667788;values.push(Math.sin(t),Math.cos(t),Math.exp(x),Math.log(z),Math.hypot(x,z,1.127+i*.0001357913),z**1.5,Math.atan2(x,z),Math.sqrt(z));}
 const runtime={node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null,flags:process.execArgv,elementary_words:digest(Buffer.from(Float64Array.from(values).buffer))};
 const identity={canonical_curve:curveID,controls:sha(controlPath),shared_controls:sha(sharedPath),raw:sha(rawPath),metric_windows:sha(geoPath),marked_metric:control.marked_metric,runtime,sources,driver:sha(__filename)};
 fs.mkdirSync(out,{recursive:true});atomic(path.join(out,"identity.json"),encode(identity));
 let computed=0,reused=0;
 function key(kind,binding){return {kind,binding,runtime};}
 function file(k){return path.join(out,"cache",k.kind+"-"+digest(encode(k))+".json");}
 function take(k){const f=file(k);if(!fs.existsSync(f))return null;const q=read(f);if(encode(q.key)!==encode(k)||q.payload_sha256!==digest(encode(q.payload)))throw Error("Checkpoint identity or digest mismatch: "+path.basename(f));reused++;return q.payload;}
 function put(k,v){if(!v||!Number.isFinite(v.original_residual??0))throw Error("Nonfinite checkpoint");const z={key:k,payload_sha256:digest(encode(v)),payload:v};atomic(file(k),encode(z));computed++;console.log(JSON.stringify({stage:k.kind,key:path.basename(file(k)),payload:z.payload_sha256,computed,reused}));return v;}
 function memo(k,fn){return take(k)||put(k,fn());}
 function edgeProvider(curve,metric,options){
  const opts={...options,orders:224},k=key("height-edge",{curve:canonical(curve),metric,options:opts,source:sources["raw100_inward_height.cjs"]});
  const e=memo(k,()=>height.solve(curve,metric,opts).records.at(-1)),n=Math.floor(options.orders/2)+1;
  return {...e,height:e.height.slice(0,n),radial:e.radial.slice(0,n)};
 }
 function cartesianProvider(curve,metric,options){return memo(key("cartesian-edge",{curve:canonical(curve),metric,options,source:sources["common_cap_cartesian_cauchy.cjs"]}),()=>cartesian.solve(curve,metric,options).records.at(-1));}
 function dirichletProvider(curve,metric,inner,outer,options){
  const count=Math.floor(options.maxOuter/2)+1;
  const equation={curve:canonical(curve),metric,inner,outer:{r:outer.r,height:outer.height.slice(0,count),radial:outer.radial.slice(0,count)},nr:options.nr,nt:options.nt,maxOuter:options.maxOuter,source:sources["keep_positive_cap_dirichlet.cjs"]};
  const baseKey=key("base-field",equation),saved=take(baseKey);let fieldID;
  const opts={...options,...(saved?{seed:saved.material.relative_height}:{}),observeField:state=>{
   if(!(state.original_residual<5e-12&&state.minimum_concavity>0&&state.minimum_vertical>0))throw Error("Original cap field did not meet its own nonlinear solver threshold");
   fieldID=digest(encode(state.material));
   if(saved){if(fieldID!==digest(encode(saved.material)))throw Error("Restored original field changed; no cached tangent may be consumed");}
   else put(baseKey,state);
  },variationProvider:(rhs,compute)=>memo(key("linear-column",{equation:digest(encode(equation)),field:fieldID,rhs,observer:sources["common_cap_axial_variations.cjs"]}),compute)};
  return dirichlet(curve,metric,inner,outer,opts);
 }
 const providers={edgeProvider,cartesianProvider,dirichletProvider};
 function prepare(){
  const opts={nodes:1024,modes:224,step:.000035,stop:.2566,orders:192};edgeProvider(raw,geo,opts);
  for(const [family,change,unit,high]of[["vertical",changedRaw,1e-9,1e-13],["horizontal",changedPlanar,1e-11,1e-14]])for(const m of MODES){edgeProvider(change(raw,[[m,m<64?unit:high]],height.hex),geo,opts);console.log(JSON.stringify({prepared:family+"-"+m}));}
  for(const axis of [0,1,2])cartesianProvider(raw,geo,{...opts,orders:224,axis});
  return {canonical_curve:curveID,shape_modes:MODES,shape_columns:58,polar_columns:6,computed,reused};
 }
 function solve(nr,nt){
  if(![576,1152].includes(nr)||![256,512].includes(nt))throw Error("Unregistered recovery grid");
  const bound={identity,nr,nt,fineTheta:4096};
  const measured=memo(key("development",bound),()=>({...develop(raw,geo,control,nr,nt,4096,providers),canonical_curve:curveID,controls:identity.controls}));
  const response=memo(key("response",bound),()=>measure(raw,geo,control,measured,MODES,nt,ctx=>({...guards(ctx),unprojected:{actual:ctx.model.actual,modes:ctx.model.modes,units:ctx.model.relative_units,labels:ctx.model.columns_reported,boundary_inputs:ctx.inputs,cauchy_edge:ctx.edge}}),providers));
  const report={identity,nr,nt,fineTheta:4096,shape_columns:58,polar_columns:6,shape_modes:MODES,development:measured,response};
  atomic(path.join(out,`response-${nr}-${nt}.json`),encode(report));
  const summary={canonical_curve:curveID,nr,nt,original_residual:response.original_residual,shape_rms:response.shape_rms,axis_baseline:response.axis_baseline_frozen,outer_mixed:measured.results.outer.max[4],linear_max:response.linear_max,report_sha256:digest(encode(report)),computed,reused};
  atomic(path.join(out,`receipt-${nr}-${nt}.json`),encode(summary));console.log(JSON.stringify(summary));return report;
 }
 return {identity,prepare,solve};
}
if(require.main===module){const [r,g,c,o,phase="all",nr="1152",nt="256"]=process.argv.slice(2),job=create(r,g,c,o);if(phase==="all"||phase==="prepare")console.log(JSON.stringify(job.prepare()));if(phase==="all"||phase==="solve")job.solve(+nr,+nt);if(!["all","prepare","solve"].includes(phase))throw Error("Unknown phase");}
module.exports={create,MODES};
