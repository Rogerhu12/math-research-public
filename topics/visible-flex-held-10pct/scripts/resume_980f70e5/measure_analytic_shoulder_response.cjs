"use strict";
// Restore full original nodal elimination and use analytic raw boundary columns.
// Source directory is explicit so this driver also runs from a recovery bundle.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function main(argv){
 const [sourceDir,jointFile,fieldFile,radialArg,out,modeList]=argv;
 if(!out)throw Error('Usage: source-directory joint.json field.json radial output.json');
 const source=path.resolve(sourceDir),get=n=>require(path.join(source,n));
 const shared=get('shared_raw_shoulder.cjs'),{endpointResponse}=get('free_raw_joint_schur.cjs'),{structuredSolve}=get('structured_shoulder_linear.cjs'),{freeGeometry}=get('free_equator_geometry.cjs'),{runAxes}=get('terminal_shoulder_axis_response.cjs'),{rightPortDirection}=get('analytic_raw_cone_derivatives.cjs');
 const read=f=>JSON.parse(fs.readFileSync(f)),joint=read(jointFile),saved=read(fieldFile),{field,binding}=saved;
 const inputs={};
 for(const [k,p]of Object.entries({raw:'keep-shared-cap/raw-100.json',support:'keep-shared-shoulder/equator-support.json',fixed:'keep-shoulder/fixed-target.json',physical:'keep-shoulder/physical.json'})){
  const b=fs.readFileSync(path.join(source,'parameters',p));if(sha(b)!==joint.inputs[k]||sha(b)!==binding.inputs[k])throw Error('Changed input '+k);inputs[k]=JSON.parse(b);
 }
 const {raw,support,fixed}=inputs;
 for(const [side,words]of Object.entries(joint.words))for(const [m,w]of Object.entries(words)){const j=(side==='z_even_cos_hex'?raw.even:raw.odd).indexOf(Number(m));if(j<0)throw Error('Absent raw frequency');raw[side][j]=w;}
 const sig=[raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
 if(sha(JSON.stringify(sig)+'\n')!==joint.canonical_sha256||binding.raw!==joint.canonical_sha256||binding.equator!=='free'||field.dense||!field.final||field.final.f>2e-10||field.z.some(x=>x!==0))throw Error('Require the completed same-curve original free field');
 const K=field.K,radial=Number(radialArg),control=Array(K).fill(0),modes=modeList?modeList.split(',').map(Number):[...Array.from({length:24},(_,i)=>2*i+2),64,66,68,70,72];
 for(const [m,w]of Object.entries(joint.support_delta_hex)){const j=support.core_frequencies.indexOf(Number(m));if(j<0||j>=K)throw Error('Missing support mode');control[j]=shared.hex(w);}
 if(control.some((v,i)=>v!==field.c[i]))throw Error('Different equator input');
 const tail={modes:Array.from({length:96},(_,j)=>2*j+2),M:[],N:[],columns:[]},profile=shared.makeProfile(fixed);
 const analytic=(raw,k,r,col)=>{
  const v=rightPortDirection(raw,96,r,col,1024,{spatial:false});
  if(!tail.base)tail.base={M:Array.from(v.base.M),N:Array.from(v.base.N)};
  tail.M.push(Array.from(v.derivative.M));tail.N.push(Array.from(v.derivative.N));tail.columns.push(col.join(''));
  return {M:v.derivative.M.slice(0,k),N:v.derivative.N.slice(0,k+1)};
 };
 const response=shared.originalFull(support,raw,fixed,K,radial,control,field,null,ctx=>{
  let axis3,axis6;
  const endpoint=endpointResponse(ctx,modes,(state,directions,columns)=>{
   axis3=runAxes(state,directions,columns,profile.at,3);axis6=runAxes(state,directions,columns,profile.at,6);
  },analytic);
  return {endpoint,axis3,axis6};
 },freeGeometry,structuredSolve);
 const sources=Object.fromEntries(['shared_raw_shoulder.cjs','free_raw_joint_schur.cjs','analytic_raw_cone_derivatives.cjs','terminal_shoulder_axis_response.cjs','terminal_cone_axis_derivative.cjs','structured_shoulder_linear.cjs'].map(f=>[f,sha(fs.readFileSync(path.join(source,f)))]));
 const result={binding,field_sha256:sha(fs.readFileSync(fieldFile)),joint_sha256:sha(fs.readFileSync(jointFile)),sources,source:sha(fs.readFileSync(__filename)),...response,cone:tail};
 const tmp=out+'.partial';fs.writeFileSync(tmp,JSON.stringify(result)+'\n');fs.renameSync(tmp,out);
 const delta=response.axis6.scaled_jacobian.map((row,i)=>Math.max(...row.map((v,j)=>Math.abs(v-response.axis3.scaled_jacobian[i][j]))));
 console.log(JSON.stringify({file:out,sha256:sha(fs.readFileSync(out)),raw:binding.raw,interior:response.endpoint.interior,axis:response.axis6.at_zero,axis3_vs_6_max:delta,columns:response.endpoint.columns}));
}
if(require.main===module)main(process.argv.slice(2));
module.exports={main};
