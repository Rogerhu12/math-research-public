"""Continue the signed material field and reuse its original shoulder spline evaluations."""
import argparse
from pathlib import Path
import sys
import traceback

import contact_H040_soft_free270_resume_the_fine_gram_field_with_the_original_M16_phase_frame_4f20805d as delegate
import reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d as coefficients

HERE = Path(__file__).resolve()
BASE = delegate.BASE
SCHEMA = 'q151-H040-fine-gram-original-shoulder-values-v1'
DELEGATE = ["scripts/contact_H040_soft_free270_resume_the_fine_gram_field_with_the_original_M16_phase_frame_4f20805d.py","bbb7d3336a4669981f513a9cc73d17bbe3a7ca3ee798dadf201a5d01378cd557"]
CACHE = ["scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py","07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64"]
PRESSURE = [
    [
        "scripts/materialize_H040_soft_free270_retained_pressure_ZIPs_at_the_original_consumers_4f20805d.py",
        "7d3d7dcab44fc82f4e93c46006f69e32b5cd5ffeeadca9ad5703bd123f4dccb3"
    ],
    [
        "parameters/H040_soft_free270_original_pressure_512_1024_2048_fields_preserved_by_588_4f20805d.json",
        "144752073777f864e71999db0d6f22efe04c7b7d421d00bed05bc5b445286259"
    ]
]
quality = delegate.quality


def __getattr__(name):
    return getattr(delegate, name)


def self_ref():
    return [HERE.relative_to(BASE).as_posix(), delegate.digest(HERE)]


def expected_origin(ref):
    plan = delegate.signed(ref)
    delegate.check(plan['schema'] == SCHEMA and plan['entry'] == self_ref() and
                   plan['delegate_worker'] == DELEGATE == delegate.self_ref() and
                   plan['spline_cache'] == CACHE and
                   [Path(coefficients.__file__).resolve().relative_to(BASE).as_posix(),
                    delegate.digest(Path(coefficients.__file__))] == CACHE and
                   plan['preserved_pressure_inputs'] == PRESSURE and
                   all(delegate.digest(BASE / path) == signature for path, signature in PRESSURE),
                   'Different registered material worker, pressure input or spline cache')
    original = delegate.expected_origin(plan['delegate_request'])
    return dict(original, entry=self_ref(), request=ref, delegate_worker=DELEGATE,
                delegate_request=plan['delegate_request'], spline_cache=CACHE,
                preserved_pressure_inputs=PRESSURE,
                prior_producers=[*original['prior_producers'], self_ref()])


def source_implementation(entry):
    if entry == self_ref():
        return sys.modules[__name__]
    return delegate.source_implementation(entry)


def verified_source_request(receipt, previous_ref=None):
    if receipt['fine_gram_producer']['entry'] != self_ref():
        return delegate.verified_source_request(receipt, previous_ref)
    verify = quality.in_scope(delegate.verified_source_request, self_ref=self_ref,
                              expected_origin=expected_origin, source_implementation=source_implementation)
    return verify(receipt, previous_ref)


def constructor(core, previous_ref):
    def received(receipt):
        return verified_source_request(receipt, previous_ref)
    return quality.in_scope(quality.transport.continuation_constructor(core), verified_source_request=received)


def run(args):
    original = quality.in_scope(delegate.run, expected_origin=expected_origin, constructor=constructor)
    with coefficients.cache_in_observed_uniform_rules(delegate.phase_input.timer):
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
