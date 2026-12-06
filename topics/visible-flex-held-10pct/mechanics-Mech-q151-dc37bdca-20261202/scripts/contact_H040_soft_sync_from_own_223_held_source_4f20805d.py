"""Resolve the H.4 soft synchronous grip from its 223 material archive before resuming its original history."""
import argparse
from pathlib import Path
import sys
from unittest.mock import patch

import contact_four_actual_223_archives_to_first_return_4f20805d as archived
import contact_H040_soft_sync_639_current_G5_from_registered_quadratures_4f20805d as original


DIRECT = 'contact_H040_soft_sync_639_current_G5_from_registered_quadratures_4f20805d.py'
SOURCE = 'e96c8538548e50391d73ca732b2f89646a7de962a71e6f63c24a93124b523ba1'


def run(a):
    archived.check(archived.digest(Path(archived.__file__).read_bytes()) ==
                   'b76fb8f40b842a0592d6927ca11b3fb4868906899b6fe62c03866cdcfd12a1d9',
                   'Different original held-archive reader')
    previous = original.run

    def continue_original(args):
        argv = list(sys.argv)
        argv[argv.index('--resume')+1] = str(args.resume)
        argv[argv.index('--resume-sha256')+1] = args.resume_sha256
        with patch.object(sys,'argv',argv):
            return previous(args)

    with patch.dict(archived.FILES,{DIRECT:(SOURCE,DIRECT,SOURCE,'run')},clear=True), \
         patch.object(original,'run',continue_original):
        return archived.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','resume','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    args.plan=None
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        import json
        import traceback
        args.out.mkdir(parents=True,exist_ok=True)
        (args.out/'failure_original_archive.json').write_text(json.dumps(dict(type=type(exc).__name__,
            error=str(exc),trace=traceback.format_exc()[-6000:]),indent=2)+'\n')
        raise
