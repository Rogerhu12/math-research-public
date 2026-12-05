"""Follow the next real H4 fixed/synchronous arc with its original two contact quadratures."""
from pathlib import Path
import json
from unittest.mock import patch

import contact_H040_fixed_sync_from_measured_source_and_own_two_pad_rules_4f20805d as previous
import contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d as search


HERE = Path(__file__).resolve()
PRODUCER = 'f4b063d216c935b285adbecd148f3205328a0568b7207ff9df5cb6b44ecbacb3'
SEARCH = '18a484e73b41ff00d60da960733e010dce0394c464f250d43b832000fc127c9e'


def main(args):
    archived = previous.archived
    check, digest = archived.check, archived.digest
    check(digest(previous.__file__) == PRODUCER and digest(search.__file__) == SEARCH
          and digest(archived.__file__) == search.ORIGINAL and
          all(digest(HERE.with_name(n)) == v for n,v in search.HELPERS.items()) and
          digest(args.resume) == args.resume_sha256, 'Different measured H4 source or search procedure')
    reg = json.loads(args.resume.read_bytes())
    source, value = reg['producer_entry']
    accepted = {'scripts/'+Path(previous.__file__).name:PRODUCER,'scripts/'+HERE.name:digest(HERE)}
    check(accepted.get(source) == value and reg['archive_bytes'] == reg['zip_bytes'] and
          reg['physical_model']['A'] == reg['control_rows_sha256'] and
          reg['physical_model']['W'] == reg['allowed_frame_sha256'],
          'Different receiving entry, archive or physical controls')
    # Keep the original pad geometry, coefficient owner and every original history gate.
    run = archived.changed(previous.main, [
        ("reg['producer_entry'][1] == '5aae79e0f7b402b1886d3807a0b6878254c2e71421a717d337eb223b81b8f481'",
         "reg['producer_entry'][1] == current_source")], current_source=value)
    with patch.object(archived.carry,'execute_with_previous_material',search.execute):
        return run(args)


if __name__ == '__main__':
    import argparse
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
        main(args)
    except Exception as err:
        previous.archived.shared.save(args.out/'failure_fixed_sync_archive.json',
                             dict(type=type(err).__name__,error=str(err),trace=traceback.format_exc()[-6000:]))
        raise
