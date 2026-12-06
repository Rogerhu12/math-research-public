"""Resolve the two H010 interior peaks at fixed 30-degree controls in the 3009-coordinate space."""
from pathlib import Path

import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as previous

shared, curve, radial, require = previous.shared, previous.curve, previous.radial, previous.require
CONTROLS = (4, 5)


def inputs(a, p, tmp):
    request = shared.document(a, p['fine_request'])
    manifest = curve.inputs.document(a, p['producer_manifest'])
    require(request['source_plan'] == p['curve_plan'] and request['priority'] == list(CONTROLS) and
            manifest['script_sha256'] == p['fine_worker'][1] and
            manifest['job']['script'] == Path(p['fine_worker'][0]).name and
            all(manifest['outputs'][member]['sha256'] == digest
                for member, digest in request['original_members'].items()),
            'Different complete original curve-source bank or measured peak request')
    read = previous.translation.translated(previous.inputs, [
        ("manifest['script_sha256']==radial.sha(Path(curve.__file__))",
         "manifest['script_sha256']==p['fine_worker'][1]"),
        ("p['curve_plan'][1] in manifest['job']['args']",
         "p['fine_request'][1] in manifest['job']['args']"),
    ], IDS=CONTROLS)
    fields, base, plan = read(a, p, tmp)
    require(base['old_reference'] == request['H0_reference'], 'Different H010 natural material space')
    for i in CONTROLS:
        origin = request['controls'][str(i)]
        v = fields[i]
        require(v['fine']['actual_field'] == p['fine_fields'][str(i)] and
                v['row']['x_sha256'] == origin['x'] and
                v['fine']['target_C_mm'] == origin['target_mm'] and
                all(v['fine']['measured_sources'][tag]['qualified'] and
                    v['origin'][tag]['measured_original_source']['gradient_3045_sha256'] == origin[tag]
                    for tag in previous.TAGS), 'Different measured peak field or its original embedded force')
    return fields, base, plan


def run(a, p, tmp):
    require(radial.sha(Path(previous.__file__)) == p['intermediate_worker'], 'Different intermediate material solver')
    solve = previous.translation.translated(previous.run, [
        ("'H010_fixed30_two_intermediate_material_responses.json'",
         "'H010_fixed30_fourth_and_fifth_intermediate_material_responses.json'"),
    ], IDS=CONTROLS, inputs=inputs, restore=shared.held.native.bind(previous.restore, __file__=__file__))
    return solve(a, p, tmp)


if __name__ == '__main__':
    shared.held.native.bind(shared.held.joint.main, run=run)()
