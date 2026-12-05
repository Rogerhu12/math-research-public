"""Enter the stored 55-degree candidate with its own prior material linearization and current contact."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

import contact_H060_4131_first_return_with_retained_cross_adjoint_4f20805d as retained
import contact_H060_measured_chronological_chord_4f20805d as chronological

HERE = Path(__file__).resolve()
BASE_IMPLEMENTATION = '190113d581a6e5cf340b4560d7964b937ad2e9161342708ac0a50e853da01cbd'


def main():
    args = sys.argv[1:]
    registration = Path(args[args.index('--resume') + 1])
    check, digest = retained.check, retained.digest
    check(digest(retained.__file__) == BASE_IMPLEMENTATION and
          digest(registration) == args[args.index('--resume-sha256') + 1],
          'Different numerical owner or continuation registration')
    plan = json.loads(registration.read_bytes())
    check(plan['successor_implementations'][HERE.name] == digest(HERE) and
          plan['successor_implementations'][Path(chronological.__file__).name] == digest(chronological.__file__),
          'Changed current entry or original seed selector')
    previous = chronological.advance
    pending = plan['pending_chronological_candidate']
    full_H = plan['matrix_source']
    matrix_files = plan['optional_material_search']

    def advance(control, predictor, fine, prior, native, theta_deg, index, flags, known, save, guard,
                restored=None, finish=None, *, stability_events, gradient_trials=8):
        if index == pending['index'] == 11 and theta_deg == 55. and restored and 'source_predecessor' in restored:
            x, d, meta = restored['source_predecessor']
            history = save.__self__
            check(meta == pending and not meta['completed'] and
                  control.operator_identity == meta['operator_identity'] == full_H['operator'] and
                  history.model == plan['physical_model'] and fine.name == meta['rule'] == 'g5t512' and
                  retained.producer.raw(x) == full_H['held_candidate_x'] == meta['x_sha256'] and
                  retained.producer.raw(d) == meta['d_sha256'] and not d.any() and
                  retained.producer.raw(prior[0]) == meta['seed_x'] == plan['actual_parent']['x_sha256'] and
                  retained.producer.raw(prior[1]) == meta['seed_d'] and
                  control.W.shape == (4131, 4125), 'Different current 55-degree candidate or incoming edge')
            path = history.out / 'previous_material_H'
            edge_file, pointer = path / 'selected_endpoint.json', path / 'last_shell_H.json'
            if edge_file.is_file() and pointer.is_file():
                check(digest(edge_file) == matrix_files['endpoint_sha256'] and
                      digest(pointer) == matrix_files['pointer_sha256'], 'Changed archived material pointer')
                edge = json.loads(edge_file.read_bytes())
                check(edge['physical_model'] == history.model and edge['source_control'] == control.operator_identity and
                      edge['accepted_x'] == meta['x_sha256'] and edge['linearization_x'] == full_H['linearization_x'] and
                      edge['matrix_sha256'] == full_H['complete_matrix_sha256'] and
                      edge['pointer_sha256'] == matrix_files['pointer_sha256'], 'Different same-control search matrix')
                source = plan['pending_material']
                member = history.doc['same_field_material'][fine.name][meta['x_sha256']]
                check(source['member'] == 'path_objects/' + member, 'Different saved material work')
                before = fine.traversals
                _, shell_g, _ = fine(x)
                _, current_g, obs = control.read(fine, x, d)
                check(fine.traversals == before and retained.producer.raw(shell_g) == source['raw_gradient'] and
                      obs['x_sha256'] == meta['x_sha256'] and obs['d_sha256'] == meta['d_sha256'] and
                      obs['operator_identity'] == control.operator_identity and len(current_g) == 4125,
                      'Changed G5 shell gradient or loaded control at the advanced candidate')
                retained.producer.save(history.out / 'current_55_material_search_order.json', dict(
                    physical_model=history.model, index=index, theta_deg=theta_deg, x=meta['x_sha256'],
                    linearization_x=edge['linearization_x'], matrix_raw=edge['matrix_sha256'],
                    material_g=source['raw_gradient'], actual_projected_inf=obs['projected_inf'],
                    advance_shell_traversals=fine.traversals - before,
                    optional_predictor_trials_before_original_search=0, previous_optional_trial_limit=gradient_trials))
                # The original solver now receives this exact x. Its eligibility, row hashes,
                # present contact Hessian, descent and full G5 Armijo checks still run.
                gradient_trials = 0
        return previous(control, predictor, fine, prior, native, theta_deg, index, flags, known, save, guard,
                        restored, finish, stability_events=stability_events, gradient_trials=gradient_trials)

    with patch.object(retained, 'HERE', HERE), patch.object(chronological, 'advance', advance):
        retained.main()


if __name__ == '__main__':
    main()
