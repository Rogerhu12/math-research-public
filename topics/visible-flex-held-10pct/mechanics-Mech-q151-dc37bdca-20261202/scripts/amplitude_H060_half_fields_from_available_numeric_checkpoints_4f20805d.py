"""Continue selected fixed-amplitude fields from their last available coefficient archives."""
import builtins
import json
from pathlib import Path
import shutil

import amplitude_H060_half_fields_current_HVP_from_measured_states_4f20805d as previous

saved = previous.saved
original = saved.original
joint = original.joint
require = saved.require


def restore_group(a, identity, tmp, degrees):
    run, attempt, case, _, _ = a.resume.split('/')
    manifest_path = a.base/'results'/'runs'/run/('extension-'+attempt+'-'+case)/'run.json'
    outputs = json.loads(manifest_path.read_bytes())['outputs']
    prefixes = tuple('fields/a'+str(degree)+'/' for degree in degrees)
    names = [name for name in outputs
             if name.startswith(prefixes) or name.startswith('natural_cross/') or name == 'material_coordinates.npz']
    for degree in degrees:
        require('fields/a'+str(degree)+'/progress.json' in names, 'Missing field checkpoint')
    found, _ = joint.survey.half.spectra.fetch_members(a, a.resume, ['joint_identity.json', *names], tmp)
    require(json.loads((found/'joint_identity.json').read_bytes())['contract'] == identity,
            'Different joint material and half-amplitude contract')
    for name in names:
        path = a.out/joint.survey.history.safe(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(found/name, path)


def run(a, config, tmp):
    physical = a.base/config['original_execution_plan']
    require(saved.sha(physical) == config['original_execution_plan_sha256'], 'Changed five-field numerical plan')
    plan = json.loads(physical.read_bytes())
    degrees = tuple(config['angles'])
    require(degrees in ((45, 60, 90), (0, 30)) and
            tuple(joint.survey.ANGLES) == (0, 30, 45, 60, 90), 'Different fixed-amplitude field selection')
    require(saved.sha(Path(previous.__file__)) == config['original_execution_entry_sha256'] and
            saved.sha(Path(joint.__file__)) == config['original_joint_processor_sha256'],
            'Different five-field processor')
    reference = {row['degree']: row for row in plan['measured_parent_fields']}
    evidence = []
    for degree in degrees:
        proof = config['observed_fields'][str(degree)]
        progress_path = a.base/proof['progress_path']
        require(saved.sha(progress_path) == proof['progress_sha256'], 'Changed published field progress')
        progress = json.loads(progress_path.read_bytes())
        last = progress['history'][-1]
        require(progress['field'] == proof['field'] and last == proof['observed_last_iteration'] and
                last['full_inf'] > joint.radial.GATE, 'Different unresolved physical point')
        source = reference[degree]
        same = source['field'] == progress['field']
        require(same == (degree in (45, 60, 90)) and
                (same or source['field']['iteration'] < last['iteration']),
                'Unexpected available coefficient parent')
        evidence.append(dict(degree=degree, observed=progress['field'], observed_G3=last,
                             original_available_field=source['field'], same_coefficient_checkpoint=same))
    saved.original.radial.save(a.out/'selected_half_fields.json',
        dict(degrees=degrees, reference_checkpoint=plan['first_parent'], actual_numeric_resume=a.resume,
             last_published_fields=evidence, observation_run=config['observation_run'],
             recovery_scope=config['recovery_scope']))
    # Keep the complete five-field survey, rule/coordinate check, nature matrices and
    # source-force order. Only the two index traversals local to joint.run are narrowed.
    # Preserve original indices into records, xs and both rules' historical forces.
    def field_indices(items, *args):
        pairs = builtins.enumerate(items, *args)
        if items is joint.survey.ANGLES:
            return ((i, degree) for i, degree in pairs if degree in degrees)
        return pairs

    def recover(a, identity, tmp):
        return restore_group(a, identity, tmp, degrees)

    group_joint = saved.proxy(joint, run=saved.bind(joint.run, enumerate=field_indices),
                              restore=recover)
    group_saved = saved.proxy(saved, original=saved.proxy(original, joint=group_joint))
    try:
        saved.bind(previous.run, saved=group_saved, __file__=__file__)(a, plan, tmp)
    finally:
        result_path = a.out/'joint_results.json'
        if result_path.is_file():
            result = json.loads(result_path.read_bytes())
            fields = result['fields']
            selected = {str(degree) for degree in degrees}
            require(set(fields).issubset(selected), 'Unexpected angle in group results')
            saved.original.radial.save(a.out/'selected_group_results.json',
                dict(degrees=degrees, current_source_results=fields, pending=result['pending'],
                     all_selected_assessed=set(fields) == selected,
                     all_selected_stationary=(set(fields) == selected and
                                              all(row['source_stationarity_pass'] for row in fields.values())),
                     joint_results_sha256=saved.sha(result_path)))


if __name__ == '__main__':
    import py_compile
    for path in (__file__, previous.__file__, previous.search.__file__):
        py_compile.compile(path, doraise=True)
    saved.bind(joint.main, run=run)()
