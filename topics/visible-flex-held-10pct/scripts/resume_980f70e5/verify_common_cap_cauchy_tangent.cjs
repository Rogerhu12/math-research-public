/* Independent original-solve checks; generated receipts belong in Actions artifacts. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),{hex,solve}=require("./raw100_inward_height.cjs");
const {changedRaw,changedPlanar}=require("./joint_cap_raw_dirichlet.cjs"),{solve:tangent}=require("./common_cap_cauchy_tangent.cjs");
const read=p=>JSON.parse(fs.readFileSync(p)),encode=x=>JSON.stringify(x)+"\n",digest=x=>crypto.createHash("sha256").update(x).digest("hex"),sha=p=>digest(fs.readFileSync(p));
function verify(rawPath,geoPath,controlPath){
 const c=read(controlPath),shared=path.resolve(path.dirname(controlPath),c.shared_definition.file);
 if(sha(rawPath)!==c.base_raw||sha(rawPath)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(geoPath)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(shared)!==c.shared_definition.sha256)throw Error("Wrong original physical input");
 const raw=install(read(rawPath),c,read(shared)),geo=read(geoPath),curve=digest(encode(canonical(raw)));
 if(curve!==c.complete_cartesian_words_sha256)throw Error("Wrong complete curve");
 const options={nodes:1024,modes:224,step:.000035,stop:.2566,orders:192},base=solve(raw,geo,options),flatten=q=>[...q.height,...q.radial],checks=[];
 for(const [column,unit,step]of[[["z",24],1e-9,1e-8],[["p",24],1e-11,1e-9],[["p",68],1e-14,1e-10]]){
  const t=tangent(raw,geo,column,{...options,unit});
  if(encode(t.base)!==encode(base))throw Error("Original finite RK4 base changed for "+column);
  const derivative=flatten(t.derivative.records.at(-1)),change=column[0]==="z"?changedRaw:changedPlanar,rows=[];
  for(const h of [step,step/2,step/4]){
   const hi=flatten(solve(change(raw,[[column[1],h]],hex),geo,options).records.at(-1)),lo=flatten(solve(change(raw,[[column[1],-h]],hex),geo,options).records.at(-1));
   const errors=hi.map((x,i)=>Math.abs((x-lo[i])*unit/(2*h)-derivative[i]));
   rows.push({step:h,max_error:Math.max(...errors),height_max:Math.max(...errors.slice(0,97)),radial_max:Math.max(...errors.slice(97))});
  }
  const row={column,unit,base_bytes_equal:true,derivative_max:Math.max(...derivative.map(Math.abs)),checks:rows};checks.push(row);console.log(encode(row));
 }
 return {canonical_curve:curve,options,base_sha256:digest(encode(base)),source_sha256:sha(require.resolve("./common_cap_cauchy_tangent.cjs")),initial_source_sha256:sha(require.resolve("./analytic_raw_cone_derivatives.cjs")),checks};
}
if(require.main===module){const [raw,geo,controls,out]=process.argv.slice(2),q=verify(raw,geo,controls);fs.writeFileSync(out,encode(q));}
module.exports={verify};
