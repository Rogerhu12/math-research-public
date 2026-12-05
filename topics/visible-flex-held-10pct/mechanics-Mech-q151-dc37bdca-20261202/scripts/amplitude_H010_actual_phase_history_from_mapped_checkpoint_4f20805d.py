"""Continue the measured H150 0.1 mm history with its original zero-amplitude event."""
import argparse
import inspect
import json
from pathlib import Path

import amplitude_H010_actual_zero_face_history_4f20805d as previous
import amplitude_actual_H020_H080_return_registered_source_4f20805d as registered

transport = registered.transport


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--plan', required=True, type=Path)
    parser.add_argument('--plan-sha', required=True)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    args, _ = parser.parse_known_args()
    plan = args.plan if args.plan.is_absolute() else args.base / args.plan
    transport.require(transport.cached.sha(plan) == args.plan_sha, 'Different H010 execution plan')
    p = json.loads(plan.read_bytes())
    spec = p['fixed_sample_transport']['actual_return_search']
    modules = (__file__, previous.__file__, registered.__file__, transport.__file__)
    transport.require(p['h_mm'] == .1 and spec['previous_driver'] == Path(previous.__file__).name and
        all(transport.cached.sha(path) == spec['source_operators'][Path(path).name] for path in modules),
        'Different H010 source or history continuation')
    source = inspect.getsource(transport.attached)
    old = "cached.sha(path)==saved_parent['manifest_sha256']"
    transport.require(source.count(old) == 1, 'The history manifest validation changed')
    namespace = dict(transport.attached.__globals__, registered_manifest=registered.registered_manifest)
    exec(compile(source.replace(old, 'registered_manifest(path,saved_parent,a.out)'),
                 transport.__file__ + '::registered_H010', 'exec'), namespace)
    transport.bind(transport.run, attached=namespace['attached'])(previous, __file__)


if __name__ == '__main__':
    main()
