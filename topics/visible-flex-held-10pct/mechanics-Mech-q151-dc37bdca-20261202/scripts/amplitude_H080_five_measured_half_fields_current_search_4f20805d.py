"""Continue the five measured H080 fields on the recovered material chart."""
import json
from pathlib import Path

import amplitude_half_fields_measured_force_inverse_search_4f20805d as current
import amplitude_H080_half_fields_replay_natural_axes_mapped_resume_4f20805d as previous

mapped = previous.mapped


def measured_parent(a, plan, manifest, expected):
    envelope = a.base / plan['previous_execution_plan']
    previous_hash = mapped.radial.sha(Path(previous.__file__))
    envelope_hash = mapped.radial.sha(envelope)
    mapped.require(previous_hash == manifest['script_sha256'] == plan['first_entry_sha256']
                   and envelope_hash == plan['previous_execution_plan_sha256']
                   and envelope_hash in manifest['job']['args'], 'Different H080 chart replay')
    old = json.loads(envelope.read_bytes())
    physical_wrapper = a.base / old['execution_plan']
    mapped.require(mapped.radial.sha(physical_wrapper) == old['execution_plan_sha256']
                   and old['previous_stop'] == plan['source_axis_replay_stop'],
                   'Different physical request or material-axis replay')
    execution = json.loads(physical_wrapper.read_bytes())
    mapped.require(execution['physical_plan'] == plan['physical_plan']
                   and execution['physical_plan_sha256'] == plan['physical_plan_sha256']
                   and execution['physical_family'] == plan['physical_family'] == 'H150'
                   and expected == plan['operators']['scripts/' + Path(mapped.height.__file__).name],
                   'Different original H150 physical shell')
    root = a.base / 'results' / 'runs' / str(manifest['run_id']) / (
        'extension-' + str(manifest['attempt']) + '-' + manifest['case']) / 'output'
    record = root / 'mapped_execution.json'
    mapped.require(mapped.radial.sha(record) == manifest['outputs']['mapped_execution.json']['sha256'],
                   'Different material replay record')
    mark = json.loads(record.read_bytes())
    mapped.require(mark['execution_plan_sha256'] == envelope_hash and
                   mark['actual_parent'] == execution['first_parent'] and
                   mark['physical_plan_sha256'] == plan['physical_plan_sha256'] and
                   mark['physical_family'] == plan['physical_family'],
                   'Different H080 material field source')
    for field in plan['measured_fields']:
        name = 'fields/a' + str(field['degree']) + '/corrector_resume_cache.npz'
        mapped.require(manifest['outputs'][name]['npy_raw_payload_sha256'] == field['numeric_payloads']
                       and manifest['outputs'][field['field']['member']]['sha256'] == field['field']['npz_sha256']
                       and manifest['outputs'][field['witness']['file']]['sha256'] == field['witness']['sha256'],
                       'Different physical field, witness or numerical cache')
    return True


def run(a, plan, tmp):
    height = mapped.proxy(mapped.height, run=mapped.bind(previous.corrected, stop=plan['source_axis_replay_stop']))
    owner = mapped.proxy(mapped, run=mapped.bind(mapped.run, height=height))
    # Preserve the original chart replay while the existing search reads the
    # force and inverse at the actual current field of each angle.
    mapped.bind(current.run, original=owner, measured_parent_matches=measured_parent,
                __file__=__file__)(a, plan, tmp)


if __name__ == '__main__':
    import py_compile
    for name in (__file__, current.__file__, previous.__file__):
        py_compile.compile(name, doraise=True)
    mapped.bind(mapped.diameter.joint.main, run=run)()
