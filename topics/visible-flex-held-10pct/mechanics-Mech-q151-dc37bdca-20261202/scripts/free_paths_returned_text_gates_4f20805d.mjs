import {readFileSync, writeFileSync} from 'node:fs';
import {dirname, join} from 'node:path';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';

function auditText(run, docPairs, source, archive) {
  const check = (v, msg) => { if (!v) throw Error(msg); };
  const relative = (a,b) => b === 0 ? null : Math.abs(a-b)/Math.abs(b);
  const ordered = a => Array.isArray(a) ? a.map(ordered) : a && typeof a==='object' ?
    Object.fromEntries(Object.keys(a).sort().map(k=>[k,ordered(a[k])])) : a;
  const same = (a,b) => JSON.stringify(ordered(a)) === JSON.stringify(ordered(b));
  const measures = o => Object.assign({membrane_J:o.membrane_J,bending_J:o.bending_J,shell_J:o.shell_J},
    Object.fromEntries(Object.entries(o.extrema).map(([k,v])=>[k,v.strain])));
  const output = {schema:'q151-returned-text-gates-v1',case:run.case,source_revision:run.source_sha,
    workflow_run:String(run.run_id),archive,verified_text_files_sha256:source,
    byte_verification:{whole_zip_reread:false,state_npz_reread:0,npy_payloads_rehashed:0},
    paths:{}};
  const allMembers = new Set();
  for (const [kind,nativeName,native,rbName,reader] of docPairs) {
    const srcSHA = source[nativeName];
    check(native.status==='complete_solver_grid' && reader.complete && reader.producer_status===native.status, 'Incomplete source');
    check(reader.kind===kind && native.kind===kind && native.provenance.source_revision===run.source_sha &&
      reader.producer.source_revision===run.source_sha && same(native.provenance,reader.producer), 'Source producer');
    check(reader.request.checkpoint_signature===native.checkpoint_signature && reader.request.path_sha256===srcSHA &&
      srcSHA===run.outputs[nativeName].sha256 && source[rbName]===run.outputs[rbName].sha256, 'Source signature');
    check(native.states.length===reader.planned_states && reader.records.length===native.states.length &&
      reader.producer_states===native.states.length && reader.request.indices.every((v,i)=>v===i) &&
      reader.request.indices.length===native.states.length, 'Source controls');
    const sig=native.checkpoint_signature, parents=new Map();
    const prefix='states/'+nativeName.slice(0,-5)+'-checkpoints/'+sig.slice(0,16)+'/';
    const keys=Object.keys(measures(reader.records[0].fine));
    const requiredKeys=['membrane_J','bending_J','shell_J','middle_min','middle_max',
      'interior_min','interior_max','exterior_min','exterior_max'];
    const completeMetrics = o => Object.keys(o).length===requiredKeys.length && requiredKeys.every(k=>Object.hasOwn(o,k));
    check(completeMetrics(measures(reader.records[0].fine)),'Global metric coverage');
    const peaks=Object.fromEntries(keys.map(k=>[k,Math.max(...reader.records.map(r=>Math.abs(measures(r.fine)[k])))]));
    const counts={native:0,fine:0,producer_global:0,producer_regional:0,producer_three:0,
      strict_global:0,strict_global_failed:0,strict_global_undefined:0,strict_three:0};
    const combos={producer:{},strict:{}};
    for (let i=0;i<8;i++) { const k=i.toString(2).padStart(3,'0'); combos.producer[k]=combos.strict[k]=0; }
    const failures={},zeroFine=[],endpoints=[],matched=new Set();
    const gate=native.stationarity_gate;
    check(Number.isFinite(gate) && gate>0,'Stationarity threshold');
    for (let i=0;i<reader.records.length;i++) {
      const r=reader.records[i],s=native.states[i];
      check(r.ordinal===i && ['degree','branch','index','target_mm'].every(k=>r[k]===s[k]),'State order or material control');
      const group=kind==='amplitude' ? s.branch+':'+s.degree : 'continuous';
      const parent=parents.get(group) ?? (kind==='amplitude' ? 'initial-'+s.branch+'-'+s.degree : 'natural-A');
      const expected=s.branch+'-'+s.degree+'-'+s.index+'.npz';
      const name=prefix+expected, saved=run.outputs[name];
      check(r.filename===expected && r.parent===parent && saved && !matched.has(name) &&
        saved.sha256===r.npz_sha256 && saved.npy_raw_payload_sha256['x.npy']===r.x_sha256 &&
        Object.keys(saved.npy_raw_payload_sha256).sort().join(',')==='parent.npy,record.npy,x.npy','Ancestry or manifest disagreement');
      parents.set(group,r.x_sha256); matched.add(name); allMembers.add(name);
      const coarse=measures(r.coarse), fine=measures(r.fine);
      check(completeMetrics(coarse)&&completeMetrics(fine),'Coarse and fine metric coverage');
      const failed=[],undefinedKeys=[];
      for(const k of keys) {
        const a=coarse[k],b=fine[k]; check(Number.isFinite(a)&&Number.isFinite(b),'Nonfinite metric');
        const frac=relative(a,b);
        if(frac===null){
          undefinedKeys.push(k);zeroFine.push({ordinal:i,metric:k,absolute:Math.abs(a-b),
            relative_to_fine:null,relative_to_fine_path_peak:peaks[k]===0?null:Math.abs(a-b)/peaks[k]});
        }else if(frac>.02) {failed.push(k);failures[k]=(failures[k]||0)+1;}
      }
      const strict=failed.length?false:undefinedKeys.length?null:true;
      const residuals=[s.projected_gradient,r.projected_gradient_fine.projected_inf];
      check(residuals.every(v=>Number.isFinite(v)&&v>=0),'Missing or invalid projected gradient');
      const ng=residuals[0]<=gate, fg=residuals[1]<=gate;
      check(ng===s.stationary && fg===r.fine_residual_within_native_gate &&
        r.regional_2pct===(r.failed_regional_metrics.length===0),'Native or readback gate');
      counts.native+=+ng;counts.fine+=+fg;counts.producer_global+=+r.global_2pct;counts.producer_regional+=+r.regional_2pct;
      counts.producer_three+=+(fg&&r.global_2pct&&r.regional_2pct);
      counts.strict_global+=+(strict===true);counts.strict_global_failed+=+(strict===false);
      counts.strict_global_undefined+=+(strict===null);counts.strict_three+=+(fg&&strict===true&&r.regional_2pct);
      combos.producer[[fg,r.global_2pct,r.regional_2pct].map(Number).join('')]++;
      if(strict!==null) combos.strict[[fg,strict,r.regional_2pct].map(Number).join('')]++;
      if((kind==='amplitude' && s.branch==='from-full' && [0,native.intervals].includes(s.index)) ||
         (kind==='cycle' && s.branch==='forward' && s.degree===30)){
        const role=kind==='cycle'?'well':s.index===0?'full':'zero';
        endpoints.push({role,degree:s.degree,ordinal:i,C_mm:s.C_mm,C_over_C0:s.C_over_C0,x_sha256:r.x_sha256,
          native:{membrane_J:s.membrane_J,bending_J:s.bending_J,shell_J:s.total_J,mid_abs:s.mid_abs,surface_abs:s.surface_abs},
          coarse,fine,native_projected_gradient:s.projected_gradient,fine_projected_gradient:r.projected_gradient_fine.projected_inf});
      }
    }
    check(matched.size===Object.keys(run.outputs).filter(n=>n.startsWith(prefix)).length,'Manifest membership coverage');
    output.paths[kind]={kind,states:native.states.length,material_size:native.size,h_mm:native.h_mm,scale:native.scale,
      native_grid:[native.nr,native.nt,native.K,native.M],readback_grids:Object.values(reader.readback_grids).map(g=>[g.nr,g.nt]),
      producer_checkpoint_signature:sig,stationarity_gate:gate,matched_state_manifest_entries:matched.size,
      matched_text_parent_links:native.states.length,independent_chains:parents.size,counts,combinations:combos,
      zero_fine_values:zeroFine,strict_failed_metrics:failures,endpoints};
  }
  check(output.paths.amplitude.states===250 && output.paths.cycle.states===74 && allMembers.size===324,'Expected complete K17 free paths');
  const z=output.paths.amplitude.endpoints.find(v=>v.degree===30 && v.role==='zero');
  const w=output.paths.cycle.endpoints.find(v=>v.role==='well');
  output.thirty_degree_zero_minus_well_J={};
  for(const k of ['membrane_J','bending_J','shell_J']) {
    const coarse=z.coarse[k]-w.coarse[k],fine=z.fine[k]-w.fine[k];
    output.thirty_degree_zero_minus_well_J[k]={native:z.native[k]-w.native[k],coarse,fine,
      abs_change:Math.abs(coarse-fine),relative_to_abs_fine:relative(coarse,fine)};
  }
  output.combination_order=['fine_stationarity','global','producer_regional'];
  output.rule='Each of nine global quantities uses abs(coarse-fine)/abs(fine). A zero fine value has an absolute and path-peak diagnostic; relative status is undefined. Compact readbacks preserve regional flags and failed names only.';
  output.interpretation='These are actual fixed-field readbacks and native equilibria. Independent stationarity, displacement-space, angle-step and physical convergence remain separate.';
  return output;
}

// Usage: node scripts/free_paths_returned_text_gates_4f20805d.mjs RUN_JSON PARAMETER_JSON OUTPUT_JSON
const [runFile,paramFile,outFile]=process.argv.slice(2);
if(!outFile) throw Error('Expected RUN_JSON PARAMETER_JSON OUTPUT_JSON');
const sha=b=>createHash('sha256').update(b).digest('hex');
const raw=readFileSync(runFile),run=JSON.parse(raw),cfg=JSON.parse(readFileSync(paramFile));
if(sha(raw)!==cfg.receipt_sha256 || run.source_sha!==cfg.revision || run.case!==cfg.case || String(run.run_id)!==cfg.run) throw Error('Wrong run receipt');
const evidence={}, pairs=[];
const dir=join(dirname(runFile),'output');
for(const kind of ['amplitude','cycle']){
  const names=Object.keys(run.outputs).filter(n=>!n.includes('/') && n.includes('-'+kind+'-') && n.endsWith('.json'));
  if(names.length!==1) throw Error('Ambiguous native document');
  const n=names[0],gz=n.slice(0,-5)+'-readback.json.gz',buf=readFileSync(join(dir,n)),zip=readFileSync(join(dir,gz));
  for(const [file,bytes] of [[n,buf],[gz,zip]]){
    if(bytes.length!==run.outputs[file].bytes || sha(bytes)!==run.outputs[file].sha256) throw Error('Changed source '+file);
    evidence[file]=sha(bytes);
  }
  pairs.push([kind,n,JSON.parse(buf),gz,JSON.parse(gunzipSync(zip))]);
}
evidence.run=sha(raw);
const product=auditText(run,pairs,evidence,{id:cfg.artifact_id,advertised_sha256:cfg.artifact_sha256});
writeFileSync(outFile,JSON.stringify(product,null,2)+'\n');
