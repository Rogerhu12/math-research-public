import {readFileSync, writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan, read) {
  const require = (ok, reason) => { if (!ok) throw Error(reason); };
  const rows = plan.cases.map((job, i) => {
    const file = (name, sig, bytes) => {
      const input = read(i, name);
      require(input.bytes === bytes && input.sha256 === sig, 'Different source '+name);
      return JSON.parse(input.text);
    };
    const m = file('run.json', job.run_manifest_sha256, job.run_manifest_bytes);
    require(m.run_id === plan.run && Number(m.attempt) === plan.attempt && m.source_sha === plan.source_commit
            && m.script_sha256 === plan.entry_sha256 && m.case === job.case && m.solver_step === 'failure',
            'Unexpected source job '+job.case);
    const get = name => file('output/'+name, m.outputs[name].sha256, m.outputs[name].bytes);
    const identity = get('history_identity.json');
    const old = get('restoration.json');
    const frame = get('archived_frame_replay.json');
    const harmonic = get('archived_harmonic_control_replay.json');
    const failure = get('incomplete.json');
    const driver = get('cache_driver.json');
    require(failure.exception === 'KeyError' && failure.reason === "'amplitude_source_section_4f20805d.py'"
            && old.contract === identity.contract && old.producer === driver.actual_resume_producer
            && driver.original_history_and_parent_contract_preserved
            && frame.all_original_natural_component_and_whitening_gates_returned
            && frame.independent_native_and_source_audit.passed && harmonic.raw_material_examples.length === 37
            && harmonic.new_equilibrium_or_source_energy_integral === false,
            'Different stopping point, frame or observer');
    const inherited = name => {
      require(old.restored_members[name] === m.outputs[name].sha256, 'State differs from actual parent '+name);
    };
    const referenceNames = Object.keys(m.outputs).filter(n =>
      n.startsWith('thickness_reference_cache/') && n.endsWith('/reference.json')).sort();
    require(referenceNames.length === 2, 'Incomplete target thickness references');
    const references = referenceNames.map(name => {
      const ref = get(name);
      const npz = name.replace(/reference\.json$/, 'whitening.npz');
      inherited(name); inherited(npz);
      require(ref.npz_sha256 === m.outputs[npz].sha256 && ref.assessment.identified
              && !ref.assessment.eigenvalues_clipped, 'Changed reference payload');
      return {file:name, reference_sha256:m.outputs[name].sha256, whitening_npz_sha256:ref.npz_sha256,
              allowed_dimension:ref.assessment.allowed_dimension,
              whitening_error:ref.assessment.maximum_entry_whitening_error};
    });
    const points = Object.keys(m.outputs).filter(n => /^points\/cycle_\d+\/point_result\.json$/.test(n)).sort().map(name => {
      const doc = get(name);
      inherited(name);
      require(doc.source_stationarity_both && doc.contract === identity.contract, 'Unqualified completed point');
      return {degree:doc.degree, x_sha256:doc.field.x_sha256, document_sha256:m.outputs[name].sha256};
    });
    const partial = Object.keys(m.outputs).filter(n=>/^points\/cycle_\d+\/progress\.json$/.test(n)).sort().at(-1);
    let current = null;
    if (partial) {
      const state=get(partial), field=state.field, tail=state.history.at(-1);
      inherited(partial); inherited(field.member);
      require(m.outputs[field.member].sha256===field.npz_sha256 &&
              m.outputs[field.member].npy_raw_payload_sha256['x.npy']===field.x_sha256 &&
              state.actual_previous_parent.document_sha256===points.at(-1).document_sha256,
              'Last incomplete state lost its actual predecessor');
      current={degree:state.original.physical_degree,status:state.status,iteration:field.iteration,
               x_sha256:field.x_sha256,document_sha256:m.outputs[partial].sha256, energy_J:tail.U_J,
               G3_full_projected_inf:state.G3?.projected_inf??tail.full_inf};
    }
    const isH = identity.entry_sha256 === '529356b3ed08a2215cd08c9008a66357548611e350cc3b8cd39b3ccbdbe304e4';
    require(isH || identity.size === 'D150', 'Unknown signed physical history family');
    const row={...job,resume_producer:[plan.run,plan.attempt,job.case,job.artifact_id,job.artifact_sha256].join('/'),
      physical_size:isH?'H150':identity.size,h_mm:identity.h_mm,scale:isH?1:identity.scale,history_contract:identity.contract,
      identity_sha256:m.outputs['history_identity.json'].sha256,parent_producer:old.producer,
      archived_frame_sha256:m.outputs['archived_frame_replay.json'].sha256,
      replayed_material_columns:39,independent_39_column_source_probe_max:Math.max(...Object.values(frame.independent_39_column_probe_maxima)),
      harmonic_document_sha256:m.outputs['archived_harmonic_control_replay.json'].sha256,
      harmonic_examples:harmonic.raw_material_examples.length, max_control_difference_mm:harmonic.max_abs_control_difference_mm,
      max_gauge_difference:harmonic.max_abs_gauge_row_difference, original_two_row_payload_available:harmonic.full_original_two_row_payload_available,
      loaded_H_reference_C_S_delta_mm:Object.fromEntries(Object.entries(harmonic.first_loaded_field).map(([k,v])=>[k,v.difference_mm])),
      thickness_references_carried_from_parent:references, accepted_nonzero_points_carried_from_parent:points,
      last_unfinished_field_carried_from_parent:current,new_history_points:0};
    if (identity.size==='D150') {
      const h=get('D150_homothety.json');inherited('D150_homothety.json');
      const a=h.physical_observations, b=h.mapping;
      require(a.size==='D150' && b.scale===identity.scale && b.h_mm===identity.h_mm &&
              !a.existing_H150_equilibrium_relabelled && a.new_complete_natural_source_integrals===0,
              'Different homothetic geometry');
      row.inherited_D150_homothety={document_sha256:m.outputs['D150_homothety.json'].sha256, reference_contract:h.reference_contract,
        C0_D_mm:b.natural_C_mm, reference_C0_H_mm:b.original_C_mm, equivalent_H_h_mm:a.equivalent_H150_h_mm,
        max_gauge_row_error:b.physical_gauge_row_error, max_control_row_error:b.physical_control_row_error,
        energy_map:a.energy_map, original_physical_blocks:a.physical_block_checks.length};
    }
    return row;
  });
  return {schema:'q151-four-histories-native-control-replay-received-v1',run:plan.run,source:plan.source_commit,
    failure:{exception:'KeyError',key:'amplitude_source_section_4f20805d.py',stage:'cache identity after prepared-model and observed controls'},
    archive_integrity:'Actions artifact size and digest are registered. UTF-8 members are checked against run.json; NPZ identities come from run.json and the prior restoration ledger.',
    numerical_scope:'All point documents and target whitening files listed here are inherited. The 37 control readings use the H reference frame. D150 retains its own recorded scale and loaded points.',rows};
}

const [base, parameter, output] = process.argv.slice(2);
if (!output) throw Error('Expected project directory, parameter JSON and destination JSON');
const plan=JSON.parse(readFileSync(parameter, 'utf8'));
const result=receive(plan, (index, name) => {
  const source=resolve(base,'results','runs',plan.run,'extension-'+plan.attempt+'-'+plan.cases[index].case,name);
  const data=readFileSync(source);
  return {bytes:data.length, sha256:createHash('sha256').update(data).digest('hex'), text:data.toString('utf8')};
});
writeFileSync(output, JSON.stringify(result,null,2)+'\n');
