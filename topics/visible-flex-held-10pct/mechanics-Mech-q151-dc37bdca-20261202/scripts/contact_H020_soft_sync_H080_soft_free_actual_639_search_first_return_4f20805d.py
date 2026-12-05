"""Continue the measured 0.2 or 0.8 mm compliant path using its own two finger travels."""
import inspect
from pathlib import Path

import contact_190_compliant_chronological_archives_to_measured_return_4f20805d as previous

HERE = Path(__file__).resolve()
ORIGINAL = '5fd926c193213feedd1af94034c71685c7f219a7eb76511787cad37816514178'
FROZEN_OWNER = 'ebae8ae6169a8fd562b79a898bf1406869a806dece93159ed7eba15bd5890e0c'
HELPERS = {
    "contact_639_previous_accepted_G5_material_4f20805d.py": "ce53d910fc058e14a5c025b76ae781423334eae7ed8ab1df36583eab53af8630",
    "contact_639_ordinary_spring_search_at_fixed_field_4f20805d.py": "ada87b16780766df392e7eb3148f2b45ec2ef08582a5875ac8c75bff3678a631",
    "contact_639_measured_material_search_call_times_4f20805d.py": "e7ad76c7eaf861ab6eb4c26ef91fa7b7bea15e036660dfa7d68cc0a553c44be5",
    "contact_639_retained_cartesian_cross_adjoint_4f20805d.py": "6337a1798c205d527392435b56f6b475ce00179ea98ae6c827cd545d0b1c731f"
}


def install_after_freeze(stack, args, reg):
    from contact_639_previous_accepted_G5_material_4f20805d import install as carry
    from contact_639_ordinary_spring_search_at_fixed_field_4f20805d import install as springs
    from contact_639_retained_cartesian_cross_adjoint_4f20805d import install as retained
    from contact_639_measured_material_search_call_times_4f20805d import install as time_sources

    model = reg['physical_model']
    allowed = {'compliant-sync': 632, 'H080-compliant-free': 633}
    previous.require(model['fixture'] in allowed and model['spring_coordinates'] == 2 and
                     model['allowed_shell'] == allowed[model['fixture']] and model['source_rule'] == 'g5t512',
                     'Different compliant physical source')
    carry(stack)
    springs(stack)
    retained(stack, args.out)
    time_sources(stack, args.out)


def execute(shared, args, receiving, owner, physical, profile, target):
    previous.require(previous.digest(Path(shared.__file__).read_bytes()) == FROZEN_OWNER,
                     'Different chronological control and source binding')
    source = inspect.getsource(shared.execute)
    anchor = '                from contact_parent_stream_rule_4f20805d import StreamedShell'
    previous.require(source.count(anchor) == 1, 'Different post-freeze numerical imports')
    source = source.replace(anchor, anchor+'\n                install_after_freeze(stack,a,reg)')
    scope = dict(shared.execute.__globals__, install_after_freeze=install_after_freeze)
    exec(compile(source, str(HERE)+'::measured_compliant_execute', 'exec'), scope)
    return scope['execute'](args, receiving, owner, physical, profile, target)


def restore(a, reg):
    physical = reg['producer_entry']
    previous.require(physical[1] in (ORIGINAL, previous.digest(HERE.read_bytes())) and
                     reg['archive_bytes'] == reg['zip_bytes'],
                     'Different original measured compliant continuation')
    previous.restore_archive(a, reg)


def main():
    retained = previous.retained
    source = retained.ORIGINAL.read_bytes()
    previous.require(previous.digest(Path(previous.__file__).read_bytes()) == ORIGINAL and
                     previous.digest(Path(retained.__file__).read_bytes()) == previous.CARRY and
                     previous.digest(source) == retained.ORIGINAL_SHA and
                     all(previous.digest(HERE.with_name(name).read_bytes()) == expected for name,expected in HELPERS.items()),
                     'Different original continuation or measured search implementation')
    edits = [('shared.restore_path=restore_path','shared.restore_path=restore'),
             ('return shared.execute(a,receiving,owner,physical,profile,target)',
              'return execute(shared,a,receiving,owner,physical,profile,target)')]
    source = source.decode('utf8')
    for old,new in edits:
        previous.require(source.count(old) == 1, 'Different chronological owner interface')
        source = source.replace(old,new)
    # Use this executable in the original free-pole numerical profile subprocess.
    scope = dict(__name__='__main__', __file__=str(HERE), restore=restore, execute=execute)
    exec(compile(source, str(HERE)+'::original_compliant_owner', 'exec'), scope)


if __name__ == '__main__':
    main()
