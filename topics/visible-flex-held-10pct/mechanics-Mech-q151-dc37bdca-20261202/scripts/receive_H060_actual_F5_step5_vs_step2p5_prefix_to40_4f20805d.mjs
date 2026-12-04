import fs from 'node:fs'
import path from 'node:path'
import crypto from 'node:crypto'
import {fileURLToPath} from 'node:url'
import {isDeepStrictEqual as equal} from 'node:util'

// Receive existing physical fields only. No shell solve or interpolated point.
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..')
const [registration,output,csvOutput]=process.argv.slice(2)
if(!registration||!output||!csvOutput)throw Error('Expected registration, JSON output and CSV output')
const reg=JSON.parse(fs.readFileSync(registration,'utf8'))
const hash=b=>crypto.createHash('sha256').update(b).digest('hex')
const check=(ok,message)=>{if(!ok)throw Error(message)}
const signed=(relative,sha)=>{
  const bytes=fs.readFileSync(path.resolve(base,relative))
  check(hash(bytes)===sha,'Different signed source '+relative)
  return JSON.parse(bytes.toString('utf8'))
}
const metrics=['C_mm','total_J','membrane_J','bending_J','torque_Nm',
  'membrane_peak_abs','exterior_peak_abs','interior_peak_abs','maximum_surface_abs']
const names={membrane_peak_abs:'quadrature_mid_abs',exterior_peak_abs:'quadrature_exterior_abs',
  interior_peak_abs:'quadrature_interior_abs'}
const relative=(coarse,fine)=>fine===0?(coarse===0?0:null):Math.abs(coarse-fine)/Math.abs(fine)
const compact=r=>({index:r.index,degree:r.degree,leg:r.leg,document:r.document,
  document_sha256:r.document_sha256,node_contract:r.node_contract,field:r.field,
  source_stationarity_both:r.source_stationarity_both,
  ...Object.fromEntries(metrics.map(k=>[k,r[k]]))})
function receive(spec) {
  const run=signed(spec.receipt_path,spec.receipt_sha256)
  check(run.run_id===String(spec.run)&&run.attempt==='1'&&run.case===spec.case&&
    run.source_sha===spec.source_sha&&run.script_sha256===spec.execution_entry_sha256,
    'Different measured history producer')
  const folder=path.dirname(spec.receipt_path)
  const member=name=>{
    check(run.outputs[name],'Missing original member '+name)
    return signed(path.join(folder,'output',name),run.outputs[name].sha256)
  }
  const summary=member('path_summary.json'),identity=member('history_identity.json'),driver=member('cache_driver.json')
  const plan=signed(spec.physical_plan,spec.physical_plan_sha256)
  check(run.outputs['path_summary.json'].sha256===spec.summary_sha256&&
    identity.contract===spec.physical_contract&&summary.contract===identity.contract&&
    identity.parameter_sha256===spec.physical_plan_sha256&&identity.entry_sha256===reg.physical_entry_sha256&&
    driver.underlying_entry.sha256===reg.physical_entry_sha256&&
    driver.underlying_parameter.sha256===spec.physical_plan_sha256&&
    driver.execution_entry_sha256===spec.execution_entry_sha256&&
    driver.original_physical_program_source_bytes_unmodified===true&&
    driver.physical_corrector_or_control_methods_replaced===false&&driver.physical_acceptance_gates_changed===false&&
    plan.h_mm===.6&&plan.size==='H150'&&plan.phase_step_degrees===spec.step_degrees&&
    plan.stationarity_gate===2e-5&&plan.fixed_material_dictionary==='canonical_F5'&&
    plan.pointwise_displacement_constraints===false&&equal(identity.expected_degrees,plan.degrees)&&
    equal(summary.expected_degrees,plan.degrees)&&equal(identity.natural_reference_producer,plan.first_point),
    'Different complete physical history identity')
  const rows=summary.actual_rows
  check(rows.length===spec.completed_points&&summary.completed_points===rows.length&&
    summary.full_control_history_complete===false&&summary.no_uncomputed_tail_reused===true,
    'Different returned prefix extent')
  const proofs=[]
  for(let index=0;index<rows.length;index++) {
    const row=rows[index]
    check(row.index===index&&row.degree===plan.degrees[index]&&row.leg==='out'&&
      row.source_stationarity_both===true&&metrics.every(k=>Number.isFinite(row[k])),
      'A returned row is not a qualified actual outgoing field')
    if(index===0) {
      check(row.degree===0&&row.node_contract==='analytic_X_equals_A'&&row.document===null&&
        row.field.analytic_undeformed_A===true&&row.C_mm>0&&
        metrics.filter(k=>k!=='C_mm').every(k=>row[k]===0),'Different natural initial state')
      continue
    }
    const point=member(row.document),previous=rows[index-1]
    check(run.outputs[row.document].sha256===row.document_sha256&&point.node_contract===row.node_contract&&
      point.degree===row.degree&&point.size==='H150'&&point.h_mm===.6&&point.n_coeff===3009&&
      equal(point.field,row.field)&&point.source_stationarity_both===true&&
      point.control.degree===row.degree&&point.control.target_mm===null&&
      point.G3_status==='G3_assessed','Different actual point or phase control')
    if(spec.step_degrees===5&&index===1) {
      check(row.document_sha256===plan.first_point.document_sha256&&equal(row.field,plan.first_point.field)&&
        point.contract===plan.first_point.contract&&
        point.actual_previous_parent.kind==='natural_A_to_direct_material_F5'&&
        point.actual_previous_parent.natural_A_x_sha256===previous.field.x_sha256&&
        point.actual_previous_parent.actual_natural_A_ancestry_preserved===true,
        'Different accepted first five-degree parent')
    } else {
      const parent=point.actual_previous_parent
      check(point.contract===identity.contract&&point.index===index&&parent.index===previous.index&&
        parent.degree===previous.degree&&equal(parent.field,previous.field)&&
        parent.node_contract===previous.node_contract&&parent.document_sha256===previous.document_sha256,
        'A point does not follow its own actual previous parent')
    }
    const field=run.outputs[row.field.member]
    check(field.sha256===row.field.npz_sha256&&field.npy_raw_payload_sha256['x.npy']===row.field.x_sha256,
      'Different actual field manifest')
    let forceManifest=run,forceManifestPath=spec.receipt_path
    if(spec.step_degrees===5&&index===1) {
      // The accepted first point's force arrays stay with their actual producer;
      // the later history copied its point document and state, not those arrays.
      const [runId,attempt,caseName]=plan.first_point.producer.split('/')
      forceManifestPath='results/runs/'+runId+'/extension-'+attempt+'-'+caseName+'/run.json'
      forceManifest=signed(forceManifestPath,plan.first_point.manifest_sha256)
      check(forceManifest.run_id===runId&&forceManifest.attempt===attempt&&forceManifest.case===caseName&&
        forceManifest.source_sha===plan.first_point.source_commit&&
        forceManifest.script_sha256===plan.first_point.entry_sha256,
        'Different actual producer of the accepted first-point forces')
    }
    for(const rule of ['G3','G5']) {
      const observed=point[rule],force=point[rule+'_force'],stored=forceManifest.outputs[force.member]
      check(observed.stationarity_gate===2e-5&&observed.stationarity_pass===true&&
        observed.projected_inf<=2e-5&&observed.constraint_pose_pass===true&&
        force.x_sha256===row.field.x_sha256&&force.contract===row.node_contract&&
        stored&&stored.sha256===force.npz_sha256&&stored.npy_raw_payload_sha256['g.npy']===force.g_payload_sha256,
        'A source equilibrium or actual force does not match its field')
      check(Math.abs(observed.total_J-observed.membrane_J-observed.bending_J)<1e-14,
        'Different membrane and bending accounting')
    }
    check(point.source_quadrature.energy_force_amplitude_2pct===true&&
      point.source_quadrature.membrane_and_cross_surface_peak_2pct===true&&
      Object.values(point.source_quadrature.each_physical_face_2pct).every(v=>v===true),
      'The original source-quadrature gate did not pass')
    for(const key of metrics)check(row[key]===point.G5[names[key]??key],
      'Summary value differs from the actual G5 observation '+key)
    proofs.push({index,point_sha256:row.document_sha256,actual_previous_parent:point.actual_previous_parent,
      force_manifest_path:forceManifestPath,
      G3_projected_inf:point.G3.projected_inf,G5_projected_inf:point.G5.projected_inf,
      G3_force:point.G3_force,G5_force:point.G5_force})
  }
  const stop=summary.stop
  check(stop.index===rows.length,'Different first uncompleted control')
  const progressName='points/cycle_'+String(stop.index).padStart(3,'0')+'/progress.json'
  const progress=member(progressName)
  check(progress.actual_previous_parent.index===rows.at(-1).index&&
    equal(progress.actual_previous_parent.field,rows.at(-1).field)&&
    progress.actual_previous_parent.node_contract===rows.at(-1).node_contract,
    'The unresolved point does not retain its own actual qualified parent')
  let work=0
  for(let i=1;i<rows.length;i++)work+=(rows[i].degree-rows[i-1].degree)*Math.PI/180*
    (rows[i-1].torque_Nm+rows[i].torque_Nm)/2
  const energy=rows.at(-1).total_J-rows[0].total_J
  return {spec,identity,plan,rows,proofs,stop:{...stop,progress_document:progressName,
    progress_sha256:run.outputs[progressName].sha256,degree:plan.degrees[stop.index]},
    prefix_work:{from_deg:0,to_deg:rows.at(-1).degree,method:'signed trapezoidal torque integral in radians',
      work_J:work,energy_increment_J:energy,work_minus_energy_J:work-energy,
      relative_work_energy_difference:relative(work,energy),closed_cycle:false}}
}
const coarse=receive(reg.sources.step5),fine=receive(reg.sources.step2p5)
const removeStep=p=>Object.fromEntries(Object.entries(p).filter(([k])=>!['degrees','phase_step_degrees'].includes(k)))
check(equal(removeStep(coarse.plan),removeStep(fine.plan))&&
  equal(coarse.rows[0].field,fine.rows[0].field),'Histories differ by more than phase step')
const comparisons=[]
for(const c of coarse.rows.filter(r=>r.degree>0)) {
  const f=fine.rows.find(r=>r.degree===c.degree&&r.leg===c.leg)
  check(f,'No actual fine field at a shared control')
  check(c.field.x_sha256!==f.field.x_sha256,'Distinct phase histories reused one physical field')
  for(const metric of metrics) {
    const rel=relative(c[metric],f[metric])
    comparisons.push({degree:c.degree,metric,coarse_value:c[metric],fine_value:f[metric],
      absolute_difference:Math.abs(c[metric]-f[metric]),relative_to_abs_fine:rel,
      passes_2pct:rel!==null&&rel<=.02,coarse_index:c.index,fine_index:f.index,
      coarse_point_sha256:c.document_sha256,fine_point_sha256:f.document_sha256,
      coarse_x_sha256:c.field.x_sha256,fine_x_sha256:f.field.x_sha256})
  }
}
check(comparisons.length===72,'Different actual shared prefix')
const maximum=comparisons.reduce((a,b)=>a.relative_to_abs_fine>=b.relative_to_abs_fine?a:b)
const result={schema:'q151-actual-H060-F5-step5-step2p5-shared-prefix-v1',
  receiver_sha256:hash(fs.readFileSync(fileURLToPath(import.meta.url))),registration_sha256:hash(fs.readFileSync(registration)),
  sources:reg.sources,physical_entry_sha256:reg.physical_entry_sha256,
  original_stationarity_gate:2e-5,original_adjacent_relative_gate:.02,
  fine_denominator_used:true,source_quad_gates_pass_for_all_received_points:true,
  source_equilibrium_points_including_natural_A:{step5:coarse.rows.length,step2p5:fine.rows.length},
  actual_rows:{step5:coarse.rows.map(compact),step2p5:fine.rows.map(compact)},
  original_parent_and_force_proofs:{step5:coarse.proofs,step2p5:fine.proofs},
  comparisons,comparison_count:comparisons.length,maximum_relative_difference:maximum,
  shared_loaded_prefix_phase_step_2pct_pass:comparisons.every(v=>v.passes_2pct),
  prefix_work:{step5:coarse.prefix_work,step2p5:fine.prefix_work,
    relative_step_difference:relative(coarse.prefix_work.work_J,fine.prefix_work.work_J),
    passes_original_adjacent_2pct:relative(coarse.prefix_work.work_J,fine.prefix_work.work_J)<=.02},
  first_unresolved_controls:{step5:coarse.stop,step2p5:fine.stop},
  complete_control_history:false,complete_outgoing_branch:false,return_branch_computed:false,
  full_spatial_convergence:false,full_deformed_stability_classification:false,
  hysteresis_established:false,new_equilibria_or_interpolated_states:0,
  scope:'Only actual shared outgoing controls 5 through 40 degrees in the same canonical F5 material space are compared. The independent 2.5-degree history also has its actual intermediate points. These finite-precision source and phase-step checks do not establish spatial convergence, a complete cycle, a jump, a continuum result, or hysteresis. Prefix torque work is an open-path quadrature check.'}
fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n')
const columns=['degree','metric','coarse_value','fine_value','absolute_difference','relative_to_abs_fine',
  'passes_2pct','coarse_index','fine_index','coarse_point_sha256','fine_point_sha256','coarse_x_sha256','fine_x_sha256']
fs.writeFileSync(csvOutput,[columns.join(','),...comparisons.map(r=>columns.map(k=>r[k]??'').join(','))].join('\n')+'\n')
process.stdout.write(JSON.stringify({comparison_count:comparisons.length,all_pass:result.shared_loaded_prefix_phase_step_2pct_pass,
  maximum_relative_difference:maximum,prefix_work:result.prefix_work})+'\n')
