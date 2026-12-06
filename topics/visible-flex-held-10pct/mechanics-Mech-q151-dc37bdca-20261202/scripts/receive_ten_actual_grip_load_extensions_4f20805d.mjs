import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {existsSync,readFileSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';

const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const digest = value => createHash('sha256').update(value).digest('hex');

export function receive(plan,raw,hash) {
  const check=(s,m)=>{if(!s) throw Error(m)};
  const document=name=>{
    const spec=plan.sources[name],text=raw[name];
    check(typeof text==='string' && text.length===spec.bytes && hash(text)===spec.sha256,'Different source '+name);
    return JSON.parse(text);
  };
  const run=document('manifest'),summary=document('summary'),baseline=document('bounds148');
  const primary=document('primary65'),input=document('numerical_request'),cases=[];
  const inputCases=new Map(input.cases.map(row=>[row.label,row]));
  const seen=new Set(),hex=/^[a-f0-9]{64}$/;
  check(run.solver_step==='success' && run.script_sha256===plan.reader_sha256 &&
    run.job.args[run.job.args.indexOf('--plan-sha256')+1]===plan.sources.numerical_request.sha256 &&
    run.outputs['ten_actual_first_return_load_extensions.json'].sha256===plan.sources.summary.sha256 &&
    baseline.accepted_case_control_pairs===148 && primary.accepted.length===14 && primary.previous_count===11 &&
    input.earlier_bounds[1]===plan.sources.bounds148.sha256 && input.latest_primary_loop[1]===plan.sources.primary65.sha256 &&
    summary.previous_accepted_case_controls===151 && summary.new_equilibria===0 &&
    summary.new_source_integrations===0 && summary.case_receipts.length===10,'Different source or starting coverage');
  let added=0;
  for(const piece of summary.case_receipts) {
    const label=piece.case,registered=inputCases.get(label);
    check(registered && !seen.has(label) && piece.member===label+'.json' &&
      run.outputs[piece.member].sha256===piece.sha256 && piece.sha256===plan.sources[label].sha256,
      'Different registered source member');
    seen.add(label);
    const actual=document(label);
    const role=[actual.thickness_mm,actual.waist,actual.lower_pole];
    const old=baseline.cases.find(row=>row.thickness_mm===role[0] && row.waist===role[1] && row.lower_pole===role[2]);
    check(JSON.stringify(role)===JSON.stringify(registered.case) && actual.physical_coordinates===639 &&
      [actual.archive_sha256,actual.pointer_sha256,actual.physical_owner].every(s=>hex.test(s)) &&
      old && old.accepted_controls===actual.previous_controls,'Different chronological role');
    const count=old.accepted_controls;
    const origin=Object.values(old.absolute_load_bounds).filter(b=>b.first_index===count-1);
    check(origin.length>0 && origin.every(a=>a.first_endpoint===actual.previous_endpoint) &&
      piece.previous_controls===count && piece.accepted_count===registered.accepted_count &&
      actual.accepted_count===piece.accepted_count && actual.accepted.length===piece.additional_controls &&
      actual.accepted.length===actual.accepted_count-count,'Different original terminal or coverage');
    let parent=actual.previous_endpoint;
    for(const [j,row] of actual.accepted.entries()) {
      const ob=row.observed;
      check(row.index===count+j && Math.abs(row.theta_deg-5*row.index)<1e-10 &&
        row.source_predecessor===parent && /^path_objects\/[0-9a-f]{64}\.npz$/.test(row.endpoint) &&
        [row.x,row.d,row.operator,row.material_gradient,row.source_step_sha256].every(s=>hex.test(s)) &&
        ob.finger_N.length===2 && [...ob.finger_N,ob.upper_drive_torque_Nm,ob.lower_drive_torque_Nm,
          ob.drive_torque_Nm].every(Number.isFinite),'Different measured parent, field, force or moment');
      parent=row.endpoint;
    }
    check(parent===actual.current_endpoint && parent===piece.terminal,'Different final field');
    added+=actual.accepted.length;
    cases.push(actual);
  }
  check(added===49 && summary.additional_accepted_case_controls===added &&
        summary.accepted_case_controls===151+added,'Different actual additional coverage');
  return {schema:'q151-measured-chronological-load-extensions-v1',producer:plan.producer,
    previous_case_control_pairs:151,additional_case_control_pairs:added,measured_case_control_pairs:151+added,
    units:{finger_N:'signed opening force per finger in N',drive_torques:'signed upper, lower, and total moments in N m'},
    new_equilibria:0,new_source_integrations:0,cases};
}

if(process.argv[1] && pathToFileURL(resolve(process.argv[1])).href===import.meta.url) {
  const [, , registration,out]=process.argv, plan=JSON.parse(readFileSync(registration,'utf8')),raw={};
  for(const [k,m] of Object.entries(plan.sources)) {
    const p=resolve(base,m.path);
    raw[k]=existsSync(p)?readFileSync(p,'utf8'):execFileSync('git',['show',m.publication+':./'+m.path],
      {cwd:base,maxBuffer:100000,encoding:'utf8'});
  }
  writeFileSync(out,JSON.stringify(receive(plan,raw,digest),null,2)+'\n');
}
