"""Continue the measured H040 field and reuse Fourier tables within one original angle grid."""
import argparse
from pathlib import Path
import sys
import traceback
from unittest.mock import patch

import contact_H040_soft_free270_continue_the_verified_field_with_original_shoulder_spline_values_4f20805d as previous
import reuse_H040_original_Fourier_tables_within_one_shoulder_angle_grid_4f20805d as angles

HERE = Path(__file__).resolve()
BASE = previous.BASE
SCHEMA = 'q151-H040-fine-gram-original-shoulder-Fourier-tables-v1'
PREVIOUS = ["scripts/contact_H040_soft_free270_continue_the_verified_field_with_original_shoulder_spline_values_4f20805d.py","7a133c4a7f44442005df9b2806a24821783602ba74cdbb6a37f1e08a1c7859dd"]
TABLES = ["scripts/reuse_H040_original_Fourier_tables_within_one_shoulder_angle_grid_4f20805d.py","1525a47fc8815a3d422b2438c3d2f28523ce2857b815cfaf20009420a75bcbb6"]
quality = previous.quality


def __getattr__(name):
    return getattr(previous, name)


def self_ref():
    return [HERE.relative_to(BASE).as_posix(), previous.digest(HERE)]


def expected_origin(ref):
    plan = previous.signed(ref)
    previous.check(plan['schema'] == SCHEMA and plan['entry'] == self_ref()
                   and plan['spline_worker'] == PREVIOUS == previous.self_ref()
                   and plan['fourier_tables'] == TABLES
                   and [Path(angles.__file__).resolve().relative_to(BASE).as_posix(),
                        previous.digest(Path(angles.__file__))] == TABLES
                   and plan['preserved_pressure_inputs'] == previous.PRESSURE,
                   'Different Fourier table execution or retained pressure inputs')
    original = previous.expected_origin(plan['spline_request'])
    return dict(original, entry=self_ref(), request=ref, spline_worker=PREVIOUS,
                spline_request=plan['spline_request'], fourier_tables=TABLES,
                prior_producers=[*original['prior_producers'], self_ref()])


def source_implementation(entry):
    if entry == self_ref():
        return sys.modules[__name__]
    return previous.source_implementation(entry)


def verified_source_request(receipt, previous_ref=None):
    if receipt['fine_gram_producer']['entry'] != self_ref():
        return previous.verified_source_request(receipt, previous_ref)
    verify = quality.in_scope(previous.delegate.verified_source_request, self_ref=self_ref,
                              expected_origin=expected_origin, source_implementation=source_implementation)
    return verify(receipt, previous_ref)


def constructor(core, previous_ref):
    def received(receipt):
        return verified_source_request(receipt, previous_ref)
    return quality.in_scope(quality.transport.continuation_constructor(core), verified_source_request=received)


def run(args):
    # The actual 601 run body installs the existing scalar spline cache. Keep
    # its numerical owner and inputs, and register this execution separately.
    original = quality.in_scope(previous.run, expected_origin=expected_origin, constructor=constructor)
    coefficients = previous.coefficients
    coefficient_context = coefficients.cache_in_observed_uniform_rules

    def with_tables(timer):
        return angles.cache_with_observed_coefficients(coefficients, timer, coefficient_context)

    with patch.object(coefficients, 'cache_in_observed_uniform_rules', with_tables):
        return original(args)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    cli.add_argument('--tile-rings', type=int, default=4)
    cli.add_argument('--minutes', type=float, default=270.)
    cli.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True, exist_ok=True)
        quality.transport.save(args.out / 'fine_gram_material_search_stop.json',
                               dict(type=type(exc).__name__, error=str(exc),
                                    trace=traceback.format_exc()[-6000:],
                                    outer_entry=self_ref()[0], outer_entry_sha256=self_ref()[1]))
        raise
