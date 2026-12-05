"""Retain a G5 shell tangent already evaluated by the ordinary 639-coordinate corrector.

The registered chronological selector decides which adjacent control may use a
previous matrix. Contact, spring terms, gradients and acceptance at the new
control continue to use that control's own physical field.
"""
from hashlib import sha256
import inspect
from pathlib import Path

import numpy as np

from contact_F15_30deg_fine_4f20805d import check, raw

ORIGINAL_SEARCH = '1f61f4c689676a5f630a6c1df490ff1a6b46ce6fea7ef5b2bbb9c42b9c802ad0'
ORIGINAL_HISTORY = '0103ea71ddfa5fe64203ed480f4fa98e0b86305c3b91620d1f9e5749bbad4ada'


def _capture(ordinary, control, remember, selected):
    def solve(low, fine, x, d, keep, guard):
        if fine.name != 'g5t512' or low.name != 'g3t256' or control.W.shape not in ((639, 632), (639, 633)):
            return ordinary(low, fine, x, d, keep, guard)
        stream = fine.stream
        source_tangent = stream.tangent
        previous_attribute = vars(stream).get('tangent')
        had_attribute = 'tangent' in vars(stream)
        cursor = (raw(x), raw(d))
        last = None

        def tangent(field, directions):
            nonlocal last
            value = source_tangent(field, directions)
            matrix, calibration = value
            origin = raw(field)
            n = control.W.shape[1]
            if (directions is control.W and stream.old is control.shell and origin == cursor[0]
                    and matrix.shape == (n, n) and np.isfinite(matrix).all()):
                # The producer adds this block to a separate contact/spring matrix.
                last = dict(matrix=matrix, origin=origin, calibration=calibration, age=0)
            else:
                last = None
            return value

        def accept(field, travel, observation):
            nonlocal cursor, last
            keep(field, travel, observation)
            state = (observation['x_sha256'], observation['d_sha256'])
            if (observation['operator_identity'] != control.operator_identity or
                    observation['source_rule'] != fine.name or not observation['proper_pose'] or
                    observation['constraint_residual'] >= 1.e-7):
                last = None
            if state != cursor and last is not None:
                last['age'] += 1
                if last['age'] > 6:
                    last = None
            cursor = state

        stream.tangent = tangent
        try:
            fx, fd, trace = ordinary(low, fine, x, d, accept, guard)
        finally:
            if had_attribute:
                stream.tangent = previous_attribute
            else:
                del stream.tangent
        terminal = (raw(fx), raw(fd))
        final = trace.get('final_fine') or {}
        if (last is not None and terminal == cursor and
                terminal == (final.get('x_sha256'), final.get('d_sha256')) and
                final.get('operator_identity') == control.operator_identity and control.allowed(final)):
            try:
                retained = np.array(last['matrix'], copy=True)
            except MemoryError:
                return fx, fd, trace
            retained.setflags(write=False)
            remember(fx, fd, last['origin'], control.operator_identity, last['calibration'], retained, fine.name)
            selected.add(terminal)
            trace['offered_previous_angle_material'] = dict(
                rule=fine.name, operator=control.operator_identity, linearization_x=last['origin'],
                terminal_x=terminal[0], terminal_d=terminal[1], accepted_updates=last['age'],
                material_sha256=raw(retained), traversals_for_capture=0)
        return fx, fd, trace
    return solve


def install(stack):
    import contact_639_chronological_chord_and_halfturn_4f20805d as history
    import contact_held_639_recent_material_search_4f20805d as source
    for module, expected in ((source, ORIGINAL_SEARCH), (history, ORIGINAL_HISTORY)):
        check(sha256(Path(module.__file__).read_bytes()).hexdigest() == expected,
              'Different 639-coordinate history or previous-material selector')
    initial = source.install
    check(initial.__module__ == source.__name__ and initial.__name__ == 'install',
          'Previous-material search already bound')
    code = inspect.getsource(initial)
    edits = (
        ("check(parent['source_rule']==low.name and parent['matrix_raw_sha256']==raw(material),",
         "check(parent['source_rule'] in (low.name, fine.name) and parent['matrix_raw_sha256']==raw(material),"),
        ("kind='previous_low_rule_material_search' if supplied else 'current_low_rule_material_search'",
         "kind=previous_label(parent, 'material_search') if supplied else 'current_low_rule_material_search'"),
        ("search_rule=low.name, target_rule=fine.name",
         "search_rule=parent['source_rule'] if supplied else low.name, target_rule=fine.name"),
        ("kind='previous_low_rule_direction' if supplied else 'current_low_rule_direction'",
         "kind=previous_label(parent, 'direction') if supplied else 'current_low_rule_direction'"))
    for old, new in edits:
        check(code.count(old) == 1, 'Changed original rule check or trace label')
        code = code.replace(old, new)

    def previous_label(parent, detail):
        return ('previous_measured_G5_' if parent['source_rule'] == 'g5t512' else 'previous_low_rule_') + detail

    namespace = dict(initial.__globals__, previous_label=previous_label)
    exec(compile(code, str(Path(__file__).resolve())+'::source_bank', 'exec'), namespace)
    previous_search = namespace['install']

    def attach(control, emit, previous, remember):
        selected = set()
        ordinary = control.solve_candidate
        control.solve_candidate = _capture(ordinary, control, remember, selected)

        def fallback_record(fx, fd, origin, operator, calibration, matrix, rule):
            # The low-rule wrapper reports after the ordinary solver. Keep the
            # actual high-rule block if both apply to the same selected endpoint.
            if (raw(fx), raw(fd)) not in selected:
                remember(fx, fd, origin, operator, calibration, matrix, rule)

        try:
            previous_search(control, emit, previous, fallback_record)
        except BaseException:
            control.solve_candidate = ordinary
            raise

    stack.callback(setattr, source, 'install', initial)
    source.install = attach
