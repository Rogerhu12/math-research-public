import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const require = (ok, message) => { if (!ok) throw new Error(message); };
export function receive(plan,docs) {
  const {report,request,manifest,original,identity}=docs;
  const expected=plan.archive;
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  require(manifest.run_id===String(expected.run_id) && manifest.source_sha===expected.source_commit &&
    manifest.case===manifest.job.name && expected.archive_name.endsWith('-1-'+manifest.case) &&
    manifest.solver_step==='success' && manifest.source_recovery==='success' &&
    manifest.job.args.includes(plan.sources.request.sha256) && manifest.script_sha256===plan.producer_sha256 &&
    identity.request_sha256===plan.sources.request.sha256 && identity.contract===report.physical_contract,
    'Different measured source owner');
  const member=plan.sources.report.path.split('/output/')[1];
  for (const key of ['report','identity','G3','G5']) {
    const source=plan.sources[key], entry=manifest.outputs[source.path.split('/output/')[1]];
    require(entry.bytes===source.bytes && entry.sha256===source.sha256,'Different archived '+key);
  }
  require(same(report.original_M11_pair,request.measured_pair) &&
    request.measured_pair[1]===plan.sources.original.sha256 && original.measured_branch.common_M11_middle===
    request.negative_middle && report.original_common_middle===request.negative_middle &&
    report.original_M11_barrier_J===original.by_rule.G5.M11_saddle_minus_minimum.energy_J &&
    original.K===81 && original.M===11 && original.degree===30 && original.h_mm===.00365 &&
    report.degree===original.degree && report.h_mm===original.h_mm && same(report.harmonic_orders,[11,13]) &&
    same(report.physical,[5628,6600]) && same(report.fixed_section,[5620,6592]) &&
    report.new_root_pair===null && report.new_barrier_J===null &&
    same(report.natural_reference,request.original_M13_frame),'Different measured endpoints or material spaces');
  const rows={};
  for (const [tag,total] of [['G3',328],['G5',556]]) {
    const index=docs[tag], prefix=plan.sources[tag].path.split('/output/')[1].replace(/index\.json$/,'');
    const {coverage,endpoints}=report.sources[tag];
    require(index.completed===total && index.total===total && coverage.completed_blocks===total &&
      coverage.index_sha256===plan.sources[tag].sha256 && index.contract_sha256===coverage.contract_sha256,
      'Incomplete or different material work '+tag);
    for (const [key,extent] of [['area',2],['energy',2],['work',2*(972+7)]]) {
      let next=0;
      for (const part of index.members[key]) {
        require(part.start===next && part.stop>next && manifest.outputs[prefix+part.file].sha256===part.sha256,
          'Changed original source part');
        next=part.stop;
      }
      require(next===extent,'Incomplete material components');
    }
    const summary={};
    for (const role of ['minimum','saddle']) {
      const f=endpoints[role],state=f.source,old=original[role].by_rule[tag],numbers=manifest.outputs[f.member];
      require(state.order===Number(tag.slice(1)) && state.blocks===total &&
        state.state===old.state_sha256 && state.member===old.state && state.x===old.x_sha256 &&
        (tag==='G3' || state.parent===report.sources.G3.endpoints[role].source.state) &&
        f.C_mm===old.C_mm && f.expected_energy_J===old.source_observables.energy_J &&
        f.embedded_x===state.embedding.embedded_x_sha256 && state.x===state.embedding.old_x_sha256 &&
        state.embedding.new_zero_coordinates===972 && state.embedding.retained_indices_sha256===report.keep_sha256 &&
        numbers.sha256===f.sha256 && numbers.npy_raw_payload_sha256['x.npy']===f.embedded_x &&
        numbers.npy_raw_payload_sha256['physical_g.npy']===f.complete_force && f.retained_witness_indices.length===7 &&
        Number.isFinite(f.added_work_inf) && Number.isFinite(f.added_work_l2) && f.minimum_area_ratio>0,
        'Different old state, retained gradient or measured force '+role+' '+tag);
      summary[role]={C_mm:f.C_mm,previous_x:state.x,embedded_x:f.embedded_x,source_state:state.state,
        source_parent:state.parent,source_index:state.source_index,original_gradient:state.original_gradient,
        force:{member:f.member,...numbers},added_work_inf:f.added_work_inf,added_work_l2:f.added_work_l2,
        original_energy_J:f.expected_energy_J,measured_energy_J:f.measured_energy_J,
        minimum_area_ratio:f.minimum_area_ratio,retained_witness_indices:f.retained_witness_indices,
        retained_witness_error:f.retained_witness_error};
    }
    rows[tag]={coverage,source_index:plan.sources[tag],endpoints:summary};
  }
  return {degree:30,h_mm:report.h_mm,K:81,material_orders:report.harmonic_orders,physical:report.physical,
    fixed_section:report.fixed_section,M11_common_middle:report.original_common_middle,M11_barrier_J:report.original_M11_barrier_J,
    natural_frame_request:report.natural_reference,retained_indices_sha256:report.keep_sha256,
    added_indices_sha256:report.added_sha256,by_rule:rows,measured_M13_roots:null,measured_M13_barrier_J:null,
    source_archive:expected,report_member:[member,plan.sources.report.sha256],
    physical_contract:report.physical_contract,producer_request:[plan.sources.request.path,plan.sources.request.sha256],
    scope:'Two original M11 endpoints embedded at unchanged displacement in the K81/M13 material space. Four measured 6600-component gradients contain both the retained force and the work of the 972 added coordinates.'};
}
function main() {
  const [planPath,destination]=process.argv.slice(2);
  const base=process.cwd(), plan=JSON.parse(fs.readFileSync(planPath,'utf8')), docs={};
  for(const [key,item] of Object.entries(plan.sources)) {
    let raw;
    if(fs.existsSync(path.join(base,item.path))) raw=fs.readFileSync(path.join(base,item.path));
    else raw=execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
    require(raw.length===item.bytes && sha(raw)===item.sha256,'Different original document '+key);
    docs[key]=JSON.parse(raw);
  }
  fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url) main();
