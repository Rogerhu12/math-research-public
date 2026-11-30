"""Original complete physical receipt plus actual temporal-block linear solves."""
import r1165_run148_full_cartesian_receipt as physical

original_stage = physical.stage
original_summarize = physical.summarize


def stage(path, root):
    report = original_stage(path, root)
    source = physical.read(path)
    history = source.get('history')
    if isinstance(history, list):
        columns = ('iteration', 'lsmr_iterations', 'lsmr_stop',
                   'lsmr_augmented_residual', 'lsmr_augmented_normal_residual',
                   'lsmr_operator_norm', 'lsmr_condition_estimate', 'accepted_scale')
        solver = report['record'].setdefault('solver', {})
        solver['linear_history_columns'] = list(columns)
        solver['actual_linear_history'] = [[row.get(key) for key in columns] for row in history]
        if history:
            solver['last_temporal_blocks'] = history[-1].get('temporal_preconditioner')
    return report


physical.stage = stage


def summarize(out, family=None, terminal=False):
    result = original_summarize(out, family, terminal)
    result['schema'] = 'run150-r1165-temporal-block-receipt-v1'
    return result
