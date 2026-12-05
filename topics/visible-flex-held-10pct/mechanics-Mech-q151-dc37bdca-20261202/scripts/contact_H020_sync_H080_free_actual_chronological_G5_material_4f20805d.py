"""Continue a registered compliant first return and keep an already measured shell tangent for its next angle."""
from hashlib import sha256
import inspect
from pathlib import Path


HERE = Path(__file__).resolve()
ORIGINAL = HERE.with_name('contact_H020_soft_sync_H080_soft_free_chronological_source_resume_4f20805d.py')
ORIGINAL_SHA = 'c6f375016579bbd51c92db52aeaa517e52a885686484c6979d6bc173c4f11ea3'
MATRIX = HERE.with_name('contact_639_previous_accepted_G5_material_4f20805d.py')
MATRIX_SHA = 'ce53d910fc058e14a5c025b76ae781423334eae7ed8ab1df36583eab53af8630'


def execute_with_previous_material(shared, args, receiving, owner, physical, profile, target):
    """Install only after the original owner's frozen numerical modules have been resolved."""
    source = inspect.getsource(shared.execute)
    anchor = '            original=events.advance'
    if source.count(anchor) != 1:
        raise RuntimeError('Different chronological binding')
    source = source.replace(anchor,
        '            from contact_639_previous_accepted_G5_material_4f20805d import install as install_material\n'
        '            install_material(stack)\n'+anchor)
    namespace = dict(shared.execute.__globals__)
    exec(compile(source, str(HERE)+'::chronological_binding', 'exec'), namespace)
    return namespace['execute'](args, receiving, owner, physical, profile, target)


def main():
    code = ORIGINAL.read_bytes()
    if sha256(code).hexdigest() != ORIGINAL_SHA or sha256(MATRIX.read_bytes()).hexdigest() != MATRIX_SHA:
        raise RuntimeError('Different registered continuation or retained-matrix adapter')
    text = code.decode('utf8')
    call = 'return shared.execute(a,receiving,owner,physical,profile,target)'
    if text.count(call) != 1:
        raise RuntimeError('Different numerical entry')
    text = text.replace(call,'return execute_with_previous_material(shared,a,receiving,owner,physical,profile,target)')
    # The original H080 probe starts its numerical child using __file__. Keep this
    # wrapper as that entry and as the future continuation's execution identity.
    namespace = dict(__name__='__main__', __file__=str(HERE), execute_with_previous_material=execute_with_previous_material)
    exec(compile(text, str(HERE)+'::registered_compliant_history', 'exec'), namespace)


if __name__ == '__main__':
    main()
