// Run with node, passing the task directory, source registration JSON and destination JSON.
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {join,dirname} from 'node:path';

function summarize(reg,run,s,p,sp) {
  const check=(ok,why)=>{if(!ok)throw Error(why)};
  const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  check(run.run_id===reg.run && run.source_sha===reg.source_sha && run.case===reg.case &&
        run.script_sha256===reg.producer_sha256 && run.solver_step==='success','Different actual producing job');
  for (const [k,h] of [['ritz_summary.json',reg.summary_sha256],['progress.json',reg.progress_sha256],
                     [reg.spectrum_name,reg.spectrum_sha256],[reg.detail_name,reg.detailed_sha256],
                     [reg.endpoint,reg.endpoint_sha256]]) {
    check(run.outputs[k].sha256===h,'Changed registered member '+k);
  }
  const v=sp.spectrum;
  check(s.stage==='complete' && s.endpoint===reg.endpoint && p.state_sha256===reg.endpoint_sha256 &&
        s.detailed_sha256===reg.detailed_sha256 && p.x_sha256===s.final.x_sha256 && p.x_sha256===reg.x_sha256 &&
        p.d_sha256===s.final.d_sha256 && p.d_sha256===reg.d_sha256 && eq(s.final,p.observed) &&
        eq(p.origin,s.parent) && s.parent.index===59 && s.parent.direction==='increasing' &&
        Math.abs(s.parent.theta_deg-295)<1e-12 && eq([s.old_K,s.target_K,s.fixed_M,s.retained_enrichment],[20,24,8,27]) &&
        eq(s.face_comparison_grid,[48,512]) && eq(s.spectrum_head,reg.spectrum_head) &&
        Object.entries(s.spectrum_head).every(([k,x])=>v[k]===x) && v.dimension===1247 &&
        v.sorted_eigenvalues.length===v.dimension && v.active_side_lowest===v.sorted_eigenvalues[0] &&
        v.sorted_eigenvalues.every((x,i,a)=>Number.isFinite(x) && (!i || a[i-1]<=x)), 'Changed terminal state or spectrum');
  return {
    registered_source:reg,actual:s.final,old_allowed:s.old_full_allowed,current_allowed:s.fine_full_allowed,
    retained_phase_columns:s.retained_enrichment,spectrum:s.spectrum_head,parent:s.parent,face_grid:s.face_comparison_grid,
    radial_space:s.quantities_adjacent,hand_radial_space:s.hand_adjacent,global_face_radial_space:s.face_adjacent,
    same_field_face_sampling:s.face_sampling,independent_sources:s.source_axes,fingers:s.current_hand.fingers,
    family_fit:s.current_hand.fit,locations:s.current_material_locations,timing_s:s.timing_s,
    scope:'One outgoing state with two independent springs, the same 27 material fields and the same 96 by 3072 fingertip rule. Face comparisons use the separate common 48 by 512 rule.'
  };
}

const [task,registration,out]=process.argv.slice(2);
if (!task || !registration || !out) throw Error('Expected task directory, registration JSON and destination JSON');
const reg=JSON.parse(readFileSync(registration,'utf8'));
const read=(p,expected)=>{
  const buf=readFileSync(p);
  if(createHash('sha256').update(buf).digest('hex')!==expected) throw Error('Different source bytes '+p);
  return JSON.parse(buf);
};
const official=join(task,reg.receipt_path);
const run=read(official,reg.receipt_sha256);
const member=(name,h)=>read(join(dirname(official),'output',name),h);
const result=summarize(reg,run,member('ritz_summary.json',reg.summary_sha256),member('progress.json',reg.progress_sha256),member(reg.spectrum_name,reg.spectrum_sha256));
mkdirSync(dirname(out),{recursive:true});
writeFileSync(out,JSON.stringify(result,null,2)+'\n');
