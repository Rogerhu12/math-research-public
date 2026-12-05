"""Continue the two measured hand histories with their original quadrature profiles."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch

import contact_H020_fixed_sync_H040_soft_free_measured_first_return_after_own_weights_4f20805d as original
import contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d as search


HERE = Path(__file__).resolve()
BASELINE = '9796a7270923337fd93032133cbbdc01b5ea2e5e70ca4a82e514f783c49d628d'
SEARCH = '18a484e73b41ff00d60da960733e010dce0394c464f250d43b832000fc127c9e'
PROFILE = {
    'contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d': (
        'parameters/contact_H020_fixed_sync_actual_first_return_measured_resume_4f20805d.json',
        'b876b842395aaf203cc84c469666e37437e184804ffe5076c7a086e10a980d10'),
    'contact_H040_soft_free_A_original_penalty_repr_4f20805d': (
        'parameters/contact_H040_soft_free_actual_first_return_measured_resume_4f20805d.json',
        '59af92848ea329ac0dd638582793740a6bdb21cd0397d39dffcc45247dbfc786'),
}


def run(args):
    check,digest = original.check,original.digest
    check(digest(original.__file__) == BASELINE and digest(search.__file__) == SEARCH and
          digest(original.archives.__file__) == search.ORIGINAL and
          all(digest(HERE.with_name(name)) == value for name,value in search.HELPERS.items()) and
          digest(args.resume) == args.resume_sha256, 'Different continuation, search helper or request')
    reg=json.loads(args.resume.read_bytes())
    owner=reg['owner_module']
    source,value=reg['producer_entry']
    allowed={'scripts/'+Path(original.__file__).name: BASELINE, 'scripts/'+HERE.name: digest(HERE)}
    check(owner in PROFILE and allowed.get(source)==value and reg['zip_bytes']==reg['archive_bytes'] and
          reg['physical_model']['A']==reg['control_rows_sha256'] and
          reg['physical_model']['W']==reg['allowed_frame_sha256'],
          'Different receiving archive, producer or allowed coordinates')
    edits=[
        ("digest(old.__file__) == old_hash == reg['producer_entry'][1]","digest(old.__file__) == old_hash"),
        ("        n,value = reg[source]","        n,value = profile_request[owner_name] if key=='resume' else reg[source]"),
        ("args.resume_sha256 == reg['producer_request'][1]","args.resume_sha256 == profile_request[owner_name][1]"),
    ]
    # The old source program receives its original quadrature proof. Its completed
    # handoff restores the later whole archive and checks the latest measured field.
    method=original.archives.changed(original.run,edits,profile_request=PROFILE)
    with patch.object(original.archives.carry,'execute_with_previous_material',search.execute):
        return method(args)


if __name__=='__main__':
    import traceback
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','registration','resume'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('registration','resume'):
        parser.add_argument('--'+key+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        original.archives.shared.save(args.out/'failure_measured_archive.json',dict(
            type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
