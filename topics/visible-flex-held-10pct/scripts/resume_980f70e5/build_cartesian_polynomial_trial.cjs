'use strict';
// Define a finite piecewise polynomial trial from an already-paid field.
// The binary Fourier samples are exact input words for later rational interpolation.
// The ODE/FFT arithmetic here is not used as an enclosure or an existence proof.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib'),crypto=require('node:crypto');
const {fft}=require('./fixed_chart_signed_body.cjs');
const reader=require('./read_signed_shoulder_body.cjs');
const {fixedChartCartesian}=require('./fixed_chart_cartesian_trial.cjs');
const PARITY=[0,1,0,0,1,0,1,0,1,0,1,0],MAGIC='HELD10-CARTESIAN-TRIAL-v1\n';
const digest=data=>crypto.createHash('sha256').update(data).digest('hex');
function writeAll(fd,buffer){let offset=0;while(offset<buffer.length){const n=fs.writeSync(fd,buffer,offset,buffer.length-offset);if(n<=0)throw Error('Incomplete trial write');offset+=n;}}

function run(args){
 const opt={},forward=[];
 for(let i=0;i<args.length;i+=2){
  if(args[i+1]===undefined)throw Error('Unpaired argument');
  const key=args[i].replace(/^--/,'');
  if(['trial','degree','subcells','order'].includes(key))opt[key]=args[i+1];
  else forward.push(args[i],args[i+1]);
 }
 if(!opt.trial)throw Error('--trial is required');
 if(forward.includes('--out')||forward.includes('--terminal-state'))throw Error('The trial driver owns its report filenames');
 const degree=Number(opt.degree||8),subcells=Number(opt.subcells||2),order=Number(opt.order||256),samples=degree*subcells;
 if(!Number.isInteger(degree)||degree<2||degree>16||!Number.isInteger(subcells)||subcells<1||
    !Number.isInteger(order)||order<1)throw Error('Invalid interpolation shape');
 const filename=path.resolve(opt.trial),contextPath=filename+'.context.json.gz',reportPath=filename+'.readback.json';
 fs.mkdirSync(path.dirname(filename),{recursive:true});
 if(fs.existsSync(filename)||fs.existsSync(contextPath))throw Error('Refusing to replace an existing finite trial');
 let fd=null,header=null,contextSHA=null,re=null,im=null,record=null,active=-1,completed=0,largestDiscard=0;
 const sourceNames=['build_cartesian_polynomial_trial.cjs','fixed_chart_cartesian_trial.cjs','fixed_chart_signed_body.cjs','read_signed_shoulder_body.cjs','shared_raw_shoulder.cjs','free_equator_geometry.cjs'];
 const sources=Object.fromEntries(sourceNames.map(name=>[name,digest(fs.readFileSync(path.join(__dirname,name)))]));
 const result=reader.run([...forward,'--out',reportPath],{
  readerFactory:fixedChartCartesian,
  onValidated(z){
   if(2*order>=z.rays)throw Error('Retained full modes must lie strictly below the angular Nyquist mode');
   // The saved legacy left support controls are inactive for the free equator:
   // its true initial curve is defined by the same corrected left N trace.
   if(z.saved.field.z.some(x=>x!==0))throw Error('Auxiliary right raw offsets are not part of this finite trial');
   header={version:1,field_sha256:z.fieldSHA,curve:z.curve,inputs:z.hashes,source_sha256:sources,
    degree,subcells,order,components:12,angular_step:1,rays:z.rays,maximum_step:z.step,minimum_substeps:z.sub,parity:PARITY,
    coefficients:'positive Laurent coefficients of exp(i*xi); odd rows multiplied by i',
    interpolation:'degree equidistant rational Lagrange points on each exact subcell',
    physical_end_hex:z.saved.binding.cut,chart_end_hex:z.saved.binding.chart,
    reconstruction:z.saved.field.radial_rule||'hermite-simpson',cells:z.saved.field.grid.length-1,
    continuous_certificate:false};
  },
  bodyOptions:{sampleDegree:degree,sampleSubcells:subcells,
   onStart(z){
    const context={field_sha256:header.field_sha256,grid:z.g,fy:z.fy.map(v=>Array.from(v)),
      numerical_mean_shift:z.meanShift,physical_end:z.physicalEnd,source_sha256:sources};
    const bytes=Buffer.from(JSON.stringify(context)+'\n');contextSHA=digest(bytes);
    fs.writeFileSync(contextPath,zlib.gzipSync(bytes));
    header.context_sha256=contextSHA;header.context_file=path.basename(contextPath);
    fd=fs.openSync(filename,'wx');writeAll(fd,Buffer.from(MAGIC+JSON.stringify(header)+'\n'));
    re=new Float64Array(z.n);im=new Float64Array(z.n);
   },
   onSample(z){
    if(z.samples!==samples)throw Error('Sampling pattern changed');
    const width=order+1;
    if(z.sample===0){
     if(z.index!==completed)throw Error('Original radial cell order changed');
     active=z.index;record=Buffer.alloc(8+8*(samples+1)*12*width);
     record.writeUInt32LE(z.index,0);record.writeUInt32LE(samples+1,4);
    }
    if(z.index!==active)throw Error('Missing radial trial samples');
    for(let component=0;component<12;component++){
     re.set(z.state.subarray(component*z.n,(component+1)*z.n));im.fill(0);fft(re,im);
     const offset=8+8*(z.sample*12+component)*width;
     for(let k=0;k<=order;k++){
      const value=PARITY[component]?(k?im[k]/z.n:0):re[k]/z.n;
      if(!Number.isFinite(value))throw Error('Nonfinite Fourier sample');
      record.writeDoubleLE(value,offset+8*k);
     }
     for(let k=order+1;k<z.n/2;k++)largestDiscard=Math.max(largestDiscard,Math.hypot(re[k],im[k])/z.n);
    }
    if(z.sample===samples){
     const packed=zlib.gzipSync(record),length=Buffer.alloc(4);length.writeUInt32LE(packed.length);
     writeAll(fd,length);writeAll(fd,packed);completed++;
     if(completed%16===0||completed===header.cells){
      fs.fsyncSync(fd);
      fs.writeFileSync(filename+'.checkpoint.json',JSON.stringify({field_sha256:header.field_sha256,
       completed_cells:completed,byte_length:fs.fstatSync(fd).size,largest_discarded_sample_coefficient:largestDiscard,
       continuous_certificate:false})+'\n');
      process.stdout.write(JSON.stringify({completed_cells:completed,total:header.cells})+'\n');
     }
    }
   }
  }
 });
 if(completed!==header.cells)throw Error('The finite trial does not cover the whole original field');
 fs.fsyncSync(fd);fs.closeSync(fd);
 const answer={...header,completed_cells:completed,context_sha256:contextSHA,
  trial_sha256:digest(fs.readFileSync(filename)),trial_bytes:fs.statSync(filename).size,
  largest_discarded_sample_coefficient:largestDiscard,readback_sha256:digest(fs.readFileSync(reportPath)),
  numerical:result.numerical,closed_surface_complete:false};
 fs.writeFileSync(filename+'.manifest.json',JSON.stringify(answer,null,2)+'\n');
 process.stdout.write(JSON.stringify({complete_finite_trial:true,cells:completed,trial_sha256:answer.trial_sha256,
  sampled_radius:result.numerical.maxRadius,continuous_certificate:false})+'\n');
 return answer;
}
if(require.main===module)run(process.argv.slice(2));
module.exports={run,MAGIC,PARITY};
