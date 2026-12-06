"""Continue the saved H020/45 full-amplitude intermediate material field."""
from copy import copy
from pathlib import Path

import amplitude_H020_fixed45_full_endpoint_at_the_intermediate_3009_material_level_4f20805d as physical
import amplitude_H020_fixed60_full_intermediate_field_after_its_eightieth_measured_iterate_4f20805d as previous


def run(a, p, tmp):
    check = previous.check
    check(previous.radial.sha(Path(previous.__file__)) == p['resume_operator'] and
          previous.radial.sha(Path(physical.__file__)) == p['physical_worker'][1],
          'Different intermediate solver or registered 45-degree physical operator')
    original = previous.shared.document(a, p['physical_plan'])
    result = previous.old.curve.inputs.document(a, p['actual_intermediate'])
    identity = result['identity']
    check(result['archive'] == p['archive'] and result['worker'] == p['physical_worker']
          and result['physical_plan'] == p['physical_plan'] and identity['request'] == p['physical_plan'][1]
          and (identity['h_mm'],identity['degree'],identity['fixed_C_S']) == (.2,45,3001)
          and identity['dimensions'] == [2985,3009,3045] and original['controls'] == [0]
          and not result['stationary'] and result['current_source'] == 'G3' and result['current'] == p['current']
          and result['previously_accepted_3045_field'] == p['fine_field']
          and result['previously_accepted_3045_field']['x_sha256'] == original['fine_x'],
          'Different saved 45-degree intermediate field or measured fine endpoint')
    child = copy(a)
    child.plan = a.base / p['physical_plan'][0]
    child.plan_sha = p['physical_plan'][1]
    restore = previous.shared.held.native.bind(previous.restored, __file__=__file__)
    def restore_saved(case, ident, temp):
        return restore(case, ident, temp, result, a.plan_sha)
    execute = previous.old.translation.translated(physical.run, [
        ('restore=shared.held.native.bind(previous.restore,__file__=__file__)',
         'restore=restore_saved, corrector=build_corrector')], restore_saved=restore_saved,
         build_corrector=previous.corrector)
    return execute(child, original, tmp)


if __name__ == '__main__':
    previous.shared.held.native.bind(previous.shared.held.joint.main, run=run)()
