/* Read current small ports from paid fields. No primal or Jacobian solve. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const core=require("./shared_raw_shoulder.cjs");
const {load,validate,boundary}=require("./common_cap_quintic_trial.cjs");
const sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
const read=p=>JSON.parse(fs.readFileSync(p));
const encoded=x=>JSON.stringify(x)+"\n";
const demand=(ok,s)=>{if(!ok)throw Error(s);};
function run(original,direct,out){
 const full=path.join(original,"full"),controls=path.join(full,"parameters"),jointPath=path.join(controls,"keep-shared-shoulder/joint-full72-axis-return.json"),capPath=path.join(controls,"keep-shared-cap/joint-full72-axis-return-cap.json");
 const rawPath=path.join(__dirname,"parameters/keep-shared-cap/raw-100.json"),geoPath=path.join(__dirname,"parameters/null-original-returns/keep/annulus-final.json"),supportPath=path.join(__dirname,"parameters/keep-shared-shoulder/equator-support.json");
 const fieldPath=path.join(full,"shoulder/field.json"),capFieldPath=path.join(full,"cap/quintic.json"),edgePath=path.join(full,"cap/edge.json");
 const joint=read(jointPath),saved=read(fieldPath),w=read(capFieldPath),data=load(rawPath,geoPath,capPath),support=read(supportPath),fine=read(path.join(direct,"jets-24.json"));
 demand(sha(fieldPath)==="6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac"&&sha(capFieldPath)==="47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a","Different paid current fields");
 demand(sha(jointPath)==="d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28"&&sha(capPath)==="a3f0ee771648562b31154627b905a6fd99854cd1a44c475243546fb87d9dfe89","Different current complete controls");
 demand(sha(supportPath)===joint.inputs.support&&sha(rawPath)===joint.inputs.raw&&saved.binding.raw===data.identity.canonical&&joint.canonical_sha256===data.identity.canonical&&fine.curve===data.identity.canonical&&fine.field_sha256===sha(fieldPath),"Different canonical or source identity");
 validate(w,data.identity);
 const edge=boundary(w);demand(encoded(edge)===encoded(read(edgePath)),"Changed paid cap boundary observations");
 const ports=core.ports(support,data.raw,96,fine.r,fine.u.length).right(Array(96).fill(0));
 demand(encoded(ports.values.map(v=>v[0]))===encoded(fine.u)&&encoded(ports.values.map(v=>v.slice(4)))===encoded(fine.target),"Direct observer and original raw port labels or targets differ");
 const K=saved.field.K,fin=saved.field.final;
 demand(K===48&&saved.binding.radial_rule==="lobatto6"&&saved.field.radial_rule==="lobatto6"&&fin.f<2e-10&&saved.field.z.every(x=>x===0),"Incomplete paid original shoulder");
 const check=[...saved.field.y[0].slice(0,K),...saved.field.y.at(-1).slice(0,K).map((v,k)=>v-ports.M[k]),saved.field.y.at(-1)[K]-ports.N[0]];
 const endpoint=[...fin.left,...fin.right,fin.mean];
 demand(encoded(check)===encoded(endpoint),"Paid endpoint words changed when read with the original ports");
 const result={identity:data.identity,source:sha(__filename),sources:{"shared_raw_shoulder.cjs":sha(require.resolve("./shared_raw_shoulder.cjs")),"common_cap_quintic_trial.cjs":sha(require.resolve("./common_cap_quintic_trial.cjs"))},
  fields:{shoulder:sha(fieldPath),cap:sha(capFieldPath)},direct:sha(path.join(direct,"jets-24.json")),
  cap_signed:{inner:edge.inner_slope_difference,outer:edge.outer_slope_difference},
  shoulder_endpoint:endpoint,cone:{M:Array.from(ports.M),N:Array.from(ports.N)},material_gap:fin.gap,
  original_residuals:{shoulder:fin.f,cap:w.collocation.history.at(-1)},
  scope:"Exact observations of paid fields and original raw ports; no new nonlinear field or response column"};
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,encoded(result));
 console.log(encoded({stage:"paid_current_small_observations",sha256:sha(out),canonical:data.identity.canonical,fields:result.fields,original_residuals:result.original_residuals}).trim());return result;
}
if(require.main===module)run(...process.argv.slice(2));
module.exports={run};
