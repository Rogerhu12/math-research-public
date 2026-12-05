export function receive(plan,read,hash) {
  const equal=(x,y)=>JSON.stringify(x)===JSON.stringify(y)
  const need=(v,m)=>{if(!v)throw Error(m)}
  const source=name=>{
    const spec=plan.originals[name],s=read(name)
    need(s.length===spec.bytes&&hash(s)===spec.sha256,'Changed original '+name)
    return JSON.parse(s)
  }
  const m=source('manifest'), ptr=source('pointer'), physical=source('producer_plan'), job=source('producer_job')
  const edge=source('matrix_edge'), H=source('material_H'), failure=source('failure')
  const key=name=>m.outputs[name]
  need(m.source_sha===plan.archive.source_commit && Number(m.run_id)===plan.archive.run_id && m.job.script===job.script &&
    m.case===job.name && equal(m.job.args,job.args) && m.script_sha256===physical.successor_implementations[job.script] &&
    m.solver_step==='failure' && failure.type==='TimeoutError' &&
    job.args[job.args.indexOf('--resume-sha256')+1]===plan.originals.producer_plan.sha256 &&
    job.args[job.args.indexOf('--plan-sha256')+1]===physical.physical_plan_sha256 &&
    ptr.physical_model===physical.physical_model && ptr.request_sha256===physical.physical_plan_sha256 &&
    H.meta.owner.material_owner===ptr.physical_model && equal(H.meta.owner.shape,[4131,4125]) &&
    H.meta.owner.source_rule.order===5 && H.meta.owner.source_rule.nt===512,
    'Different H060 physical chart, original attempt or release controls')
  for(const [name,spec] of Object.entries(plan.originals)){
    if(!spec.output)continue
    need(key(spec.output)?.bytes===spec.bytes&&key(spec.output).sha256===spec.sha256,'Producer member mismatch '+name)
  }
  const incoming=source('incoming_pointer'), fields=[]
  need(incoming.physical_model===ptr.physical_model&&incoming.request_sha256===ptr.request_sha256 &&
    Object.keys(incoming.nodes).length===physical.last_completed_index+1 &&
    Object.entries(incoming.nodes).every(([i,n])=>equal(n,ptr.nodes[i])),
    'Different previously accepted field ancestry')
  const n=Object.keys(ptr.nodes).length
  for(let i=0;i<n;i++){
    const tag='node_'+i, row=source(tag), nd=ptr.nodes[String(i)], c=ptr.candidates[i+'/'+nd.selected]
    const ob=row.actual
    need(row.index===i && Math.abs(row.theta_deg-5*i)<1e-10 && nd.summary===plan.originals[tag].sha256+'.json' &&
      row.selected_seed===nd.selected && row.stationary_on_fine_rule && row.sampled_stationary_chain_from_declared_anchor &&
      c.completed && c.operator_identity===row.operator_identity && row.endpoint==='path_objects/'+c.state &&
      row.detailed_sha256+'.json'===nd.detail && c.x_sha256===ob.x_sha256 && c.d_sha256===ob.d_sha256 &&
      (!i||row.source_predecessor===fields[i-1].endpoint) && ob.source_rule===c.rule && c.rule==='g5t512' &&
      ob.proper_pose && ob.constraint_residual<1e-7 && ob.projected_inf<=2e-5 && ob.finger_travel_mm.every(v=>v===0),
      'Different actual stationary held node '+i)
    const z=key('path_objects/'+c.state),mat=ptr.same_field_material.g5t512[ob.x_sha256], g=key('path_objects/'+mat)
    need(z.sha256+'.npz'===c.state && g.sha256+'.npz'===mat && typeof g.npy_raw_payload_sha256['gradient.npy']==='string',
      'Different original coefficient or material payload')
    const obs={finger_N:ob.finger_N,upper_drive_torque_Nm:ob.upper_drive_torque_Nm,lower_drive_torque_Nm:ob.lower_drive_torque_Nm,
      drive_torque_Nm:ob.drive_torque_Nm,finger_area_mm2:ob.finger_area_mm2,projected_inf:ob.projected_inf,
      amplitude_ratio:ob.amplitude_ratio,projected_C_mm:ob.projected_C_mm,projected_S_mm:ob.projected_S_mm,
      membrane_J:ob.membrane_J,bending_J:ob.bending_J,contact_J:ob.contact_J,total_potential_J:ob.total_potential_J,
      min_area_ratio:ob.min_area_ratio,quadrature_strain_extrema:ob.quadrature_strain_extrema}
    const physicalRead=ptr.physical_field_reads[[row.operator_identity,ob.x_sha256,ob.d_sha256].join('-')]
    fields.push({index:i,theta_deg:row.theta_deg,endpoint:row.endpoint,source_predecessor:row.source_predecessor,
      x:ob.x_sha256,d:ob.d_sha256,material_gradient:g.npy_raw_payload_sha256['gradient.npy'],operator:row.operator_identity,
      source_step_sha256:plan.originals[tag].sha256,selected:nd.selected,classification:row.selected_spectrum_classification,
      independent_read_member:physicalRead||null,observed:obs})
  }
  const c=ptr.candidates[n+'/source_predecessor'], mat=ptr.same_field_material.g5t512[c.x_sha256]
  need(n===14 && c.index===14 && !c.completed && c.seed_x===fields[n-1].x && c.seed_d===fields[n-1].d &&
    edge.accepted_x===c.x_sha256 && edge.source_control===c.operator_identity && edge.pointer_sha256===plan.originals.material_H.sha256 &&
    edge.matrix_sha256===H.matrix_sha256 && edge.linearization_x===H.meta.linearization_x && edge.linearization_x!==c.x_sha256 &&
    H.meta.source_control===edge.source_control && Math.abs(H.meta.source_theta*180/Math.PI-70)<1e-10,'Different last iterate or prior linearization')
  let rows=0
  for(const b of H.chunks){
    need(b.start===rows && b.count>0 && key('previous_material_H/'+b.file).sha256===b.file_sha256,'Different search matrix block')
    rows+=b.count
  }
  need(rows===4125 && key('path_objects/'+mat).sha256+'.npz'===mat,'Incomplete stored search matrix or current material')
  return {producer:plan.archive,physical_model:ptr.physical_model,h_mm:.6,fixture:'fixed-free',
    coordinates:{shell:4131,allowed_shell:4125,equatorial_finger_travel:0,polar_gauge_rows:6,
      A:H.meta.owner.A,W:H.meta.owner.W,material_rule:'g5t512'},accepted:fields,
    first_return_complete:false,previous_count:Object.keys(incoming.nodes).length,
    next_unaccepted:{index:n,theta_deg:70,source_predecessor:fields[n-1].endpoint,x:c.x_sha256,d:c.d_sha256,
      raw_material_gradient:key('path_objects/'+mat).npy_raw_payload_sha256['gradient.npy'],advance_stage:failure.type,
      actual_matrix_linearization:H.meta.linearization_x,matrix:H.matrix_sha256,matrix_chunks:H.chunks.length,
      matrix_rows:rows,source_control:H.meta.source_control,current_G5_tangent_complete:false},
    newly_accepted_awaiting_independent_reads:fields.slice(Object.keys(incoming.nodes).length).filter(r=>r.independent_read_member===null).map(r=>r.index)}
}

import {createHash} from 'node:crypto'
import {existsSync,readFileSync,writeFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {dirname,resolve} from 'node:path'
import {fileURLToPath} from 'node:url'
const base=resolve(dirname(fileURLToPath(import.meta.url)),'..')
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const [request,output]=process.argv.slice(2)
  const p=JSON.parse(readFileSync(resolve(base,request),'utf8'))
  const original=k=>{
    const s=p.originals[k],f=resolve(base,s.path)
    if(existsSync(f))return readFileSync(f,'utf8')
    return execFileSync('git',['show',s.publication+':./'+s.path],{cwd:base,encoding:'utf8',maxBuffer:100000})
  }
  const result=receive(p,original,s=>createHash('sha256').update(s).digest('hex'))
  writeFileSync(resolve(base,output),JSON.stringify(result,null,2)+'\n')
}
