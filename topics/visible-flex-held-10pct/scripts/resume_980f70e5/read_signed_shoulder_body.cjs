'use strict';
// Read a paid original field through the complete R250 fixed-reference-angle system.
// This is a numerical trial. A continuous residual certificate is a separate calculation.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const core=require('./shared_raw_shoulder.cjs');
const {freeGeometry}=require('./free_equator_geometry.cjs');
const {fixedChartBody}=require('./fixed_chart_signed_body.cjs');
const digest=x=>crypto.createHash('sha256').update(x).digest('hex');
function run(args,hooks={}){
 const known=new Set(['field','support','raw','fixed','physical','joint','rays','step','sub','out','terminal-state','field-sha256']);
 const opt={};
 for(let i=0;i<args.length;i+=2){
  const key=args[i].replace(/^--/,'');
  if(!args[i].startsWith('--')||!known.has(key)||args[i+1]===undefined)throw Error('Unknown or unpaired argument '+args[i]);
  opt[key]=args[i+1];
 }
 const parameters=JSON.parse(fs.readFileSync(opt.joint,'utf8'));
 const inputs={},hashes={};
 for(const key of ['support','raw','fixed','physical']){
  const data=fs.readFileSync(opt[key]);hashes[key]=digest(data);
  if(hashes[key]!==parameters.inputs[key])throw Error('Original input mismatch: '+key);
  inputs[key]=JSON.parse(data);
 }
 const fieldBytes=fs.readFileSync(opt.field),fieldSHA=digest(fieldBytes),saved=JSON.parse(fieldBytes);
 if(opt['field-sha256']&&fieldSHA!==opt['field-sha256'])throw Error('Paid field SHA differs');
 if(!saved.binding||!saved.field||saved.binding.equator!=='free')throw Error('The zero-initial-error reader requires a bound free-equator field');
 if(Object.keys(hashes).some(key=>saved.binding.inputs[key]!==hashes[key]))throw Error('Field belongs to another metric or original input');
 const {raw,fixed,support}=inputs;
 for(const [component,words]of Object.entries(parameters.words)){
  if(!['x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'].includes(component))throw Error('Unknown physical component');
  const modes=component==='z_even_cos_hex'?raw.even:raw.odd;
  for(const [mode,word]of Object.entries(words)){
   const index=modes.indexOf(Number(mode));
   if(index<0||!Number.isFinite(core.hex(word)))throw Error('Unknown physical word');
   raw[component][index]=word;
  }
 }
 const signature=[raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
 const curve=digest(JSON.stringify(signature)+'\n');
 if(curve!==parameters.canonical_sha256||curve!==saved.binding.raw)throw Error('Whole shared spatial curve differs');
 if(core.hex(raw.R_hex)!==fixed.physical_cut.radius||core.hex(raw.W_hex)!==fixed.physical_cut.backgroundSlope)throw Error('Physical meridian differs');
 const physicalEnd=core.hex(saved.binding.cut);
 if(saved.field.grid[0]!==0||Math.abs(saved.field.grid.at(-1)-physicalEnd)>Number.EPSILON*Math.max(1,Math.abs(physicalEnd))||core.hex(saved.binding.chart)!==.8)
  throw Error('Original material range or chart differs');
 if(!saved.field.final||!(saved.field.final.f<1e-10))throw Error('Original finite equations are incomplete');
 if((saved.field.radial_rule||'hermite-simpson')!==(saved.binding.radial_rule||'hermite-simpson'))throw Error('Field reconstruction differs from its binding');
 const rays=Number(opt.rays||512),step=Number(opt.step||.0005),sub=Number(opt.sub||3);
 if(!(step>0)||!Number.isInteger(sub)||sub<1)throw Error('Invalid readback resolution');
 const bodyOptions=hooks.bodyOptions||{};
 for(const key of Object.keys(bodyOptions))if(!['sampleDegree','sampleSubcells','onStart','onSample'].includes(key))
  throw Error('Unknown optional finite-trial hook: '+key);
 if(hooks.onValidated)hooks.onValidated({fieldSHA,saved,parameters,inputs,hashes,curve,rays,step,sub});
 let terminal=null;
 const reader=(hooks.readerFactory||fixedChartBody)(support,{...bodyOptions,hex:core.hex,rays,maxStep:step,physicalEnd,onFinish:opt['terminal-state']?z=>{terminal={rays:z.n,theta:Array.from(z.theta),state:Array.from(z.state)};}:undefined});
 const numerical=core.audit(saved.field,support,raw,fixed,rays,sub,reader,freeGeometry);
 const report={field_sha256:fieldSHA,curve,inputs:hashes,source_sha256:Object.fromEntries(['shared_raw_shoulder.cjs','free_equator_geometry.cjs','fixed_chart_signed_body.cjs','read_signed_shoulder_body.cjs'].map(name=>[name,digest(fs.readFileSync(path.join(__dirname,name)))])),radial_rule:saved.field.radial_rule||'hermite-simpson',order:saved.field.K,maximum_step:step,minimum_substeps:sub,continuous_certificate:false,closed_surface_complete:false,numerical};
 if(terminal)fs.writeFileSync(opt['terminal-state'],JSON.stringify({field_sha256:fieldSHA,...terminal})+'\n');
 if(opt.out)fs.writeFileSync(opt.out,JSON.stringify(report,null,2)+'\n');
 else process.stdout.write(JSON.stringify(report,null,2)+'\n');
 return report;
}
if(require.main===module)run(process.argv.slice(2));
module.exports={run};
