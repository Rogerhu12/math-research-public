import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dirname,join} from 'node:path';
function receive(plan, read, digest) {
  const check=(ok,why)=>{if(!ok)throw Error(why);};
  const ordered=v=>Array.isArray(v)?v.map(ordered):v&&typeof v==='object'?Object.fromEntries(Object.keys(v).sort().map(k=>[k,ordered(v[k])])):v;
  const same=(a,b)=>JSON.stringify(ordered(a))===JSON.stringify(ordered(b));
  const get=([name,hash])=>{const bytes=read(name);check(digest(bytes)===hash,'Changed '+name);return JSON.parse(bytes);};
  check(unescape(encodeURIComponent(read(plan.root+'/run.json'))).length===plan.manifest.bytes,'Different manifest length');
  const run=get([plan.root+'/run.json',plan.manifest.sha256]), registration=get(plan.registration);
  check(run.run_id===String(plan.run_id)&&run.attempt==='1'&&run.solver_step==='success'&&run.case===plan.case&&run.source_sha===plan.source_commit&&run.script_sha256===plan.entry[1]&&run.job.args.includes(plan.registration[1]),'Different archive-only producer');
  check(digest(read(plan.entry[0]))===plan.entry[1],'Changed archive reader');
  const source=name=>{const sig=plan.sources[name];check(same(sig,run.outputs[name]),'Different publication member '+name);return get([plan.root+'/output/'+name,sig.sha256]);};
  const rows=source('actual_low30_spectra_readback.json');
  check(rows.length===2&&registration.cases.length===2,'Different number of original bodies');
  return rows.map((r,i)=>{
    const c=registration.cases[i], spec=get(c.original_registration), history=spec.history_point;
    const p=get(c.source_point), prior=get(c.previous_point);
    const report=source(c.label+'/low30_fixed_phase_inertia.json'), id=source(c.label+'/tangent_identity.json');
    check(r.label===c.label&&r.archive_id===c.archive_id&&r.archive_sha256===c.archive_sha256&&r.archive_bytes===c.archive_bytes&&
      r.job_id===c.job_id&&r.source_commit===c.source_commit&&r.producer===c.case&&same(r.measured_point,c.source_point)&&
      p.size===r.body&&p.h_mm===r.h_mm&&r.degree===30&&p.degree===30&&prior.degree===25&&
      p.actual_previous_parent.document_sha256===c.previous_point[1]&&same(p.actual_previous_parent.field,prior.field)&&
      p.actual_previous_parent.node_contract===prior.node_contract&&p.field.x_sha256===r.x_sha256&&
      r.x_sha256===history.x_sha256&&r.summary_sha256===plan.sources[c.label+'/low30_fixed_phase_inertia.json'].sha256&&
      r.identity_sha256===plan.sources[c.label+'/tangent_identity.json'].sha256&&
      same(report.source_members,history.members)&&same(report.field,p.field)&&same(report.control,p.control)&&
      same(report.previous_parent,p.actual_previous_parent)&&same(id.field,p.field)&&id.point_sha256===c.source_point[1]&&
      p.control.target_mm===null&&p.source_stationarity_both&&r.status==='read_both_original_source_spectra'&&
      r.full_tangent_classification===report.two_source_classification,'Different source equilibrium or archive');
    const by_rule={};
    for(const [tag,count] of [['G3',328],['G5',556]]){
      const v=r.sources[tag], f=r.actual_forces[tag], name=c.label+'/source_tangents/'+tag+'/tangent.json',t=source(name),e=t.generalized;
      check(same(f,report.G3_G5_source[tag])&&f.C_mm>0&&f.g_inf<=spec.stationarity_gate&&v.complete&&
        v.tangent_sha256===plan.sources[name].sha256&&r.full_tangent_classification===v.classification&&v.classification===t.classification&&
        id.force_sha256[tag]===p[tag+'_force'].g_payload_sha256&&t.x_sha256===p.field.x_sha256&&
        t.physical_coordinates===3009&&v.dimension===3002&&e.n===3002&&t.complete&&e.all_modes_assembled&&
        t.phase_only_interior.amplitude_is_free&&t.phase_only_interior.C_positive&&
        e.sign_gate===spec.spectral_sign_gate&&e.negative===v.negative&&e.near_zero===v.near_zero&&e.lambda_min===v.lambda_min&&
        e.lowest_eigenpair_residual===v.lowest_residual&&e.eigenvalues_sha256===v.eigenvalues_sha256&&
        v.spectrum_npz_sha256===t.completed_spectral_cache.npz_sha256&&v.source_blocks.completed===count&&
        v.source_blocks.total===count&&v.source_blocks.index_sha256===t.source_blocks.full_section.index_sha256,
        'Different complete source tangent '+r.label+' '+tag);
      by_rule[tag]={...f,...v,physical_H_sha256:t.assembly.symmetric_H_sha256};
    }
    return {body:r.body,h_mm:r.h_mm,degree:r.degree,C0_mm:r.C0_mm,field:p.field,control:p.control,
      previous:p.actual_previous_parent,original_history:history.producer,archive_id:r.archive_id,archive_sha256:r.archive_sha256,
      original_job:c.job_id,summary_sha256:r.summary_sha256,classification:r.full_tangent_classification,
      original_sign_resolution:spec.spectral_sign_gate,original_stationarity_gate:spec.stationarity_gate,by_rule};
  });
}
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const read=n=>readFileSync(join(base,n),'utf8');
const hash=s=>createHash('sha256').update(s).digest('hex');
const config=read('parameters/receive_H020_D060_verified_low30_fixed_phase_inertia_4f20805d.json');
if(hash(config)!=='bc60b248349e769b014ec1dc81c0f746f8f84e7b85bf214222bee5afbe6670d2')throw Error('Different source registration');
const p=JSON.parse(config), rows=receive(p,read,hash);
const out={run_id:p.run_id,job_id:p.job_id,publication_commit:p.publication_commit,archive:p.archive,source_readback_sha256:p.sources['actual_low30_spectra_readback.json'].sha256,scope:"Positive-amplitude states on their own original 30-degree phase-controlled branches. Each classification uses the two original complete fixed-phase tangents with free amplitude. The phase reaction is retained for assessing release of that control.",cases:rows};
writeFileSync(join(base,'results/source_receipts/H020_D060_verified_low30_fixed_phase_inertias_4f20805d.json'),JSON.stringify(out,null,2)+'\n');
