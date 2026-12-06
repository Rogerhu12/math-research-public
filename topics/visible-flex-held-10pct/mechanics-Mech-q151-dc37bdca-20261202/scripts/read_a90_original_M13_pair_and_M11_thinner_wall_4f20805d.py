"""Read two original 90-degree archives sequentially and preserve each independent outcome."""
import argparse
import json
from pathlib import Path
import traceback

import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as pair
import read_a90_M11_actual_thinner_neighbor_wall_and_conditional_flanks_4f20805d as wall


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=pair.read_registered([a.registration,a.sha256])
    a.out.mkdir(parents=True,exist_ok=True)
    summary={}
    for role,mod in (('M13',pair),('M11_thinner',wall)):
        reg=p[role]
        try:
            pair.original.original(pair.BASE/reg['entry'][0],reg['entry'][1])
            plan=pair.read_registered(reg['plan'])
            result=mod.run(a,plan)
            summary[role]=dict(archive_id=plan['archive_id'],archive_sha256=plan['archive_sha256'],status=result['status'])
        except Exception as exc:
            summary[role]=dict(error=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-2800:])
        pair.original.save(a.out/'two_readbacks.json',summary)
    if any('error' in row for row in summary.values()):
        raise RuntimeError('Original-archive readback failure; see two_readbacks.json')


if __name__=='__main__':
    main()
