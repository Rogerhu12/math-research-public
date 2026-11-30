"""Original complete physical and linear receipt plus actual geometry restoration."""
import r1165_run150_temporal_block_receipt as previous

physical = previous.physical
original_stage = physical.stage


def stage(path, root):
    result = original_stage(path, root)
    full = physical.read(path)
    history = full.get('history')
    if isinstance(history, list):
        solver = result['record'].setdefault('solver', {})
        solver['geometry_history_columns'] = [
            'iteration', 'accepted_direction', 'number_of_bundle_attempts',
            'best_reported_full_model_gap', 'original_gauss_newton_position_trial',
            'last_direction_position_trial']
        rows = []
        for row in history:
            bundles = row.get('geometry_bundle', [])
            gaps = [b['full_model_gap'] for b in bundles if b.get('full_model_gap') is not None]
            rows.append([row.get('iteration'), row.get('accepted_direction'), len(bundles),
                         min(gaps) if gaps else None,
                         row.get('original_gauss_newton_position_trial'), row.get('position_trial')])
        solver['actual_geometry_history'] = rows
        if history:
            bundles = history[-1].get('geometry_bundle', [])
            columns = ('scaled_proximal_parameter', 'value_at_preferred', 'affine_model_value',
                       'full_model_primal', 'full_model_dual', 'full_model_gap', 'simplex_gap',
                       'bundle_converged', 'bundle_size', 'oracle_calls', 'dual_iterations',
                       'curvature_material_phase_points', 'signed_ball_rows',
                       'declared_multiplier', 'stall_multiplier',
                       'zero_gradient', 'no_extra_direction')
            solver['last_geometry_bundle_columns'] = list(columns)
            solver['last_geometry_bundles'] = [[b.get(key) for key in columns] for b in bundles]
            solver['last_geometry_bundle_witnesses'] = [b.get('witness') for b in bundles]
    return result


physical.stage = stage


def summarize(out, family=None, terminal=False):
    result = previous.summarize(out, family, terminal)
    result['schema'] = 'run151-r1165-geometry-bundle-receipt-v1'
    return result
