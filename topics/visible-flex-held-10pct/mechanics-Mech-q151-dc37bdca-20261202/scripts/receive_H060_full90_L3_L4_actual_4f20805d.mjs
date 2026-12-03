import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';

function receive(files,hash) {
  const inputs=[{"key":"run","path":"results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/run.json","bytes":4183,"sha256":"8ea3788882ac8a2b8245f3346dd228fbc93c33bb4a6f15ff3dd361cab7c43056"},{"key":"result","path":"results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/full90_peak_band_L4_result.json","bytes":19820,"sha256":"06de816f697d2ceca6fff288b711a2b92cbd66c69a66ecf3321e321827640b5c"},{"key":"pair","path":"results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/full90_L3_L4_peak_pair.json","bytes":5473,"sha256":"351f4ee4796fe2cd3bafa7ba581e3855c3f5352f771dca50bd1d919eb2c3546d"},{"key":"progress","path":"results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/L4_progress.json","bytes":24049,"sha256":"d53313b638c5f62ad81e14a6caa577fd32a48a11f18d7525664c33e764b3f75e"},{"key":"figure","path":"results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/fold_figure/fold_figure_receipt.json","bytes":733,"sha256":"3f62a7f07063610a59329ba5962dd3870df87745e4af45755193e2449ae5aaf8"}];
  const need=(ok,msg)=>{if(!ok)throw Error(msg);};
  const parse=key=>{
    const entry=inputs.find(v=>v.key===key),content=files[key];
    need(typeof content==='string' && hash(content)===entry.sha256,'Different signed input '+key);
    return JSON.parse(content);
  };
  const run=parse('run'),r=parse('result'),p=parse('pair'),state=parse('progress'),figure=parse('figure');
  for(const v of inputs.filter(v=>v.key!=='run')){
    const member=v.path.slice(v.path.indexOf('/output/')+8);
    need(run.outputs[member]?.sha256===v.sha256 && run.outputs[member]?.bytes===v.bytes,'Official member differs '+member);
  }
  need(run.run_id==='47114020726' && run.attempt==='1' &&
    run.source_sha==='901854f041e1de98959391078257000ba3806681' &&
    run.script_sha256==='dd72c0b20e07891c44964dfa7248959318ac372c2b1e3bcc76cfb076410864fd' &&
    run.solver_step==='success','Different producer or incomplete return');
  need(r.complete && r.status==='evaluated' && state.complete && state.status==='evaluated','Unevaluated physical state');
  need(r.field.x_sha256===p.target_x_sha256 && r.field.x_sha256===state.field.x_sha256 &&
    r.field.x_sha256==='44b602787a1e05b7f4710c0562e8517e0c6aab5cd55897cfb3b6c3f5455707fd' &&
    r.source_parent.x_sha256==='7200a85133597261f3211407e84303ffa4deb05591c3cbd8563a4999fd6f9c0f','Different actual parent or field');
  need(run.outputs[r.field.member].sha256===r.field.npz_sha256 &&
    run.outputs[r.field.member].npy_raw_payload_sha256['x.npy']===r.field.x_sha256,'Field archive not bound');
  need(r.source_contract===state.contract && r.original_control_ring_q.every(v=>v===0.0027717919587358225),'Control or contract mismatch');
  need(r.embedding.old_dimension===3447 && r.embedding.new_dimension===3711 &&
    r.embedding.six_jet_relative.every(v=>v===0) && r.peak_band_basis.independent_six_jet_audit.passed &&
    r.peak_band_basis.added_physical_coordinates===264,'Embedding or added directions incomplete');
  for(const v of [r.G3,r.G5]) need(v.projected_inf<=2e-5 &&
    v.retained_L3_reference_projected_inf<=2e-5 && v.constraint_pose_pass &&
    v.min_area_ratio>0 && v.registration_min_eigen_mm2>0,'Source equilibrium gate failed');
  const ratio=(a,b)=>b===0 ? (a===0?0:null) : Math.abs(a-b)/Math.abs(b);
  const compare=(a,b)=>({coarse:a,fine:b,relative_to_abs_fine:ratio(a,b),
    passes_2pct:ratio(a,b)!==null && ratio(a,b)<=.02});
  const quantities=['membrane_J','bending_J','total_J','C_reaction_N'];
  const source=Object.fromEntries(quantities.map(k=>[k,compare(r.G3[k],r.G5[k])]));
  for(const k of ['quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'])source[k]=compare(r.G3[k],r.G5[k]);
  const spatial=Object.fromEntries(quantities.map(k=>{
    const v=r.L3_L4_G5.values[k];return [k,compare(v.coarse,v.fine)];
  }));
  const peakSpatial=Object.fromEntries(['mid','exterior','interior','surface'].map(k=>[k,compare(p.peaks.retained_L3[k].value,p.peaks.L4[k].value)]));
  need(Object.values(source).every(v=>v.passes_2pct),'Source physical quantity check failed');
  need(Object.values(spatial).every(v=>v.passes_2pct),'Energy or force meridian-space check failed');
  need(Object.values(peakSpatial).every(v=>v.passes_2pct),'A physical-face peak space check failed');
  for(const dict of [p.target_angular_adjacent,p.retained_new_local_rows_angular_adjacent]){
    need(Object.values(dict).every(v=>compare(v.coarse,v.fine).passes_2pct),'Angular peak readback unresolved');
  }
  need(p.reoptimized_old_states===0 && p.old_accepted_whole_angular_sweep_recomputed===false,'Accepted old work was repeated');
  need(!r.actual_deformed_source_spectrum_computed && !r.full_local_minimum_claimed,'Unwarranted local minimum claim');
  need(figure.new_equilibria===0 && figure.new_field_integrations===0 && figure.signed_observations===17,'Figure not a pure signed summary');
  need(run.outputs['fold_figure/free_fold_original_and_source_ring_resolution_4f20805d.png'].sha256===figure.png_sha256 &&
    run.outputs['fold_figure/free_fold_original_and_source_ring_resolution_4f20805d.csv'].sha256===figure.csv_sha256,'Figure official hash mismatch');
  return {
    schema:'q151-H060-full90-actual-L3-L4-received-v1',
    provenance:{run_id:run.run_id,attempt:run.attempt,case:run.case,source_sha:run.source_sha,
      script:run.job.script,script_sha256:run.script_sha256,request_sha256:run.request_sha256,
      artifact:{"id":15726962150,"name":"q151-extension-47114020726-1-H060-full90-actual-L3-to-L4-two-peak-bands","bytes":146335,"zip_sha256":"d7531d019e9eb7fc0069f0e4e2a5d8c5b8c0cac3bc40ab1ca9b6c87a2465a509"},inputs,original_source_fields_sha256:run.source_fields_sha256,
      artifact_note:'Archive ID, size and digest are from official Actions metadata. This text-only receiver reads the committed small files; binary arrays remain in the producer artifact.'},
    source_contract:r.source_contract,parent_source_contract:r.parent_source_contract,
    parent_field:r.source_parent,actual_field:r.field,
    geometry:'H150',h_mm:.6,E_MPa:1300,nu:.38,
    control:{degree:90,C_mm:r.G5.C_mm,S_mm:r.G5.S_mm,
      material_ring_source_q:r.original_control_ring_q,
      meaning:'Fixed original material two-harmonic amplitude and orientation; only six rigid gauges otherwise.'},
    dimensions:{retained_L3:3447,target_L4:3711,added:264,Fourier_M:5,
      new_G3_steps:r.accepted_G3_steps},
    G3:r.G3,G5:r.G5,
    source_physical_comparisons:source,
    meridian_space_energy_and_force_comparisons:spatial,
    physical_peak_strains:p.peaks,
    physical_peak_meridian_space_comparisons:peakSpatial,
    target_angular_readback:p.target_angular_adjacent,
    retained_new_local_angular_readback:p.retained_new_local_rows_angular_adjacent,
    source_and_retained_gradient_pass:true,
    all_listed_source_and_meridian_space_quantities_pass:true,
    tested_peak_reading_axes_pass:true,
    material_B_registration:r.material_B_registration,
    figure:{receipt:inputs.find(v=>v.key==='figure'),...figure},
    stop_passed_axes:true,
    independent_Fourier_displacement_comparison_available:false,
    actual_deformed_source_spectrum_computed:false,
    local_minimum_classification_not_assumed:true,
    all_six_user_questions_complete:false,
    scope:'One actual H150 h0.6 alpha90 full-amplitude state. The prescribed 2% test passes for the listed adjacent L3/L4 meridian spaces, source quadratures and tested peak readbacks, at unchanged M5. This is neither an independent Fourier-space qualification nor a continuum proof or release equilibrium. Do not repeat passed axes to remedy an unrelated open test.'
  };
}

const base=resolve(process.argv[2]||resolve(dirname(fileURLToPath(import.meta.url)),'..'));
const manifest=[
  {
    "key": "run",
    "path": "results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/run.json",
    "bytes": 4183,
    "sha256": "8ea3788882ac8a2b8245f3346dd228fbc93c33bb4a6f15ff3dd361cab7c43056"
  },
  {
    "key": "result",
    "path": "results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/full90_peak_band_L4_result.json",
    "bytes": 19820,
    "sha256": "06de816f697d2ceca6fff288b711a2b92cbd66c69a66ecf3321e321827640b5c"
  },
  {
    "key": "pair",
    "path": "results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/full90_L3_L4_peak_pair.json",
    "bytes": 5473,
    "sha256": "351f4ee4796fe2cd3bafa7ba581e3855c3f5352f771dca50bd1d919eb2c3546d"
  },
  {
    "key": "progress",
    "path": "results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/L4_progress.json",
    "bytes": 24049,
    "sha256": "d53313b638c5f62ad81e14a6caa577fd32a48a11f18d7525664c33e764b3f75e"
  },
  {
    "key": "figure",
    "path": "results/runs/47114020726/extension-1-H060-full90-actual-L3-to-L4-two-peak-bands/output/fold_figure/fold_figure_receipt.json",
    "bytes": 733,
    "sha256": "3f62a7f07063610a59329ba5962dd3870df87745e4af45755193e2449ae5aaf8"
  }
];
const files=Object.fromEntries(manifest.map(v=>[v.key,readFileSync(resolve(base,v.path),'utf8')]));
const sha=text=>createHash('sha256').update(text,'utf8').digest('hex');
const result=receive(files,sha);
writeFileSync(resolve(base,'results/free_shell_H060_full90_L3_L4_actual_received_4f20805d.json'),JSON.stringify(result,null,2)+'\n');
