"""Read the continued low well and H080 positive fields with their original material records."""
import argparse
from pathlib import Path
from unittest.mock import patch

import read_H010_4035_well_and_H080_resumed_positive_fields_from_their_archives_4f20805d as previous
import read_H040_resumed_positive_controls_and_H020_resumed_60_intermediate_field_4f20805d as checkpoints

low, require = previous.low, previous.require
translate = checkpoints.search.translate
original_low, original_thick = low.read, previous.read_thicker


def same_embedded_work(new, old):
    if set(new) != {'G3','G5_even'} or set(old) != set(new):
        return False
    for key in new:
        a, b = dict(new[key]), dict(old[key])
        recomputed = a.pop('full_natural_HVP_relative')
        stored = b.pop('full_natural_HVP_relative')
        if a != b:
            return False
        if key == 'G3':
            # The native operator checks the two actual HVP relative residuals against 2e-8.
            for values in (recomputed, stored):
                if len(values) != 2 or not all(0 <= r <= 2e-8 for r in values):
                    return False
        elif recomputed is not None or stored is not None:
            return False
    return True


def low_well(a, p):
    read = translate(original_low, [
        ("original['actual_embedded_work']==earlier['actual_embedded_work']",
         "same_embedded_work(original['actual_embedded_work'],earlier['actual_embedded_work'])"),
    ], same_embedded_work=same_embedded_work)
    read(a,p)


def thicker(a,p,tmp):
    selection = previous.thick.peak.inputs.document(a,p['producer_request'])
    def retained(z, name, digest):
        return checkpoints.old_checkpoint(z, selection['archive'], name, digest, tmp)
    block = translate(previous.read_block, [
        ("thick.arrays(z,prior['current']['member']['member'],prior['current']['member']['sha256'])",
         "retained(z,prior['current']['member']['member'],prior['current']['member']['sha256'])"),
    ], retained=retained)
    with patch.object(previous,'read_block',block):
        return original_thick(a,p,tmp)


def main(a, p):
    require(all(previous.thick.peak.radial.sha(previous.thick.thin.original.BASE / key)==digest
                for key,digest in p['reader_operators'].items()), 'Different original material receivers')
    with patch.object(low,'read',low_well),patch.object(previous,'read_thicker',thicker):
        previous.main(a,p)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('grid-dir','out','request'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args=parser.parse_args()
    main(args,previous.thick.thin.original.registered([str(args.request),args.request_sha]))
