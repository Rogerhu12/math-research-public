'use strict';
// Full original Cartesian readback from a completed field; no nonlinear solve.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function main(argv){
 const [sourceDir,jointFile,fieldFile,radialText,raysText,subText,outDir]=argv;
 if(!outDir)throw Error('source-directory joint field radial rays sub output-directory');
 const src=path.resolve(sourceDir),out=path.resolve(outDir),load=f=>JSON.parse(fs.readFileSync(f));
 const core=require(path.join(src,'shared_raw_shoulder.cjs')),{freeGeometry}=require(path.join(src,'free_equator_geometry.cjs'));
 const joint=load(jointFile),fieldBytes=fs.readFileSync(fieldFile),saved=JSON.parse(fieldBytes),{binding,field}=saved,input={},hashes={};
 for(const [key,name]of Object.entries({support:'keep-shared-shoulder/equator-support.json',raw:'keep-shared-cap/raw-100.json',fixed:'keep-shoulder/fixed-target.json',physical:'keep-shoulder/physical.json'})){
  const bytes=fs.readFileSync(path.join(src,'parameters',name));hashes[key]=sha(bytes);
  if(hashes[key]!==joint.inputs[key]||hashes[key]!==binding.inputs[key])throw Error('Original input differs: '+key);input[key]=JSON.parse(bytes);
 }
 const {raw,support,fixed}=input;
 for(const [component,words]of Object.entries(joint.words)){
  if(!['x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'].includes(component))throw Error('Unknown raw component');
  const modes=component==='z_even_cos_hex'?raw.even:raw.odd;
  for(const [mode,word]of Object.entries(words)){
   const i=modes.indexOf(Number(mode));if(i<0||!Number.isFinite(core.hex(word)))throw Error('Unknown physical word');raw[component][i]=word;
  }
 }
 const curve=sha(JSON.stringify([raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex])+'\n');
 if(curve!==joint.canonical_sha256||curve!==binding.raw||binding.equator!=='free')throw Error('Different complete common curve or equator');
 const supportSHA=sha(JSON.stringify(Object.entries(joint.support_delta_hex).sort((a,b)=>Number(a[0])-Number(b[0])))+'\n');
 if(supportSHA!==binding.support)throw Error('Support control binding differs');
 const control=Array(field.K).fill(0);
 for(const [mode,word]of Object.entries(joint.support_delta_hex)){
  const i=support.core_frequencies.indexOf(Number(mode));if(i<0||i>=field.K)throw Error('Unknown support mode');control[i]=core.hex(word);
 }
 if(control.some((x,i)=>x!==field.c[i])||field.z.some(x=>x!==0))throw Error('Original control words differ');
 if(!field.final||!(field.final.f<1e-10))throw Error('Incomplete original nonlinear field');
 if((field.radial_rule||'hermite-simpson')!==(binding.radial_rule||'hermite-simpson'))throw Error('Different dense radial reconstruction');
 if(core.hex(raw.R_hex)!==fixed.physical_cut.radius||core.hex(raw.W_hex)!==fixed.physical_cut.backgroundSlope||field.grid[0]!==0||Math.abs(field.grid.at(-1)-core.hex(binding.cut))>Number.EPSILON*Math.max(1,Math.abs(core.hex(binding.cut)))||core.hex(binding.chart)!==.8)throw Error('Changed original metric, chart, or range');
 const radial=Number(radialText),rays=Number(raysText),sub=Number(subText);
 if(![radial,rays,sub].every(x=>Number.isInteger(x)&&x>0)||(rays&(rays-1))||rays<4*field.K+2)throw Error('Invalid original readback resolution');
 fs.mkdirSync(out,{recursive:true});
 const fieldSHA=sha(fieldBytes),write=(name,data)=>{const file=path.join(out,name);fs.writeFileSync(file+'.partial',JSON.stringify(data)+'\n');fs.renameSync(file+'.partial',file);};
 const frame=core.audit(field,support,raw,fixed,rays,sub,null,freeGeometry,jets=>write('edge.json',{binding,field_sha256:fieldSHA,order:field.K,radial,rays,minimum_RK4_substeps:sub,...jets}));
 const report={binding,field_sha256:fieldSHA,order:field.K,radial,actual_nodes:field.grid.length,frame_rays:rays,minimum_RK4_substeps:sub,history:field.history,endpoint:field.final,endpoint_l2:Math.hypot(...field.final.left,...field.final.right,field.final.mean),frame,
  sources:{reader:sha(fs.readFileSync(__filename)),...Object.fromEntries(['shared_raw_shoulder.cjs','free_equator_geometry.cjs'].map(name=>[name,sha(fs.readFileSync(path.join(src,name)))]))},scope:'Original full Cartesian finite readback of unchanged paid field; no continuous certificate'};
 write('readback.json',report);console.log(JSON.stringify({curve,field:fieldSHA,endpoint_l2:report.endpoint_l2,original_residual:field.final.f,frame}));
}
if(require.main===module)main(process.argv.slice(2));
module.exports={main};
