import {readFileSync, writeFileSync} from 'node:fs';
import {join,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';

const expected = {
  "source_manifest_merge_4f20805d.json": "c679690efce58aa29f7e11a856d62b20688bc47ac215a94ea973c37144d6994d",
  "output/F90_source_span_five_figures_status_4f20805d.json": "c5f52bd63063b93d054060e3c54472e6ffee2519304c75b15f0baf91330295a5",
  "output/F90_source_span_blocks/compare-G3-n128-G5-n128.json": "176150bc58bbeba3435b9219710e9f72282cbeb5aaf597351a543daa5edbc8de",
  "output/returned_figures/q151_returned_small_tables_plot_receipt_4f20805d.json": "b97e11859e95056a3df5470b9a3015a351103583e1b692c13954b985d4907cb1",
  "output/F90_source_span_blocks/G3-n128/complete.json": "4efdab0a6286fc1151713a65471528fb78a8ce22cebb8213bc7656a0ac21a42b",
  "output/F90_source_span_blocks/G3-n128/identity.json": "d25fb477a091b8ae85e620f8008b188c4fb126c146a01ce2a85e7233637ea976",
  "output/F90_source_span_blocks/G5-n128/complete.json": "a815934fafc915933bf02417857d42bfc94783156d185f04b8d1f5af60e3fc0d",
  "output/F90_source_span_blocks/G5-n128/identity.json": "d4b08051c05378c25e772a48b16b3416b14c98abc0924e9a180d559da629ff54",
  "output/F90_source_span_blocks/G3-n128/prefix-000436.json": "8b538228265dbdc2d8e9f533a7c115c1ee2bcc4ef2e38cfe19e92c54354a3512",
  "output/F90_source_span_blocks/G5-n128/prefix-000742.json": "640a15dc2703670de3542d2541029e0492d3c1995c1ab7a8bd0eb1f6894e53e4"
};
const caseDir = 'results/runs/47044728558/extension-1-F90-source-span-g3g5-H150-five-figures';
const labels = ['G3-n128','G5-n128'];
function summarize(inputs,sha) {
  const documents = {};
  for(const [name,digest] of Object.entries(expected)){
    const raw=inputs[name]; if(typeof raw!=='string'||sha(raw)!==digest)throw Error('Changed signed output '+name);
    const obj=JSON.parse(raw);
    if(Object.hasOwn(obj,'payload')){
      const start='{"payload":',end=raw.lastIndexOf(',"payload_sha256":');
      if(!raw.startsWith(start)||end<0||sha(raw.slice(start.length,end))!==obj.payload_sha256)throw Error('Changed inner envelope '+name);
      documents[name]=obj.payload;
    }else documents[name]=obj;
  }
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const scope='output/F90_source_span_blocks/';
  const compName=scope+'compare-G3-n128-G5-n128.json', comp=documents[compName];
  const worker=documents['output/F90_source_span_five_figures_status_4f20805d.json'];
  const figsName='output/returned_figures/q151_returned_small_tables_plot_receipt_4f20805d.json',figs=documents[figsName];
  const manifest=documents['source_manifest_merge_4f20805d.json'];
  check(worker.self_test==='passed'&&worker.self_test_returncode===0&&worker.fixed_readback_returncode===0&&
    worker.figures==='complete'&&worker.figures_returncode===0&&worker.fixed_readback==='both_rules_complete'&&
    worker.progress.radial_comparison_sha256===expected[compName]&&worker.figure_receipt_sha256===expected[figsName],'Worker stage metadata');
  const first=comp.first_link, L=comp.pointwise.L.worst_nonzero;
  check(JSON.stringify(L.index)==='[0]','Expected the certified first-segment curvature bound at index zero');
  const levels={},identities=[];
  for(const [idx,label] of labels.entries()){
    const base=scope+label+'/', ident=documents[base+'identity.json'], done=documents[base+'complete.json'];
    identities.push(ident);
    const status=worker.progress.levels[label],prefName=base+'prefix-'+String(status.all_blocks).padStart(6,'0')+'.json';
    const tail=documents[prefName],v=done.summary;
    check(status.complete&&status.published_blocks===ident.all_blocks&&status.all_blocks===ident.all_blocks&&
      status.identity_sha256===expected[base+'identity.json']&&done.identity===status.identity_sha256&&
      done.terminal_prefix===expected[prefName]&&done.terminal_prefix===comp.sealed_prefix_sha256[idx]&&
      status.complete_sha256===expected[base+'complete.json']&&tail.identity===done.identity&&tail.last_block===status.all_blocks&&
      tail.cumulative_npz.name==='cumulative-'+String(tail.last_block).padStart(6,'0')+'.npz','Terminal identities');
    check(ident.level===label&&ident.common.states.length===25&&ident.original_shoulder_spans===855&&ident.rule.nt===128,'Frozen field count or rule');
    const t=v.temporal.find(x=>x.subdivisions===16),e=t.segment_summary, t8=v.temporal.find(x=>x.subdivisions===8);
    const curve=first.first_link_d_total_sample_J[idx],lip=idx===0?L.coarse:L.fine,uncertain=[];
    for(let i=0;i<16;i++)if((curve[i]+curve[i+1]+lip/16)/2>0)uncertain.push([i/16,(i+1)/16]);
    check(v.component_order.length===4 && uncertain.length===1 && uncertain[0][0]===15/16 && uncertain[0][1]===1 &&
      e.filter(x=>x.dE_dt_upper_J>0).length===1 && e[0].dE_dt_upper_J===first.first_link_d_total_upper_J[idx], 'First-link time envelope');
    const next=e.slice(1).reduce((p,q)=>p.max_upper_J>=q.max_upper_J?p:q);
    levels[label]={source_spans:855,cap_panels:ident.rule.cap_panels,angular_points:ident.rule.nt,fields:25,
      blocks:status.published_blocks,seal_groups:Math.ceil(status.published_blocks/ident.seal_each),
      terminal_prefix:done.terminal_prefix,final_cumulative_npz:tail.cumulative_npz.name,
      final_cumulative_npz_reported_sha256:tail.cumulative_npz.sha256,
      F90_J:t.starting_F90_J,finite_time_path_upper_J:t.upper_max_on_quadrature_J,
      upper_minus_prescribed_reference_J:v.finite_t_upper_minus_accepted_F90_J,
      upper_minus_same_rule_start_J:v.finite_t_upper_minus_same_rule_F90_J,
      prescribed_roundoff_allowance_J:v.reference_roundoff_allowance_J,under_prescribed_reference:v.finite_rule_under_accepted_reference,
      certified_nonincreasing_t8:[t8.intervals_certified_nonincreasing_on_quadrature,t8.interval_count],
      certified_nonincreasing_t16:[t.intervals_certified_nonincreasing_on_quadrature,t.interval_count],
      first_link:{L_J:lip,sampled_dE_dt_range_J:[Math.min(...curve),Math.max(...curve)],continuous_dE_dt_upper_J:e[0].dE_dt_upper_J,
        unresolved_t_intervals:uncertain,end_J:e[0].E_end_J},
      other_segments_highest_upper_J:next.max_upper_J,other_segments_margin_below_reference_J:v.accepted_F90_J-next.max_upper_J,
      min_positive_area_ratio:Math.min(...v.min_area_ratio),min_outward_radial_mm:Math.min(...v.min_outward_radial_mm),
      max_derivative_integral_absolute_defect_J:t.max_simpson_de_dt_defect_J};
  }
  check(identities[0].common_sha256===identities[1].common_sha256&&JSON.stringify(identities[0].common)===JSON.stringify(identities[1].common),'Different source fields');
  const metrics={};
  for(const [k,v] of Object.entries(comp.pointwise))metrics[k]={points:v.points,nonzero_fine_failed:v.nonzero_fine_failed,
    zero_fine:v.zero_fine_count,max_absolute:v.max_absolute,worst_nonzero_relative:v.worst_nonzero?.relative_to_abs_fine??null};
  const fact=Object.values(figs.inputs);
  check(fact.length===5&&fact.every(x=>x.counts.amplitude===250&&x.counts.cycle===74)&&Object.keys(figs.files).length===2,'Published plot coverage');
  check(manifest.publication==='synchronized'&&Object.keys(manifest.verified_receipt_sha256).length===6&&manifest.added_keys.length===9&&
    !manifest.retained_different_keys.length&&!Object.keys(manifest.deferred_receipts).length,'Manifest integration status');
  return {schema:'q151-F90-G3G5-nt128-fixed-source-return-v1',run:47044728558,job:144042716100,
    artifact:{id:15689928838,bytes:2591041,advertised_zip_sha256:'7e6aadd7f2f8401e3cb0aa827042c170868c1baa380208b142fc04422a21b30a'},
    worker_source:'8818f0d8e861202ab70ad34aae5f37fdec0eedf9',publication_commit:'243cff710b4854b66502dc0e338a4c32e57fecfa',
    run_json_metadata:{bytes:140503,git_blob:'97db00c9306887d9402de4909895f427f8f812fe',read_by_this_text_reducer:false},
    producer_self_test:'passed',new_equilibria:0,source_25_fields:identities[0].common.source_archive,
    matched_common_identity:identities[0].common_sha256,prescribed_F90_reference_J:identities[0].common.F90_J,
    previous_uniform_fine_F90_excess_J:comp.original_uniform_fine_F90_excess_J,levels,radial_pointwise:metrics,
    radial_membrane_worst:comp.pointwise.membrane_J.worst_nonzero,radial_derivative_defect_worst:comp.pointwise.derivative_integral_defect_J.worst_nonzero,
    t8_to_t16_first_derivative_upper_relative:{G3:comp.t8_to_t16[labels[0]].dE_dt_upper_J.worst_nonzero,
      G5:comp.t8_to_t16[labels[1]].dE_dt_upper_J.worst_nonzero},
    figures:{source:figsName,plotted_states:fact.reduce((n,x)=>n+x.counts.amplitude+x.counts.cycle,0),reported_files:figs.files},
    source_manifest:{publication:manifest.publication,parent_main:manifest.parent_main,progress_receipts:6,
      inserted_keys:manifest.added_keys,retained_different_keys:manifest.retained_different_keys,deferred_receipts:manifest.deferred_receipts,
      before:{sha256:manifest.original_manifest_sha256,bytes:104285,git_blob:'618f2506fbb307126e7efd302f12a81c63724e95'},
      after:{sha256:manifest.result_manifest_sha256,bytes:107454,git_blob:'99aab29e3e423659e08d6c12edd65f50e59b97ca'}},
    source_text_sha256:expected,angular_256_checked:false,actual_Emin_C_established:false,
    byte_check_scope:'This reduction verifies ten small source files and their internal envelopes. NPZ and PNG byte checks are the worker receipts; Git directory metadata supplies published blob identities.'};
}

// node scripts/F90_source_span_returned_4f20805d.mjs OUTPUT_JSON
const out=process.argv[2];
if(!out)throw Error('Expected OUTPUT_JSON');
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const src=Object.fromEntries(Object.keys(expected).map(n=>[n,readFileSync(join(base,caseDir,n),'utf8')]));
const sha=x=>createHash('sha256').update(x).digest('hex');
writeFileSync(out,JSON.stringify(summarize(src,sha),null,2)+'\n');
