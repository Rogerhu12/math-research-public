/* One real common-curve cap return, saving the paid primal and all true spatial end data. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),{solve}=require("./raw100_inward_height.cjs"),{solve:cartesian}=require("./common_cap_cartesian_cauchy.cjs");
const {dirichlet}=require("./keep_positive_cap_dirichlet.cjs"),{calculate}=require("./common_cap_cartesian_development.cjs");
const encode=x=>JSON.stringify(x)+"\n",hash=x=>crypto.createHash("sha256").update(x).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function write(p,q){fs.mkdirSync(path.dirname(p),{recursive:true});const s=encode(q),t=p+".tmp-"+process.pid;fs.writeFileSync(t,s);fs.renameSync(t,p);return hash(s);}
function run(rawPath,geoPath,controlPath,out,nr=1152,nt=256){
 const control=read(controlPath),shared=path.resolve(path.dirname(controlPath),control.shared_definition.file);
 if(sha(rawPath)!==control.base_raw||sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(shared)!==control.shared_definition.sha256||control.marked_metric!=="8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991")throw Error("Changed original fixed metric or common-curve inputs");
 const raw=install(read(rawPath),control,read(shared)),geo=read(geoPath),curve=hash(encode(canonical(raw)));
 if(curve!==control.complete_cartesian_words_sha256||![576,1152].includes(nr)||![256,512].includes(nt))throw Error("Unidentified common curve or original trial grid");
 const sources=Object.fromEntries(["raw100_inward_height.cjs","common_cap_cartesian_cauchy.cjs","keep_positive_cap_dirichlet.cjs","common_cap_cartesian_development.cjs","keep_extended_taylor_port.cjs"].map(f=>[f,sha(path.join(__dirname,f))]));
 const identity={canonical_curve:curve,controls:sha(controlPath),shared_controls:sha(shared),raw:sha(rawPath),metric_windows:sha(geoPath),marked_metric:control.marked_metric,nr,nt,fineTheta:4096,sources,driver:sha(__filename),runtime:{node:process.version,v8:process.versions.v8,deno:globalThis.Deno?.version||null}};
 write(path.join(out,"identity.json"),identity);let ports,fieldSHA;
 const edgeProvider=(r,g,o)=>{const q=solve(r,g,o).records.at(-1);write(path.join(out,"height-edge.json"),{identity,options:o,edge:q});return q;};
 const cartesianProvider=(r,g,o)=>{const q=cartesian(r,g,o).records.at(-1);write(path.join(out,`cartesian-edge-${o.axis}.json`),{identity,options:o,edge:q});return q;};
 const dirichletProvider=(r,g,a,b,o)=>{
  const q=dirichlet(r,g,a,b,o),{material,...p}=q;ports=p;fieldSHA=write(path.join(out,"field.json"),{identity,material});write(path.join(out,"ports.json"),{identity,ports:p,field_sha256:fieldSHA});
  if(!(q.original_residual<5e-12&&q.minimum_concavity>0&&q.minimum_vertical>0))throw Error("New common cap did not converge on its original positive branch");return q;
 };
 const development=calculate(raw,geo,control,nr,nt,4096,{edgeProvider,cartesianProvider,dirichletProvider});
 const slopeRMS=Math.hypot(...[ports.inner,ports.outer].flatMap(p=>p.signed.map((v,k)=>v*(k?Math.SQRT1_2:1))));
 const q={identity,field_sha256:fieldSHA,original_residual:ports.original_residual,minimum_concavity:ports.minimum_concavity,minimum_vertical:ports.minimum_vertical,shape_rms:slopeRMS,ports,development};
 const reportSHA=write(path.join(out,"trial.json"),q),d=development.results.outer;
 console.log(JSON.stringify({canonical_curve:curve,original_residual:ports.original_residual,shape_rms:slopeRMS,axis:[d.range_axisX-d.ref_axisX,d.range_axisY-d.ref_axisY],outer_turn:d.quarterAngleError,outer_six:d.max,inner_six:development.results.inner.max,field_sha256:fieldSHA,report_sha256:reportSHA}));return q;
}
if(require.main===module){const [raw,geo,controls,out,nr="1152",nt="256"]=process.argv.slice(2);run(raw,geo,controls,out,+nr,+nt);}
module.exports={run};
