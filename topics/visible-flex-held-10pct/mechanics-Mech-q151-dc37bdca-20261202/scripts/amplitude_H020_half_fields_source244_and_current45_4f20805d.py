"""Continue h=.2 fixed-amplitude fields from the partial fine integral and actual 45-degree gradient."""
import hashlib
import json
from pathlib import Path

import amplitude_actual_half_fields_mapped_material_resume_4f20805d as original
import amplitude_actual_source_short_krylov_search_4f20805d as search
import amplitude_half_fields_original_BFGS_step_memory_4f20805d as memory
from amplitude_D150_half_fields_current_force_and_45_source_531_4f20805d import change

REGISTER = 'parameters/H020_half_fields_two_pending_from_three_measured_material_states_4f20805d.json'
REGISTER_SHA = 'd625709039a9498da37eaf3af377aa7bf5c2ab4483f3f0235db794529e7d9ae8'
PLAN_SHA = '1c30c5f97ab9d5db2b81c4fa0208c3f2968c75b5083a63a7c833ccdfb96c8000'


def run(a, plan, tmp):
    require = original.require
    require(a.plan_sha == PLAN_SHA and original.radial.sha(a.base / REGISTER) == REGISTER_SHA,
            'Changed h=.2 parent or execution plan')
    record = json.loads((a.base / REGISTER).read_bytes())
    require(plan['physical_family'] == 'H150_source_replay' and
            plan['physical_plan_sha256'] == record['physical_plan_sha256'] and
            a.resume and a.resume != plan['first_parent'], 'Different physical case')
    for name, digest in record['numerical_dependencies'].items():
        require(original.radial.sha(a.base / name) == digest, 'Changed numerical dependency ' + name)

    def registered_parent(manifest, path):
        if a.resume != record['producer']:
            return manifest['script_sha256'] == original.radial.sha(Path(__file__))
        data = path.read_bytes()
        reg = record['run_json']
        require(len(data) == reg['bytes'] and hashlib.sha256(data).hexdigest() == reg['sha256']
                and hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest() == reg['git_blob']
                and manifest['source_sha'] == record['source']
                and manifest['script_sha256'] == record['entry_sha256']
                and PLAN_SHA in manifest['job']['args'], 'Different original budget')
        outputs = manifest['outputs']
        for name, item in {**record['files'], **record['arrays']}.items():
            saved = outputs[name]
            require((saved['bytes'], saved['sha256']) == (item['bytes'], item['sha256']),
                    'Changed actual material field or source ' + name)
            if 'payloads' in item:
                require(saved['npy_raw_payload_sha256'] == item['payloads'],
                        'Changed native coefficients, partial integral or numerical inverse ' + name)
        return True

    # The original restore copies all three completed result files and their exact source arrays.
    # Its point reader returns these directly. Only the two unresolved angles share the budget.
    numerical, finish = search.adapter(a)
    guard = "m['script_sha256']==radial.sha(Path(__file__)) and 'mapped_execution.json' in m['outputs']"
    runner = change(original.run, [(guard, "registered_parent(m,receipt) and 'mapped_execution.json' in m['outputs']")],
                    dict(__file__=__file__, registered_parent=registered_parent, numeric=numerical))
    try:
        runner(a, plan, tmp)
    finally:
        finish()


if __name__ == '__main__':
    owners = {PLAN_SHA: (__name__, original.radial.sha(Path(__file__)))}
    original.bind(memory.main, OWNERS=owners, __file__=__file__)()
