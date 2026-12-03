"use strict";
/* Reuse the field and one full original Schur solve for endpoint and spatial material derivatives. */
function originalResponses(shared,endpointResponse,structuredSolve,freeGeometry,runAxes,input){
 const {support,raw,fixed,field,order,radial,modes}=input,profile=shared.makeProfile(fixed);
 return shared.originalFull(support,raw,fixed,order,radial,field.c,field,null,ctx=>{
    let directions;
    const solve=(...args)=>{directions=structuredSolve(...args);return directions;};
    const original=endpointResponse({...ctx,bandSolve:solve},modes);
    const cols=original.columns.map(x=>[x[0],Number(x.slice(1))]);
    if(!directions)throw Error("Missing the original full nodal tangent");
    const axis3=runAxes(ctx,directions,cols,profile.at,3),axis6=runAxes(ctx,directions,cols,profile.at,6);
    return {endpoint:original,axis3,axis6};
 },freeGeometry,structuredSolve);
}
if(require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p));
 const shared=require("./shared_raw_shoulder.cjs"),{endpointResponse}=require("./free_raw_joint_schur.cjs"),{structuredSolve}=require("./structured_shoulder_linear.cjs"),{freeGeometry}=require("./free_equator_geometry.cjs"),{runAxes}=require("./terminal_shoulder_axis_response.cjs"),{install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
 const [seed,joint,radialArg,modeList,out]=process.argv.slice(2);
 if(!out||!shared.makeProfile)throw Error("Use original-field.json joint.json radial mode-list output.json with the original profile export.");
 const params=path.join(__dirname,"parameters"),p=read(path.join(params,"keep-shared-shoulder/joint-cap-shoulder-support.json")),ctl=read(joint),sc=read(seed),f=sc.field;
 if(JSON.stringify(p.inputs)!==JSON.stringify(ctl.inputs)||JSON.stringify(ctl.inputs)!==JSON.stringify(sc.binding.inputs)||sc.binding.equator!=="free"||sc.binding.cut!==p.cut_hex||sc.binding.chart!==p.chart_falloff_hex)throw Error("Foreign free-equator field");
 const get=(name,file)=>{const b=fs.readFileSync(path.join(params,file));if(hash(b)!==p.inputs[name])throw Error("Changed original "+name);return JSON.parse(b);};
 const raw0=get("raw","keep-shared-cap/raw-100.json"),support=get("support","keep-shared-shoulder/equator-support.json"),fixed=get("fixed","keep-shoulder/fixed-target.json");
 get("physical","keep-shoulder/physical.json");
 const raw=install(raw0,{base_raw:p.inputs.raw,complete_cartesian_words_sha256:ctl.canonical_sha256,planar_order:"signed-final-source-words"},ctl),id=hash(JSON.stringify(canonical(raw))+"\n"),cs=hash(JSON.stringify(Object.entries(ctl.support_delta_hex).sort((a,b)=>Number(a[0])-Number(b[0])))+"\n");
 if(id!==ctl.canonical_sha256||id!==sc.binding.raw||sc.binding.support!==cs||!f.final||!(f.final.f<=2e-10)||f.z.some(z=>z!==0))throw Error("Wrong or unfinished original point");
 const order=f.K,radial=Number(radialArg),modes=modeList.split(",").map(Number);
 if(!Number.isInteger(radial)||radial<2||!modes.length||modes.some((v,i)=>!Number.isInteger(v)||v<2||v%2||(i&&modes[i-1]>=v)))throw Error("Invalid physical grid or modes");
 const changes=Array(order).fill(0);
 for(const [k,v]of Object.entries(ctl.support_delta_hex)){const idx=support.core_frequencies.indexOf(Number(k));if(idx<0||idx>=order)throw Error("Original support mode absent");changes[idx]=shared.hex(v);}
 if(changes.some((v,i)=>v!==f.c[i]))throw Error("Different fixed support words");
 const result=originalResponses(shared,endpointResponse,structuredSolve,freeGeometry,runAxes,{support,raw,fixed,field:f,order,radial,modes});
 Object.assign(result,{binding:sc.binding,field_sha256:hash(fs.readFileSync(seed)),joint_sha256:hash(fs.readFileSync(joint)),source:hash(fs.readFileSync(__filename))});
 const tmp=out+".partial";fs.writeFileSync(tmp,JSON.stringify(result)+"\n");fs.renameSync(tmp,out);
}
module.exports={originalResponses};
