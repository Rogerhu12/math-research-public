"""Resume the independent D150 half-amplitude fields and complete the measured 45-degree source first."""
import hashlib
import inspect
import json
from pathlib import Path

import amplitude_actual_half_fields_mapped_material_resume_4f20805d as original
import amplitude_actual_source_short_krylov_search_4f20805d as search
import amplitude_half_fields_original_BFGS_step_memory_4f20805d as memory

REGISTER = "parameters/D150_half_fields_actual_189_190_and_45_source_531_4f20805d.json"
REGISTER_SHA = "ae3da29f96b9f04c098798aa9c14c87c97cbac4708fe60c0b421f910cdd10f0e"
PLAN_SHA = "e33ee8ed48bc3adf5e9d1433703b31d7009a45994dbf24e1f1baaa8f865bd26f"


def change(function, edits, scope):
    source = inspect.getsource(function)
    for old, new in edits:
        original.require(source.count(old) == 1, 'Changed source expression in ' + function.__name__)
        source = source.replace(old, new)
    environment = dict(function.__globals__, **scope)
    exec(compile(source, __file__ + '::' + function.__name__, 'exec'), environment)
    return environment[function.__name__]


def run(a, p, tmp):
    original.require(original.radial.sha(a.base / REGISTER) == REGISTER_SHA and a.plan_sha == PLAN_SHA,
                     'Changed D150 field source registration')
    recorded = json.loads((a.base / REGISTER).read_bytes())
    original.require(p['physical_family'] == 'D150' and p['physical_plan_sha256'] == recorded['physical_plan_sha256']
                     and a.resume and a.resume != p['first_parent'], 'Wrong D150 physical case')
    def registered_parent(m, location):
        if a.resume != recorded['producer']:
            return m['script_sha256'] == original.radial.sha(Path(__file__))
        data = location.read_bytes()
        require = original.require
        require(len(data) == recorded['run_json']['bytes'] and
                hashlib.sha256(data).hexdigest() == recorded['run_json']['sha256'] and
                hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == recorded['run_json']['git_blob']
                and m['source_sha'] == recorded['source'] and m['script_sha256'] == recorded['entry_sha256']
                and PLAN_SHA in m['job']['args'], 'Different measured D150 execution')
        require(all(m['outputs'][n]['sha256'] == v for n, v in recorded['members'].items()),
                'Changed field, six-jet witness, measured block or numerical state')
        for r in recorded['fields']:
            state = r['numeric']
            if state:
                require(m['outputs'][state['array']]['npy_raw_payload_sha256'] == state['payload_sha256'],
                        'Changed current gradient or inverse')
        for n, v in recorded['source45']['accumulators'].items():
            require(m['outputs'][n]['npy_raw_payload_sha256']['done.npy'] == v,
                    'Different observed D150 source cursor')
        return True

    # Keep the original state and force indices. Only the order in which the
    # five independent points consume this budget changes.
    order = (2, 0, 1, 3, 4)
    visit = change(original.diameter.run, [
        ('for i,k in enumerate(keys):', 'for position,i in enumerate(visit_order):\n            k=keys[i]'),
        ('for j in keys[i:]', 'for j in (keys[index] for index in visit_order[position:])')], {'visit_order': order})
    numerical, finish = search.adapter(a)
    guard = "m['script_sha256']==radial.sha(Path(__file__)) and 'mapped_execution.json' in m['outputs']"
    expected = "registered_parent(m,receipt) and 'mapped_execution.json' in m['outputs']"
    worker = change(original.run, [(guard, expected)], dict(
        __file__=__file__, registered_parent=registered_parent, numeric=numerical,
        diameter=original.proxy(original.diameter, run=visit)))
    try:
        worker(a, p, tmp)
    finally:
        finish()


if __name__ == '__main__':
    original.require(original.radial.sha(Path(memory.__file__)) ==
                     '38b610ce83b3ba88ad389bb27e82e5ff0175a44becefe41bd9b1992370f614a9',
                     'Changed measured BFGS step-history adapter')
    owner = {PLAN_SHA: (__name__, original.radial.sha(Path(__file__)))}
    original.bind(memory.main, OWNERS=owner, __file__=__file__)()
