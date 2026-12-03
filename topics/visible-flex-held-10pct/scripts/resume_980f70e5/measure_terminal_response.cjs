'use strict';
// Measure the same native Schur directions in the two material-axis position and slope rows.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {originalFull,audit,hex}=require('./shared_raw_shoulder.cjs');
const {freeGeometry}=require('./free_equator_geometry.cjs');
const {structuredSolve}=require('./structured_shoulder_linear.cjs');
const {endpointResponse}=require('./free_raw_joint_schur.cjs');
const {runAxes}=require('./terminal_shoulder_axis_response.cjs');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
function main(argv){
 const [jointFile,fieldFile,radialArg,out]=argv,radial=Number(radialArg);
 if(!out||!Number.isInteger(radial)||radial<=0)throw Error('Usage: node measure_terminal_response.cjs joint.json field.json radial output-directory');
 const read=p=>{const bytes=fs.readFileSync(p);return [JSON.parse(bytes),sha(bytes)]};
 const [joint,jointSHA]=read(jointFile),[saved,fieldSHA]=read(fieldFile),{field,binding}=saved;
 const inputFiles={support:'parameters/keep-shared-shoulder/equator-support.json',raw:'parameters/keep-shared-cap/raw-100.json',fixed:'parameters/keep-shoulder/fixed-target.json',physical:'parameters/keep-shoulder/physical.json'};
 const inputs={};
 for(const [k,v] of Object.entries(inputFiles)){
   const [data,id]=read(path.join(__dirname,v));if(id!==joint.inputs[k]||id!==binding.inputs[k])throw Error('Original input mismatch: '+k);inputs[k]=data;
 }
 if(binding.raw!==joint.canonical_sha256||binding.equator!=='free'||(binding.radial_rule&&binding.radial_rule!=='hermite-simpson')
     ||field.dense||!field.final||field.final.f>=2e-10||field.z.some(z=>z!==0))throw Error('Require the accepted same-curve free original cubic field');
 const eq=inputs.support,raw=inputs.raw,fixed=inputs.fixed;
 for(const [side,words] of Object.entries(joint.words)){
   const modes=side==='z_even_cos_hex'?raw.even:raw.odd;
   for(const [m,word] of Object.entries(words)){const j=modes.indexOf(Number(m));if(j<0)throw Error('Missing material frequency');raw[side][j]=word}
 }
 const sig=[raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
 if(sha(JSON.stringify(sig)+'\n')!==binding.raw)throw Error('Reconstructed space curve differs');
 const control=Array(field.K).fill(0);
 for(const [mode,word] of Object.entries(joint.support_delta_hex)){const j=eq.core_frequencies.indexOf(Number(mode));if(j<0||j>=field.K)throw Error('Inactive equator mode');control[j]=hex(word)}
 if(control.some((v,j)=>v!==field.c[j]))throw Error('Field equator input does not match');
 const gridModes=[...Array.from({length:24},(_,i)=>2*i+2),64,66,68,70,72];
 const at=audit(field,eq,raw,fixed,256,3,c=>c.pr.at,freeGeometry);
 fs.mkdirSync(out,{recursive:true});
 const sources=Object.fromEntries(['shared_raw_shoulder.cjs','free_raw_joint_schur.cjs','terminal_shoulder_axis_response.cjs','terminal_cone_axis_derivative.cjs','structured_shoulder_linear.cjs',path.basename(__filename)].map(f=>[f,sha(fs.readFileSync(path.join(__dirname,f)))]));
 function write(f,v){
   const to=path.join(out,f),tmp=to+'.partial';fs.writeFileSync(tmp,JSON.stringify({binding,field_sha256:fieldSHA,joint_sha256:jointSHA,sources,...v})+'\n');fs.renameSync(tmp,to);
 }
 const response=originalFull(eq,raw,fixed,field.K,radial,control,field,null,ctx=>endpointResponse(ctx,gridModes,(state,directions,cols)=>{
   for(const sub of [3,6])write('axis-'+sub+'.json',runAxes(state,directions,cols,at,sub));
 }),freeGeometry,structuredSolve);
 write('shoulder-jac.json',response);
}
if(require.main===module)main(process.argv.slice(2));
module.exports={main};
