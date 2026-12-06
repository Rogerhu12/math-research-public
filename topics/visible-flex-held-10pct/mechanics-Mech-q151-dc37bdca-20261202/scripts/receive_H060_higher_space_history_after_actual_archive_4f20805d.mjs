export function receive(plan,read,hash) {
  const check=(condition,message)=>{if(!condition)throw Error(message)}
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y)
  const take=name=>{
    const binding=plan.originals[name], body=read(name)
    check(body.length===binding.bytes && hash(body)===binding.sha256,'Different source '+name)
    return JSON.parse(body)
  }
  const manifest=take('manifest'), ptr=take('pointer'), old=take('accepted_parent'), reg=take('producer_plan'), job=take('producer_job')
  const outputs=manifest.outputs
  const failed=take('failure')
  check(manifest.source_sha===plan.archive.source_commit && Number(manifest.run_id)===plan.archive.run_id &&
    manifest.case===job.name && manifest.job.script===job.script && eq(manifest.job.args,job.args) &&
    manifest.script_sha256===reg.successor_implementations[job.script] && failed.type==='TimeoutError' &&
    job.args[job.args.indexOf('--resume-sha256')+1]===plan.originals.producer_plan.sha256 &&
    old.physical_model===reg.physical_model && ptr.physical_model===reg.physical_model &&
    ptr.request_sha256===reg.physical_plan_sha256 && old.coordinates.shell===4131 &&
    old.coordinates.allowed_shell===4125 && old.h_mm===.6 && old.fixture==='fixed-free',
    'Different chronological owner, signed archive, or existing physical field')
  for(const [key,s] of Object.entries(plan.originals))
    if(s.output)check(outputs[s.output]?.bytes===s.bytes && outputs[s.output].sha256===s.sha256,'Different producer member '+key)
  const n=Object.keys(ptr.nodes).length, fields=[]
  check(n>=old.accepted.length && n<=145 && old.accepted.length===reg.accepted_count,'Different incoming chronological prefix length')
  const gradFor=(x)=>{
    const mat=ptr.same_field_material.g5t512[x], item=outputs['path_objects/'+mat]
    check(typeof mat==='string' && item?.sha256+'.npz'===mat && /^[0-9a-f]{64}$/.test(item.npy_raw_payload_sha256['gradient.npy']),'Different G5 material-gradient array')
    return item.npy_raw_payload_sha256['gradient.npy']
  }
  for(let i=0;i<n;i++){
    const tag='node_'+i, nd=ptr.nodes[i], candidate=ptr.candidates[i+'/'+nd.selected]
    const grad=gradFor(candidate.x_sha256), endpoint='path_objects/'+candidate.state
    check(candidate.index===i && candidate.completed && candidate.rule==='g5t512' && outputs[endpoint].sha256+'.npz'===candidate.state,
          'Different stationary field/state registration at '+i)
    if(i<old.accepted.length){
      const v=old.accepted[i]
      check(v.source_step_sha256+'.json'===nd.summary && outputs['source_step_'+String(i).padStart(3,'0')+'.json'].sha256===v.source_step_sha256 &&
        v.endpoint===endpoint && v.x===candidate.x_sha256 && v.d===candidate.d_sha256 && v.material_gradient===grad &&
        v.operator===candidate.operator_identity && v.selected===nd.selected,'Different previously measured point '+i)
      const physical_read=ptr.physical_field_reads[[v.operator,v.x,v.d].join('-')]||null
      fields.push({...v,independent_read_member:physical_read})
      continue
    }
    const row=take(tag),ob=row.actual
    check(row.index===i && Math.abs(row.theta_deg-5*Math.min(i,144-i))<1e-10 &&
      row.source_predecessor===fields[i-1].endpoint && row.selected_seed===nd.selected && row.stationary_on_fine_rule &&
      row.sampled_stationary_chain_from_declared_anchor && ob.source_rule===candidate.rule && row.endpoint===endpoint &&
      nd.summary===plan.originals[tag].sha256+'.json' && nd.detail===row.detailed_sha256+'.json' &&
      row.operator_identity===candidate.operator_identity && candidate.x_sha256===ob.x_sha256 && candidate.d_sha256===ob.d_sha256 &&
      ob.proper_pose && ob.constraint_residual<1e-7 && ob.projected_inf<=2e-5 && ob.finger_travel_mm.every(d=>d===0),
      'Different added chronological field '+i)
    const observed={}
    for(const k of ['finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','finger_area_mm2',
      'projected_inf','amplitude_ratio','projected_C_mm','projected_S_mm','membrane_J','bending_J','contact_J',
      'total_potential_J','min_area_ratio','quadrature_strain_extrema'])observed[k]=ob[k]
    fields.push({index:i,theta_deg:row.theta_deg,endpoint,source_predecessor:row.source_predecessor,
      x:ob.x_sha256,d:ob.d_sha256,material_gradient:grad,operator:row.operator_identity,
      source_step_sha256:plan.originals[tag].sha256,selected:nd.selected,classification:row.selected_spectrum_classification,
      independent_read_member:ptr.physical_field_reads[[row.operator_identity,ob.x_sha256,ob.d_sha256].join('-')]||null,observed})
  }
  const next=ptr.candidates[n+'/source_predecessor']
  let pending=null
  if(next){
    check(next.seed_x===fields.at(-1).x && next.seed_d===fields.at(-1).d && next.index===n &&
        next.rule==='g5t512' && outputs['path_objects/'+next.state].sha256+'.npz'===next.state,'Different chronological candidate')
    pending={index:n,theta_deg:5*Math.min(n,144-n),x:next.x_sha256,d:next.d_sha256,operator:next.operator_identity,
      source_predecessor:fields.at(-1).endpoint,completed:next.completed,
      raw_material_gradient:ptr.same_field_material.g5t512[next.x_sha256]?gradFor(next.x_sha256):null}
  }
  let matrix=null
  if(plan.originals.matrix_edge && plan.originals.material_H){
    const e=take('matrix_edge'), H=take('material_H')
    check(e.physical_model===ptr.physical_model && e.pointer_sha256===plan.originals.material_H.sha256 &&
      H.meta.owner.material_owner===ptr.physical_model && H.meta.owner.W===old.coordinates.W &&
      H.meta.owner.A===old.coordinates.A && eq(H.meta.owner.shape,[4131,4125]) &&
      H.meta.source_control===e.source_control && H.meta.linearization_x===e.linearization_x && H.matrix_sha256===e.matrix_sha256,
      'Different optional material search matrix')
    let rows=0
    for(const c of H.chunks){
      check(c.start===rows && c.count>0 && outputs['previous_material_H/'+c.file].sha256===c.file_sha256,'Different search matrix row coverage')
      rows+=c.count
    }
    check(rows===4125,'Incomplete search matrix')
    matrix={source_operator:e.source_control,linearization_x:e.linearization_x,retained_for_x:e.accepted_x,
      matrix_sha256:H.matrix_sha256,rows,chunks:H.chunks.length,
      matches_pending:!!pending && pending.x===e.accepted_x && pending.operator===e.source_control,
      linearized_at_pending:!!pending && pending.x===e.linearization_x}
  }
  return {producer:plan.archive,physical_model:ptr.physical_model,h_mm:.6,fixture:'fixed-free',coordinates:old.coordinates,
    accepted:fields,previous_count:old.accepted.length,first_return_complete:fields.length===145,
    next_unaccepted:pending,optional_material_search:matrix,
    newly_accepted_awaiting_independent_reads:fields.slice(old.accepted.length).filter(v=>!v.independent_read_member).map(v=>v.index)}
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
