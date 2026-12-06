"""Refine registered peak or endpoint controls using the unchanged own-body material solver."""
from types import SimpleNamespace
from pathlib import Path

import amplitude_H010_H020_registered_nonzero_curves_from_preserved_fields_4f20805d as nonzero
import amplitude_H010_H020_zero_angle_curves_from_own_saved_fields_4f20805d as zero
import amplitude_H010_H020_registered_wall_shared_material_sources_4f20805d as source_sweep

shared = nonzero.shared
require, radial = shared.require, shared.radial
bind = shared.held.native.bind


def run(a, request, tmp):
    require(all(radial.sha(a.base/name) == value for name,value in request['operators'].items()),
            'Changed registered window implementation')
    original = nonzero.inputs.document(a, request['original_curve_plan'])
    kernel = zero if original['degree'] == 0 else nonzero
    ids = tuple(request['selected_controls'])
    priority = tuple(request['priority'])
    require(ids == tuple(sorted(set(ids))) and len(ids) > 0 and
            set(ids).issubset(kernel.inputs.TARGETS) and len(priority) == len(ids) and
            set(priority) == set(ids),
            'Selection repeats a control, contains an accepted control, or changes the original domain')
    require(original['body'] == request['body'] and original['degree'] == request['degree'] and
            original['h_mm'] == request['h_mm'],
            'Selected controls belong to another original curve')
    # Only the scheduled control indices change. The full original chain is still verified.
    plan = dict(original)
    plan['priority'] = list(priority)
    selected_inputs = SimpleNamespace(**vars(kernel.inputs))
    selected_inputs.TARGETS = ids
    selected_inputs.original_fields = bind(kernel.inputs.original_fields, TARGETS=ids)
    selected_material = SimpleNamespace(evaluate=bind(source_sweep.evaluate, inputs=selected_inputs))
    accepted = [0,12] if original['degree'] == 0 else [12]
    unmeasured = [i for i in range(25) if i not in ids and i not in accepted]

    def save_summary(path, value):
        value['selection'] = dict(original_curve_plan=request['original_curve_plan'],
            selected_original_controls=list(ids),reused_accepted_controls=accepted,
            original_controls_not_refined_here=unmeasured,
            reason_by_control=request['reason_by_control'],complete_refined_curve=False,
            material_and_source_acceptance_unchanged=True,
            scope='Only the listed controls have a new material-space comparison. '
                  'The original complete curve remains available; unmeasured controls '
                  'receive no extrapolated convergence label.')
        kernel.save_summary(path,value)

    selected_restore = bind(kernel.restore, __file__=__file__)
    execute = bind(kernel.run, inputs=selected_inputs, material=selected_material,
                   PRIORITY=priority, restore=selected_restore, save_summary=save_summary)
    return execute(a,plan,tmp)


if __name__ == '__main__':
    bind(shared.held.joint.main,run=run)()
