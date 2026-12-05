"""Continue the 0.1 mm H150 history from its measured 40-degree parent and 45-degree face."""
import inspect
from pathlib import Path
from types import SimpleNamespace

import amplitude_archived_canonical_material_frame_4f20805d as bindings
import amplitude_H010_outgoing45_actual_zero_face_4f20805d as thin_event
import amplitude_H080_actual_zero_face_history_4f20805d as history_template
import amplitude_H080_actual_zero_face_history_import_4f20805d as import_template

radial = thin_event.radial
require = thin_event.require


def bind_registered(function, replacements, **bindings_for_execution):
    """Bind the registered history implementation to this event and thickness."""
    source = inspect.getsource(function)
    for original, replacement, expected_count in replacements:
        require(source.count(original) == expected_count,
                'Different registered history expression in ' + function.__name__)
        source = source.replace(original, replacement)
    namespace = dict(function.__globals__, **bindings_for_execution)
    exec(compile(source, __file__, 'exec'), namespace)
    return namespace[function.__name__]


def main():
    require(radial.sha(Path(history_template.__file__)) == '45a05d6fbf724ab6c327cf8a4397b6fa131bc5e60376710bdeeb1261c249664b' and
            radial.sha(Path(import_template.__file__)) == 'f383af12192da4219d5e5f46f70b38c8cba50965e35f22d34f49306b60433b19' and
            radial.sha(Path(thin_event.__file__)) == '865ff6efd91dcf5897fa3e98f93b5878804feb3c67b830c992085dbcecaca489',
            'The registered thickness history, import algorithm or boundary event has changed')
    target = [('model.h == .8', 'model.h == .1', 1)]
    face = bind_registered(import_template.checked_boundary, target, actual_event=thin_event)
    prefix = bind_registered(import_template.import_prefix, target, checked_boundary=face)
    prepare = bindings.bind(import_template.prepared_wrapper, import_prefix=prefix)
    require(prepare.__globals__['import_prefix'] is prefix and
            prefix.__globals__['checked_boundary'] is face and face.__globals__['actual_event'] is thin_event,
            'Wrong thickness or event in the source-replay closure')
    old_case = "'amplitude_H080_actual_zero_face_history_4f20805d.py')"
    this_case = "'amplitude_actual_history_from_archived_force_4f20805d.py', " + repr(Path(__file__).name) + ")"
    replacements = [("original['h_mm'] == .8", "original['h_mm'] == .1", 2),
                    (old_case, this_case, 1),
                    ('H080 physical history', 'H010 physical history', 1),
                    ('5-degree H080 history', '5-degree H010 history', 1)]
    run = bind_registered(history_template.main, replacements, __file__=__file__,
                          __doc__=__doc__, zero_face=SimpleNamespace(prepared_wrapper=prepare))
    run()


if __name__ == '__main__':
    main()
