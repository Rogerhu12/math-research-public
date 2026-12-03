"""Read the registered outer-band weight difference and the measured geometric gap at every trial."""
import math


def registered_separation(replay, summary, plan):
    """Return both 25-band weight lists after checking the original producer's actual evidence."""
    checks = replay['raw_checks']
    keys = {'contact_shell', 'contact_travel', 'full_projected', 'centers', 'reference_weight_hashes'}
    bad = ['reference_weight_hashes']
    owner = summary['pad_gradient_replay']
    if (set(checks) != keys or replay['failed'] != bad or owner['failed'] != bad
            or replay['effective_failed'] or owner['effective_failed'] or
            any(checks[key]['matches'] != (key != bad[0]) for key in keys) or
            replay['same_weight_bytes'] or owner['same_weight_bytes']):
        raise ValueError('The measured producer did not isolate the outer-band difference')
    w = checks[bad[0]]
    old = w['signed']
    current = w['current']
    limit = plan['inactive_native_band']
    if (len(old) != 25 or len(current) != 25 or old[1:] != current[1:] or
            old[0] != limit['signed_native_weight_sha256'] or current[0] == old[0] or
            replay['current_active_counts'] != replay['signed_active_counts'] or
            not math.isclose(w['current_area_mm2'],w['signed_area_mm2'],rel_tol=2.e-12,abs_tol=1.e-10)):
        raise ValueError('The remaining material bands, areas or active counts do not agree')
    first = replay['inactive_native_band']
    last = summary['native_outer_band_guard']
    for record in (first,last):
        ids = record['weight_identities']
        if (record['guarded_calls'] < 1 or record['material_nodes'] != 18432 or
                record['additional_margin_mm'] != 1.e-7 or
                not math.isfinite(record['minimum_lower_clearance_mm']) or
                record['minimum_lower_clearance_mm'] <= record['additional_margin_mm'] or
                record['old_weights_recovered'] or
                (ids['original'],ids['current'],ids['first_failed_runner']) !=
                (old[0],current[0],limit['current_native_weight_sha256']) or
                ids['total_outer_indices'] != 18432 or ids['max_q_error'] > 1.e-14):
            raise ValueError('The measured field or an actual probe lacked outer-band separation')
    if (last['guarded_calls'] < first['guarded_calls'] or last['weight_identities'] != first['weight_identities'] or
            last['minimum_lower_clearance_mm'] > first['minimum_lower_clearance_mm']):
        raise ValueError('Incomplete outer-band measurement for the terminal field')
    return dict(original=old,produced=current,limit=limit,actual_terminal_guard=last)
