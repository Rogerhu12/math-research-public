import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan,inputs) {
  const need=(v,why)=>{if(!v)throw new Error(why);};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const hash=v=>typeof v==='string'&&/^[a-f0-9]{64}$/.test(v);
  const index=inputs.index,summary=inputs.summary,m=inputs.manifest;
  need(String(m.run_id)===String(plan.run_id)&&m.case===plan.case&&m.source_sha===plan.reader_commit&&
    m.script_sha256===plan.reader_sha256&&m.source_recovery==='success'&&m.solver_step==='success','Different original signed readback');
  for(const [key,ref] of Object.entries(plan.sources)){
    if(key==='manifest')continue;
    const name=ref.path.split('/').at(-1),member=m.outputs[name];
    need(member&&member.bytes===ref.bytes&&member.sha256===ref.sha256,'Different original output '+name);
  }
  need(summary.h_mm===.1&&summary.degree===60&&summary.original_control_count===25&&
    same(index.selected_controls,plan.selected)&&same(summary.correction_order,plan.selected)&&
    same(index.remaining_controls,plan.selected)&&index.recovered_stationary_controls.length===0&&
    index.new_equilibria===0&&index.new_source_integrations===0&&index.contract===summary.contract,
    'Different shell, source stage or controls');
  need(index.original_summary.sha256===plan.sources.summary.sha256&&index.original_csv.sha256===plan.sources.csv.sha256&&
    index.sources.G3.completed===328&&index.sources.G3.total===328&&index.sources.G5.completed===556&&index.sources.G5.total===556,
    'Incomplete initial source or different original table');
  const midpoint=index.reused_midpoint_result;
  need(same(summary.results['12'],midpoint)&&midpoint.reused&&midpoint.stationary&&midpoint.iterations===0&&
    same(midpoint.spaces,[3009,3045])&&same(midpoint.file,index.reused_midpoint),'Different reused midpoint');
  const lines=inputs.csv.trimEnd().split(/\r?\n/);
  need(lines.length===2,'Unexpected new stationary rows in the source CSV');
  const headers=lines[0].split(','),values=lines[1].split(','),table=Object.fromEntries(headers.map((v,i)=>[v,values[i]]));
  need(values.length===headers.length&&table.i==='12'&&table.field_sha256===midpoint.x,'Different midpoint CSV identity');
  for(const [quantity,value] of Object.entries(midpoint.G5)){
    need(Number(table[quantity])===value&&table[quantity+'_spatial_2pct']===(midpoint.spatial_G5[quantity][2]?'True':'False')&&
      table[quantity+'_source_2pct']===(midpoint.quadrature[quantity][2]?'True':'False'),'Different original midpoint '+quantity);
  }
  const controls=[];
  for(const i of plan.selected){
    const doc=inputs['i'+i],state=doc.state,ref=plan.sources['i'+i],stamp=index.control_files[String(i)];
    need(doc.control===i&&stamp.qualified===false&&state.qualified===false&&stamp.original_x===state.original_x&&
      stamp.sha256===ref.sha256&&stamp.bytes===ref.bytes&&ref.path.endsWith('/'+stamp.path)&&hash(state.contract),
      'Changed fixed control '+i);
    const observations={};
    for(const tag of ['G3','G5']){
      const g=doc[tag+'_initial_source'],proj=doc.initial_projections[tag];
      need(g.original_x===state.original_x&&hash(g.old_g)&&hash(g.full_g)&&
        same(g.original_source_document,state.actual_original_source)&&g.measured_same_field_energy_J.length===2&&
        g.measured_same_field_energy_J.every(Number.isFinite)&&!proj.qualified&&Number.isFinite(proj.projected_inf),
        'Changed original source identity or initial measured work at '+i+' '+tag);
      observations[tag]={gradient_2985_sha256:g.old_g,gradient_3045_sha256:g.full_g,
        original_gradient_reused:g.retained_complete_original,original_field_membrane_bending_J:g.measured_same_field_energy_J,
        initial_projected_inf:proj.projected_inf,initial_projected_l2:proj.projected_l2};
    }
    const current=state.current;
    if(current)need(current.source==='G3'&&Number.isInteger(current.iteration)&&current.iteration>0&&
      hash(current.x)&&hash(current.g)&&hash(current.member.sha256)&&Number.isFinite(current.energy_J),
      'Different saved corrector state at '+i);
    controls.push({index:i,original_coefficient_sha256:state.original_x,predecessor_original_coefficient_sha256:state.original_predecessor_x,
      source_document:state.actual_original_source,contract:state.contract,initial_sources:observations,
      saved_corrector:current,stationary_on_both_sources:state.qualified,field_source:ref.path});
  }
  return {schema:plan.schema,body:summary.body,h_mm:summary.h_mm,angle_deg:summary.degree,
    original_control_count:summary.original_control_count,selected_controls:plan.selected,
    new_stationary_controls:index.recovered_stationary_controls,source_blocks:index.sources,controls,
    reused_midpoint:{index:12,...midpoint},original_stops:index.original_stops,per_control_stops:index.summary_stops,
    original_physical_archive:index.archive,readback_artifact:plan.readback_artifact,
    continuation_established_on_refined_controls:summary.refined_path_continuation_between_distinct_C_established,
    new_equilibria:0,new_source_integrations:0};
}

const [base='.']=process.argv.slice(2);
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H010_fixed60_six_measured_material_inputs_and_saved_corrector_fields_4f20805d.json'),'utf8'));
const inputs={};
for(const [key,s] of Object.entries(plan.sources)){
  const b=fs.readFileSync(path.join(base,s.path));
  if(b.length!==s.bytes||createHash('sha256').update(b).digest('hex')!==s.sha256)throw Error('Changed original source '+s.path);
  inputs[key]=key==='csv'?b.toString('utf8'):JSON.parse(b);
}
process.stdout.write(JSON.stringify(receive(plan,inputs),null,2)+'\n');
