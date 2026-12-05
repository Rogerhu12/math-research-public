"""Resume the three 639-coordinate held histories from their own accepted material states."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch

import contact_H020_free_H080_fixed_sync_measured_archive_continuation_4f20805d as previous
import contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d as search


HERE = Path(__file__).resolve()
BASELINE = '40ecb45070b609d4394c76a0daae2e260071466ca892627ca57a35add355eebe'
SEARCH = '18a484e73b41ff00d60da960733e010dce0394c464f250d43b832000fc127c9e'


def run(args):
    check, digest = previous.check, previous.digest
    check(digest(previous.__file__) == BASELINE and digest(search.__file__) == SEARCH and
          digest(previous.archived.__file__) == search.ORIGINAL and
          all(digest(HERE.with_name(name)) == value for name, value in search.HELPERS.items()) and
          digest(args.resume) == args.resume_sha256, 'Different continuation or search source')
    reg = json.loads(args.resume.read_bytes())
    source_path, source_sha = reg['producer_entry']
    expected = {'scripts/'+Path(previous.__file__).name: BASELINE, 'scripts/'+HERE.name: digest(HERE)}
    model = reg['physical_model']
    check(expected.get(source_path) == source_sha and reg['owner_module'] == previous.OWNER and
          reg['archive_bytes'] == reg['zip_bytes'] and model['source_rule'] == 'g5t512' and
          model['A'] == reg['control_rows_sha256'] and model['W'] == reg['allowed_frame_sha256'] and
          model['spring_coordinates'] == reg['spring_coordinates'],
          'Different archive producer, material quadrature or control frame')
    # The donor implementation only reads SOURCE_SHA to validate the producing program.
    # Its full fixture, original reference, archive and same-field force checks run unchanged.
    with patch.object(previous, 'SOURCE_SHA', source_sha), \
         patch.object(previous.archived.carry, 'execute_with_previous_material', search.execute):
        return previous.main(args)


if __name__ == '__main__':
    import traceback
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','registration','resume'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        previous.archived.shared.save(args.out/'failure_measured_archive.json',dict(
            type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
