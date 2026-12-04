"""Continue the original D150 45-degree stop after complete material-row replay."""
import argparse
from pathlib import Path
import sys

import amplitude_D150_outgoing45_actual_zero_face_4f20805d as original
import amplitude_D150_complete_material_control_replay_4f20805d as replay

VERIFY_CONTROLS_ONLY = False


class ReplayComplete(Exception):
    pass


def work(a, p, tmp):
    old = original.physical.geom.load_signed(a.base, *p['original_event_parameters'])
    for key, value in old.items():
        if key not in ('schema','operators'):
            original.require(p[key] == value, 'The original D150 event parameter changed: '+key)
    original.require(all(p['operators'][k] == v for k,v in old['operators'].items()),
                     'The original event operator dependency changed')
    a.D150_control_replay = p['complete_control_replay']
    physical = original.native.proxy(original.physical)
    implementation = original.physical.prepared_model

    def prepared(*args, **kwargs):
        result = replay.prepare(*args, **kwargs, module=physical, implementation=implementation)
        if VERIFY_CONTROLS_ONLY:
            raise ReplayComplete
        return result

    physical.prepared_model = prepared
    body = original.native.bind(original.body_functions, __file__=__file__)
    unchanged = original.native.bind(original.work, physical=physical,
                                      body_functions=body, __file__=__file__)
    try:
        unchanged(a, p, tmp)
    except ReplayComplete:
        original.save(a.out/'control_replay_only.json',
            dict(entry_sha256=original.radial.sha(Path(__file__)), parameter_sha256=a.plan_sha,
                 complete_control_replay_passed=True, actual_40_45_replayed=True,
                 new_source_integrations=0, new_equilibrium_steps=0,
                 full_event_calculation_requested=False))


def main():
    global VERIFY_CONTROLS_ONLY
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--verify-controls-only', action='store_true')
    selected, remainder = parser.parse_known_args()
    VERIFY_CONTROLS_ONLY = selected.verify_controls_only
    sys.argv = [sys.argv[0], *remainder]
    original.native.bind(original.main, work=work, __file__=__file__)()


if __name__ == '__main__':
    main()
