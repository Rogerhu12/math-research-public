"""Use the original BFGS step history to decide when the half-field solver needs current G3 curvature."""
import argparse
import importlib
import inspect
from hashlib import sha256
from pathlib import Path

import amplitude_actual_source_short_krylov_search_4f20805d as source
from amplitude_archived_canonical_material_frame_4f20805d import bind

OWNERS = {
    "59ab285a0ba20d621947454a09a98f740f718c20596ecfae0cd3b9e5ed823573": [
        "amplitude_half_fields_measured_force_inverse_search_4f20805d",
        "10e00d6c687d64dc1410ad70af34b60ee3418b314dae5a2210d900e6efc7cbba"
    ],
    "75bc486b12279a93b6307e80ac9802c26cf84b97e9cf9ae54d8b0996b7f29290": [
        "amplitude_half_fields_measured_force_inverse_search_4f20805d",
        "10e00d6c687d64dc1410ad70af34b60ee3418b314dae5a2210d900e6efc7cbba"
    ],
    "101033e266ee126ee6c050c8264aa5f99901dd378abfcf9f1a93f05daaec1353": [
        "amplitude_H080_five_measured_half_fields_current_search_4f20805d",
        "5db45f266f2739695e73628219c19d108e221def0ef304acf93671db436baedb"
    ],
    "60e8cedebddc894be93379285312dcb809d76147b93d3966e46a1f50c934cb91": [
        "amplitude_H060_half_fields_from_available_numeric_checkpoints_4f20805d",
        "d04825ed350d5640bbeb62b62af6f8be8b7382ae8b809e23e893e13e4043ffed"
    ],
    "83d81ab30711f495d689a15e82e69b175b32193e83748b2654fc266b35b2c99b": [
        "amplitude_H060_half_fields_from_available_numeric_checkpoints_4f20805d",
        "d04825ed350d5640bbeb62b62af6f8be8b7382ae8b809e23e893e13e4043ffed"
    ]
}
ORIGINAL = '16750f91b382b8fdcd244b91505131a24d020ffe1f1fb4be4bf0042403313995'


def ordinary_steps(history):
    steps = []
    for row in reversed(history):
        if 'accepted_step' in row and row.get('accepted_direction', 'original-BFGS') == 'original-BFGS':
            steps.append(row['accepted_step'])
            if len(steps) == 2:
                break
    return steps[::-1]


def change(function, old, new, dependencies):
    text = inspect.getsource(function)
    if text.count(old) != 1:
        raise ValueError('Different physical search source: ' + function.__name__)
    scope = dict(function.__globals__, **dependencies)
    exec(compile(text.replace(old, new), __file__ + '::' + function.__name__, 'exec'), scope)
    return scope[function.__name__]


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--plan-sha')
    options, _ = parser.parse_known_args()
    if options.plan_sha not in OWNERS:
        raise ValueError('Expected a registered H010, H040, H060 or H080 half-field continuation')
    name, program_hash = OWNERS[options.plan_sha]
    owner = importlib.import_module(name)
    if sha256(Path(owner.__file__).read_bytes()).hexdigest() != program_hash or sha256(Path(source.__file__).read_bytes()).hexdigest() != ORIGINAL:
        raise ValueError('Different numerical owner or original three-action G3 search')

    # A successful full physical PCG step does not measure the usable step of
    # the unscaled BFGS trial. Test that trial's current curvature if it was slow.
    first = "        if j==2 or relative<=.25:"
    curvature = change(source.krylov, first,
        "        if j==0 and .5<=alpha<=2.:\n"
        "            return None,log,'current G3 curvature supports the ordinary BFGS unit trial'\n" + first, {})
    original_line = "previous=[row['accepted_step'] for row in rec['history'][-4:] if 'accepted_step' in row]"
    adapter = change(source.adapter, original_line, "previous=ordinary_steps(rec['history'])",
                     dict(ordinary_steps=ordinary_steps, krylov=curvature, __file__=__file__))

    if hasattr(owner, 'saved') and hasattr(owner, 'joint'):
        entry = owner.joint.main
    elif hasattr(owner, 'mapped'):
        entry = owner.mapped.diameter.joint.main
    else:
        entry = owner.original.diameter.joint.main
    prior = source.adapter
    source.adapter = adapter
    try:
        # Future archive validation and the numerical record identify this entry.
        bind(entry, run=bind(owner.run, __file__=__file__))()
    finally:
        source.adapter = prior


if __name__ == '__main__':
    import py_compile
    py_compile.compile(__file__, doraise=True)
    main()
