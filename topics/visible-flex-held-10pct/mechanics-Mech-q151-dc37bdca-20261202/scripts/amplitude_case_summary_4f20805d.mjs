import {readFileSync,writeFileSync} from 'node:fs';
import {join,dirname} from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';

function caseSummary(run, inputs, reference, sourceHashes, artifact) {
  const documents = {};
  const readers = {};
  for (const name of Object.keys(inputs)) {
    if (sourceHashes[name] !== run.outputs[name].sha256) throw Error('Changed numerical output ' + name);
    const kind = name.includes('-amplitude-') ? 'amplitude' : 'cycle';
    if (name.endsWith('.json')) documents[kind] = JSON.parse(inputs[name]);
    else {
      const lines = inputs[name].trimEnd().split(/\r?\n/);
      const keys = lines.shift().split(',');
      readers[kind] = lines.map(line => {
        const fields = line.split(',');
        if (fields.length !== keys.length) throw Error('Expected the original numeric readback CSV schema');
        return Object.fromEntries(fields.map((v,i) => [keys[i],v]));
      });
    }
  }
  const a = documents.amplitude, c = documents.cycle;
  for (const key of ['size','h_mm','scale','nr','nt','K','M','raw_angles_deg']) {
    if (JSON.stringify(a[key]) !== JSON.stringify(c[key])) throw Error('Fixed and cycle source mismatch ' + key);
  }
  if (a.status!=='complete_solver_grid' || c.status!==a.status) throw Error('Incomplete path pair');
  const iso = reference.models.q151.bending_max_J * (a.h_mm / .6)**3;
  const pick = (o, keys) => Object.fromEntries(keys.map(k=>[k,o[k]]));
  const atMin = (rs,k) => rs.reduce((p,q)=>p[k]<=q[k]?p:q);
  const atMax = (rs,k) => rs.reduce((p,q)=>p[k]>=q[k]?p:q);
  const brief = p => pick(p,['degree','C_mm','C_over_C0','total_J','membrane_J','bending_J','mid_abs','surface_abs','rms_distance_B_mm','amplitude_reaction_N','radial_stiffness_N_per_mm','hessian_min','negative_modes']);
  const byFrac = (u,v) => v.C_over_C0-u.C_over_C0;
  const gate = {};
  const csv = [['kind','ordinal','branch','alpha_deg','target_mm','C_over_C0','membrane_J','bending_J','total_J','mid_abs','surface_abs','radial_N','radial_stiffness_N_per_mm','torque_Nm','hessian_min','native_projected_inf','fine_projected_inf','independent_global_2pct','independent_regional_2pct'].join(',')];
  for (const [k, doc] of Object.entries(documents)) {
    const r = readers[k];
    if (r.length!==doc.states.length) throw Error('Incomplete reader: '+k);
    gate[k] = {count:r.length,native_stationary:0,fine_stationary:0,global_2pct:0,regional_2pct:0,all_three_independent:0,max_native_residual:0,max_fine_residual:0};
    const g = gate[k], good=v=>v.toLowerCase()==='true';
    for (const [i,p] of doc.states.entries()) {
      const q=r[i];
      if (+q.ordinal!==i || q.branch!==p.branch || +q.degree!==p.degree || +q.index!==p.index) throw Error('Wrong per-state readback identity');
      const n=+q.native_residual, f=+q.fine_residual, global=good(q.global_2pct), regional=good(q.regional_2pct);
      if (!Number.isFinite(n) || !Number.isFinite(f)) throw Error('Missing projected residual');
      g.native_stationary+=Number(n<=doc.stationarity_gate);g.fine_stationary+=Number(f<=doc.stationarity_gate);
      g.global_2pct+=Number(global);g.regional_2pct+=Number(regional);g.all_three_independent+=Number(global&&regional&&f<=doc.stationarity_gate);
      g.max_native_residual=Math.max(n,g.max_native_residual);g.max_fine_residual=Math.max(f,g.max_fine_residual);
      csv.push([k,i,p.branch,p.degree,p.target_mm,p.C_over_C0,p.membrane_J,p.bending_J,p.total_J,p.mid_abs,p.surface_abs,p.amplitude_reaction_N,p.radial_stiffness_N_per_mm,p.torque_Nm,p.hessian_min,q.native_residual,q.fine_residual,q.global_2pct,q.regional_2pct].join(','));
    }
  }
  const profiles=[];
  for (const deg of [...new Set(a.states.map(p=>p.degree))].sort((x,y)=>x-y)) {
    const one=a.states.filter(p=>p.degree===deg&&p.branch==='from-full').sort(byFrac);
    const two=a.states.filter(p=>p.degree===deg&&p.branch==='from-revolution').sort(byFrac);
    if (one.length!==a.intervals+1 || one.length!==two.length) throw Error('Incomplete pair of fixed-amplitude histories');
    let floor=one[0], rise=0, origin=one[0], peak=one[0];
    const diffs=[]; const brackets=[];
    const sign=(v,t)=>v>t?1:v< -t?-1:0;
    const ftol=Math.max(1e-8,1e-7*Math.max(...one.map(p=>Math.abs(p.amplitude_reaction_N))));
    for (const [i,p] of one.entries()) {
      if (Math.abs(p.C_over_C0-two[i].C_over_C0)>1e-8) throw Error('Different matched controls');
      if (p.total_J<floor.total_J) floor=p;
      if (p.total_J-floor.total_J>rise) {rise=p.total_J-floor.total_J;origin=floor;peak=p;}
      if (!i) continue;
      const before=one[i-1];diffs.push(p.total_J-before.total_J);
      if (sign(p.amplitude_reaction_N,ftol)*sign(before.amplitude_reaction_N,ftol)<0) brackets.push([p.C_over_C0,before.C_over_C0]);
    }
    const high=atMax(one,'total_J'), start=one[0], zero=one.at(-1);
    const etol=Math.max(1e-13,1e-11*high.total_J),up=diffs.some(x=>x>etol),down=diffs.some(x=>x< -etol);
    profiles.push({degree:deg,start:brief(start),zero:brief(zero),min:brief(atMin(one,'total_J')),max:brief(high),
      full_to_zero_order:up&&down?'mixed':up?'increasing':down?'decreasing':'constant',
      start_to_peak_rise_J:Math.max(0,high.total_J-start.total_J),start_to_peak_over_prescribed_bending:Math.max(0,high.total_J-start.total_J)/iso,
      sampled_max_later_rise_J:rise,sampled_max_later_rise_fraction_pair:[origin.C_over_C0,peak.C_over_C0],sampled_max_later_rise_over_prescribed_bending:rise/iso,
      radial_zero_brackets:brackets,radial_force_sign_tolerance_N:ftol,
      max_surface_at_C_frac:pick(atMax(one,'surface_abs'),['C_over_C0','surface_abs']),max_mid_at_C_frac:pick(atMax(one,'mid_abs'),['C_over_C0','mid_abs']),
      max_fixed_history_gap_J:Math.max(...one.map((p,i)=>Math.abs(p.total_J-two[i].total_J)))});
  }
  const forward=c.states.filter(p=>p.branch==='forward'), reverse=c.states.filter(p=>p.branch==='return');
  const rv=new Map(reverse.map(p=>[p.degree,p]));
  if (rv.size!==forward.length || new Set(forward.map(p=>p.degree)).size!==rv.size || forward.some(p=>!rv.has(p.degree))) throw Error('Incomplete reversible angle sampling');
  const paired=Object.fromEntries(['C_mm','total_J','torque_Nm'].map(k=>[k,Math.max(...forward.map(p=>Math.abs(p[k]-rv.get(p.degree)[k])))]));
  const torque=c.states.reduce((p,q)=>Math.abs(p.torque_Nm)>=Math.abs(q.torque_Nm)?p:q);
  const cycle30=c.states.findIndex(p=>p.degree===30&&p.branch==='forward');
  const valley=c.states[cycle30], zero30=profiles.find(p=>p.degree===30).zero;
  let zero_to_well=null;
  if (valley) {
    const size=zero30.total_J-valley.total_J;
    zero_to_well={...brief(valley),source_ordinal:cycle30,native_well_to_zero_J:size,well_to_zero_over_prescribed_bending:size/iso,
      native_projected_inf:+readers.cycle[cycle30].native_residual,fine_projected_inf:+readers.cycle[cycle30].fine_residual};
  }
  return {csv:csv.join('\n')+'\n',summary:{schema:'q151-verified-native-case-summary-v2',status:'Native equilibria and sampled contours. Independent residual, angular step, quadrature and adjacent-space tests remain separate.',run:String(run.run_id),case:run.case,source_revision:run.source_sha,artifact,
    source_sha256:sourceHashes,source_solver_status:run.solver_step,grid:[a.nr,a.nt,a.K,a.M],C0_mm:a.C0_mm,n_coeff:a.n_coeff,h_mm:a.h_mm,raw_angles_deg:a.raw_angles_deg,
    prescribed_bending_reference_J:iso,independent_gates:gate,profiles,phase_controlled_30deg_well:zero_to_well,
    phase_cycle:{peak_absolute_torque:pick(torque,['degree','branch','C_over_C0','torque_Nm']),max_forward_return_difference:paired,counts:[forward.length,reverse.length],forward:forward.map(p=>pick(p,['degree','C_over_C0','membrane_J','bending_J','total_J','torque_Nm','boundary_active']))},
    scope:'The stationary 30-degree observation comes from the actual phase-controlled solve. Other extrema and rises are measured at the saved controls. Grid-specific sign changes, loop closure and local minima require the separate convergence gates.'}};
}

// node amplitude_case_summary_4f20805d.mjs RUN_JSON PHASE_REFERENCE_JSON SUMMARY_JSON STATES_CSV [artifact_id artifact_sha256]
const [runPath,referencePath,outSummary,outCSV,artifactId,artifactSHA]=process.argv.slice(2);
if(!outCSV) throw Error('Expected RUN_JSON PHASE_REFERENCE_JSON SUMMARY_JSON STATES_CSV [artifact_id artifact_sha256]');
const sha=v=>createHash('sha256').update(v).digest('hex');
const rp=readFileSync(runPath,'utf8'),ref=readFileSync(referencePath,'utf8'),run=JSON.parse(rp),inputs={},h={};
for(const n of Object.keys(run.outputs).filter(n=>!n.includes('/') && (n.endsWith('-readback.csv') || /^4f20805d-(amplitude|cycle)-.*(?<!-readback)\.json$/.test(n)))) {
  inputs[n]=readFileSync(join(dirname(runPath),'output',n),'utf8');h[n]=sha(inputs[n]);
}
if(Object.keys(inputs).length!==4) throw Error('Expected two actual native documents and their two readbacks');
h.run=sha(rp);h.phase_reference=sha(ref);h.reader=sha(readFileSync(fileURLToPath(import.meta.url)));
const r=caseSummary(run,inputs,JSON.parse(ref),h,artifactId?{id:Number(artifactId),advertised_sha256:artifactSHA}:null);
writeFileSync(outSummary,JSON.stringify(r.summary,null,2)+'\n');writeFileSync(outCSV,r.csv);
