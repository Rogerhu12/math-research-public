import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
function receive(p,d) {
  const verify=(ok,reason)=>{if(!ok) throw Error(reason);};
  const m=d.measured, plan=d.registration, well=d.well;
  const source=d.run.outputs[p.sources.measured.path.split('/').at(-1)];
  verify(d.run.solver_step==='success' && Number(d.run.run_id)===p.readback.run &&
    source.bytes===p.sources.measured.bytes && source.sha256===p.sources.measured.sha256 &&
    d.run.job.args.includes(p.sources.registration.sha256) && plan.measured_well[1]===p.sources.well.sha256 &&
    ['run_id','job_id','archive_id','archive_sha256','archive_bytes','source_commit'].every(k=>m[k]===plan[k]),
    'Different original branch or source');
  verify(m.degree===60 && m.h_mm===well.h_mm && m.h_mm===plan.h_mm && m.status==='tracing' &&
    m.endpoint===null && m.paired_barrier===null && m.physical_dimension===well.physical_coordinates &&
    m.fixed_section_dimension===well.fixed_C_S_dimension && m.original_affine_chord===well.preserved_chord_coordinate &&
    m.common_middle_state===well.common_middle_state && m.common_middle_x===well.common_middle_x &&
    m.independent_extra_chord_resolved===false, 'Different wall, space or root status');
  let parent=m.initial_negative_flank;
  const steps=m.steps.map((row,i)=>{
    verify(row.accepted && row.parent===parent && row.index===i+1 && row.oriented_increment>0 &&
      row.correction_to_predictor<=1, 'Unconnected measured section');
    const states={};
    for(const [tag,n] of [['G3',328],['G5',556]]){
      const source=row.sources[tag];
      const prefix=source.state.split('/states/')[0]+'/';
      const g=m.source_cursors[prefix+'progress.json'];
      const b=m.source_cursors[prefix+'states/blocks/full_section/index.json'];
      verify(g.status==='solved' && g.C_mm===row.C_mm && g.h_mm===m.h_mm && g.checkpoint_sha256===source.state_sha256 &&
        g.x_sha256===source.x_sha256 && b.sha256===source.source_index_sha256 && b.completed===n && b.total===n &&
        source.completed_blocks===n, 'Different section field or incomplete source');
      states[tag]={state:g.checkpoint_sha256,x:g.x_sha256,blocks:b.completed,index:b.sha256};
    }
    parent=states.G5.state;
    return {C_mm:row.C_mm,reaction_interval_N:row.reaction_N,parent:row.parent,source_states:states,
      predictor_correction_ratio:row.correction_to_predictor,oriented_increment:row.oriented_increment};
  });
  const bounds=m.measured_force_bracket_mm;
  const positive=steps.find(s=>s.C_mm===bounds[0]),negative=steps.find(s=>s.C_mm===bounds[1]);
  verify(steps.length===4 && positive.reaction_interval_N[0]>0 && negative.reaction_interval_N[1]<0,
    'Missing measured force signs');
  const prefix='points/section-005/',cursor={};
  for(const [tag,total] of [['G3',328],['G5',556]]){
    const g=m.source_cursors[prefix+tag+'/progress.json'];
    const b=m.source_cursors[prefix+tag+'/states/blocks/full_section/index.json'];
    verify(b.total===total && b.completed===(tag==='G3'?328:124) && g.h_mm===m.h_mm &&
      g.status===(tag==='G3'?'solved':'assembling_source_section'), 'Different fifth source progress');
    cursor[tag]={state:g.checkpoint_sha256,x:g.x_sha256,C_mm:g.C_mm,status:g.status,blocks:b.completed,
      total_blocks:total,index:b.sha256,progress_sha256:g.sha256};
  }
  verify(cursor.G3.x===cursor.G5.x && cursor.G3.C_mm===cursor.G5.C_mm && bounds[0]<cursor.G5.C_mm &&
    cursor.G5.C_mm<bounds[1],'Different partial field or target');
  return {degree:m.degree,h_mm:m.h_mm,physical_coordinates:m.physical_dimension,
    fixed_C_S_dimension:m.fixed_section_dimension,preserved_affine_chord:m.original_affine_chord,
    common_middle:m.common_middle_state,initial_saddle_side_state:m.initial_negative_flank,
    sections:steps,opposite_sign_C_bracket_mm:bounds,partial_fifth_section:cursor,
    remaining_G5_blocks:cursor.G5.total_blocks-cursor.G5.blocks,measured_saddle:null,measured_barrier_J:null,
    critical_thickness_mm:null,source_archive:{id:m.archive_id,bytes:m.archive_bytes,sha256:m.archive_sha256,
      role_table_sha256:m.source_root_sha256,physical_contract:m.original_source_contract},readback:p.readback,
    scope:'Four connected fixed-C,S fields on the measured affine wall establish opposite signs. The fifth section has a partial fine-source tangent.'};
}
const base=process.argv[2]||'.';
const p=JSON.parse(fs.readFileSync(path.join(base,'parameters/a60_actual_four_connected_saddle_sections_and_fifth_G5_cursor_4f20805d.json'),'utf8'));
const d=Object.fromEntries(Object.entries(p.sources).map(([key,s])=>{
  const raw=fs.readFileSync(path.join(base,s.path));
  if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error('Changed '+s.path);
  return [key,JSON.parse(raw)];
}));
process.stdout.write(JSON.stringify(receive(p,d),null,2)+'\n');
