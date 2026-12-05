export function receive(plan,read,hash) {
  const need=(c,m)=>{if(!c)throw Error(m)}
  const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b)
  const obj=k=>{const v=read(k),r=plan.originals[k];need(hash(v)===r.sha256&&v.length===r.bytes,'Original changed: '+k);return JSON.parse(v)}
  const m=obj('manifest'),t=obj('terminal'),p=obj('progress'),s=obj('summary'),failure=obj('failure')
  const request=obj('physical_request'),job=obj('physical_job'),previous=obj('previous_terminal'),pm=obj('previous_manifest')
  const f=t.final, independent=t.source_axes.g3t2048.actual, previousF=previous.final, frame=p.model_contract.parent.parent
  need(Number(m.run_id)===plan.archive.run_id && m.source_sha===plan.archive.source_commit && m.case===job.name &&
    eq(m.job.args,job.args)&&m.job.script===job.script&&m.script_sha256===request.entry_sha256&&
    job.args[job.args.indexOf('--plan-sha256')+1]===plan.originals.physical_request.sha256&&
    m.solver_step==='failure'&&failure.type==='TimeoutError'&&failure.traceback.includes('for order,nt,cap in source_axes:')&&
    failure.traceback.includes('in evaluate')&&t.stage==='real source field'&&eq(Object.keys(t.source_axes),['g3t2048'])&&
    !('face' in t)&&!('field/spectrum.json' in m.outputs)&&!Object.keys(m.outputs).some(k=>k.includes('g5t4096/')),
    'Different actual stop, angular quadrature or producer')
  for(const [key,d] of Object.entries(plan.originals))if(d.output){
    const item=(key==='previous_terminal'?pm:m).outputs[d.output]
    need(item.bytes===d.bytes&&item.sha256===d.sha256,'Different registered output '+key)
  }
  need(pm.run_id===request.producer.run && plan.originals.previous_manifest.sha256===request.producer.receipt_sha256 &&
    previous.stage==='complete' && previous.endpoint_sha256===request.endpoint &&
    p.model_contract.prior_operator===previous.operator && p.model_contract.source_endpoint===request.endpoint &&
    p.model_contract.plan===plan.originals.physical_request.sha256 && 
    eq(s.owner,[p.model_contract.plan,m.script_sha256,request.endpoint]) &&
    eq(s.existing_1024_and_2048_source_traversals,[0,0]) &&
    eq(previousF,s.old_1024) && previous.source_axes.g5t2048.actual.x_sha256===s.initial_2048.x_sha256 &&
    previous.source_axes.g5t2048.actual.operator_identity===previous.operator && t.initial.operator_identity===t.operator &&
    eq({...previous.source_axes.g5t2048.actual,operator_identity:t.operator},t.initial) && eq(s.initial_2048,t.initial) && t.initial.projected_inf>2e-5 &&
    t.initial.x_sha256===previousF.x_sha256 && s.incoming_shell_gradient===previous.source_axes.g5t2048.shell_gradient.raw_sha256,
    'Changed original 1024 field or its 2048-angle derivative')
  need(t.origin.h_mm===.2 && t.origin.theta_deg===295 && t.origin.index===59 && t.origin.direction==='increasing' &&
    frame.physical===1935 && frame.allowed_shell===1929 && frame.spring_coordinates===2 && frame.patches.length===4 &&
    eq(frame.common_face,[48,512]) && t.full_allowed===1931 && f.source_rule===p.rule && p.rule==='g5t2048' &&
    eq(p.observed,f)&&f.proper_pose&&f.projected_inf<=2e-5&&f.constraint_residual<1e-7&&
    t.operator===f.operator_identity&& t.endpoint_sha256===p.state_sha256&&p.file===t.endpoint&&
    independent.source_rule==='g3t2048'&&t.source_axes.g3t2048.stationary&&independent.projected_inf<=2e-5&&
    independent.x_sha256===f.x_sha256&&independent.d_sha256===f.d_sha256&&independent.operator_identity===t.operator,
    'Different original source equilibrium or independent derivative')
  const state=m.outputs['field/'+p.file]
  need(state.sha256===p.state_sha256&&state.npy_raw_payload_sha256['x.npy']===p.x_sha256&&p.x_sha256===f.x_sha256&&
    state.npy_raw_payload_sha256['d.npy']===p.d_sha256&&p.d_sha256===f.d_sha256,'Different archived coordinates')
  for(const [name,ref] of Object.entries(t.gradient_arrays)){
    const file=m.outputs['field/'+ref.path]
    need(file.sha256===ref.npz_sha256&&file.npy_raw_payload_sha256['values.npy']===ref.raw_sha256&&
      eq(ref.shape,[({shell_gradient:1935,contact_gradient:1935,spring_gradient:2,contact_travel_gradient:2,projected_total:1931})[name]]),
      'Different actual gradient '+name)
  }
  const ref=t.source_axes.g3t2048.shell_gradient, arr=m.outputs['field/independent/g3t2048/'+ref.path]
  need(arr.sha256===ref.npz_sha256&&arr.npy_raw_payload_sha256['values.npy']===ref.raw_sha256&&eq(ref.shape,[1935])&&
    t.finger_vectors.checked&&t.finger_vectors.actual.x_sha256===f.x_sha256&&t.finger_vectors.actual.d_sha256===f.d_sha256,
    'Different stored independent derivative or fingertip forces')
  const changes={}
  for(const [key,a,b] of [...['total_potential_J','membrane_J','bending_J','contact_J','finger_J','C_over_C0','amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm']
      .map(k=>[k,previousF[k],f[k]]),...['finger_N','finger_travel_mm','finger_area_mm2'].flatMap(k=>f[k].map((v,i)=>[k+'_'+i,previousF[k][i],v]))]){
    changes[key]={source1024:a,source2048:b,absolute:Math.abs(a-b),relative_to_2048:b!==0?Math.abs((a-b)/b):null}
  }
  return {archive:plan.archive,case:m.case,origin:{h_mm:.2,control_deg:295,index:59,direction:'outgoing',fixture:'soft/free',coordinates:1935,
    shell_allowed:1929,independent_finger_travels:2,material_windows:frame.patches.length,A:frame.A,W:frame.W,H0:frame.H0},
    endpoint:t.endpoint_sha256,operator:t.operator,source2048:f,source3_by_2048:independent,contact:t.hand.fingers,fit:t.hand.fit,
    pad_resultants:t.finger_vectors.actual,previous_endpoint:request.endpoint,incoming_2048_projected_inf:t.initial.projected_inf,
    parent_source_traversals:s.existing_1024_and_2048_source_traversals,held_changes_1024_to_2048:changes,
    reference_arrays:t.gradient_arrays,independent_shell_gradient:ref,stop:{type:failure.type,stage:t.stage,
    completed_independent_rules:Object.keys(t.source_axes),retained_4096_tile_count:0,
    outstanding:['G5/4096 independent source','common 48 x 512 face grid and material peak positions','current 1931-direction stability spectrum']},
    scope:'Outgoing 295 degree representative field in the K36 space with 72 local displacement directions. The angular-source comparisons concern this same fixture and material chart.'}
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
