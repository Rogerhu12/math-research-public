"""Resume the 0.4 mm fixed/free or 0.8 mm compliant/synchronous history from its own measured state."""
import argparse
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H040_fixed_free_H080_soft_sync_archived_first_return_4f20805d as previous


HERE = Path(__file__).resolve()
ORIGINAL = '9d1cb198e32b18155365a97cec3ab3fe4944cc3621091da487a27a149e4a1b68'
SYNCHRONOUS_PROFILE_REQUEST = (
    'parameters/contact_H080_soft_sync_actual_first_return_measured_resume_4f20805d.json',
    '6dc4e843e662a366c41d95cfaa8f33283d1416c9b86e45a8155238ca29922a9d',
)
HELPERS = {
    'contact_639_previous_accepted_G5_material_4f20805d.py': 'ce53d910fc058e14a5c025b76ae781423334eae7ed8ab1df36583eab53af8630',
    'contact_639_ordinary_spring_search_at_fixed_field_4f20805d.py': 'ada87b16780766df392e7eb3148f2b45ec2ef08582a5875ac8c75bff3678a631',
    'contact_639_retained_cartesian_cross_adjoint_4f20805d.py': '6337a1798c205d527392435b56f6b475ce00179ea98ae6c827cd545d0b1c731f',
    'contact_639_measured_material_search_call_times_4f20805d.py': 'e7ad76c7eaf861ab6eb4c26ef91fa7b7bea15e036660dfa7d68cc0a553c44be5',
}


def install_search(stack, args, registration):
    from contact_639_previous_accepted_G5_material_4f20805d import install as carry
    from contact_639_ordinary_spring_search_at_fixed_field_4f20805d import install as springs
    from contact_639_retained_cartesian_cross_adjoint_4f20805d import install as retained
    from contact_639_measured_material_search_call_times_4f20805d import install as timing

    model = registration['physical_model']
    carry(stack)
    if model['spring_coordinates'] == 2:
        springs(stack)
    retained(stack, args.out)
    timing(stack, args.out)


def execute(shared, args, receiving, owner, physical, profile, target):
    # The original source modules and the historical material frame are already bound at this site.
    anchor = '                from contact_parent_stream_rule_4f20805d import StreamedShell'
    method = previous.changed(shared.execute, [(anchor, anchor+'\n                install_search(stack,a,reg)')],
                              install_search=install_search)
    return method(args, receiving, owner, physical, profile, target)


def prepare_synchronous():
    # The immutable 38-band registration uses its own original source request.
    # The held path's new parent is the separate, later archive passed to previous.restore.
    anchor = '        path, value=receiving[key]'
    return previous.changed(previous.continue_synchronous, [(anchor,
        "        path, value=original_profile if dest=='resume' else receiving[key]")],
        original_profile=SYNCHRONOUS_PROFILE_REQUEST)


def run(args):
    previous.check(previous.digest(previous.__file__) == ORIGINAL and
                   previous.digest(previous.shared.__file__) == previous.SHARED_SHA and
                   all(previous.digest(HERE.with_name(name)) == sha for name,sha in HELPERS.items()) and
                   previous.digest(args.resume) == args.resume_sha256,
                   'Different measured continuation, source search, or archive registration')
    document = json.loads(args.resume.read_bytes())
    model = document['physical_model']
    fixtures = {previous.FIXED: ('H040-fixed-free',633,0),
                previous.SYNCHRONOUS: ('H080-compliant-sync',632,2)}
    actual = model['fixture'],document['allowed_shell'],document['spring_coordinates']
    previous.check(fixtures.get(document['owner_module']) == actual and
                   model['spring_coordinates'] == actual[2] and model['source_rule'] == 'g5t512' and
                   model['A'] == document['control_rows_sha256'] and model['W'] == document['allowed_frame_sha256'] and
                   document['archive_bytes'] == document['zip_bytes'] and
                   document['producer_entry'][1] in (ORIGINAL, previous.digest(HERE)),
                   'Different receiving fixture, quadrature, or actual numerical producer')
    with patch.object(previous.carry,'execute_with_previous_material',execute), \
         patch.object(previous,'continue_synchronous',prepare_synchronous()):
        return previous.run(args)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','resume','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,choices=range(145),default=144)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        previous.shared.save(args.out/'failure_chronological_archive.json',dict(
            type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
