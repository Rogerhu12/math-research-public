"""Resume the actual H150 0.8-mm half-amplitude fields with the measured material coordinates."""
import json
from pathlib import Path

import amplitude_actual_half_fields_mapped_material_resume_4f20805d as mapped


def corrected(a, config, tmp):
    # joint and measured are supplied by the existing numerical resume adapter.
    physical = dict(config, previous_stop=stop)
    mapped.require(physical['h_mm'] == .8, 'Different target wall')
    mapped.bind(mapped.confirmed.run, joint=joint, measured=measured)(a, physical, tmp)


def run(a, registration, tmp):
    base = a.base / registration['execution_plan']
    mapped.require(mapped.radial.sha(base) == registration['execution_plan_sha256'] and
                   all(mapped.radial.sha(a.base / name) == digest for name, digest in registration['operators'].items()),
                   'Different physical or numerical implementation')
    execution = json.loads(base.read_bytes())
    stop = registration['previous_stop']
    case = stop['producer'].split('/')
    folder = a.base / 'results' / 'runs' / case[0] / ('extension-' + case[1] + '-' + case[2])
    event = json.loads((folder / 'run.json').read_bytes())
    mapped.require(mapped.radial.sha(folder / 'run.json') == stop['manifest_sha256'] and
                   event['source_sha'] == stop['source_sha'] and event['case'] == case[2] and
                   event['job']['args'][-1] == execution['first_parent'],
                   'Different original preparation stop or physical parent')
    # The old producer remains the owner of all five measured fields. The
    # cross-run check changes only how the registered native axes are replayed.
    alternate = mapped.proxy(mapped.height, run=mapped.bind(corrected, stop=stop))
    mapped.bind(mapped.run, height=alternate, __file__=__file__)(a, execution, tmp)


if __name__ == '__main__':
    import py_compile
    py_compile.compile(__file__, doraise=True)
    mapped.bind(mapped.diameter.joint.main,run=run)()
