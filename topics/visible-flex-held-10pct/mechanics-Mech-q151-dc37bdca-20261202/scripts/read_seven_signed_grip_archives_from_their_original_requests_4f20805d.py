"""Read the seven source archives from the two signed original requests."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace

import read_H080_soft_sync_two_hand_releases_and_H020_free_actual_stops_4f20805d as four
import read_three_223_234_grip_archives_with_their_actual_stops_4f20805d as three


def main(a):
    request=four.signed([str(a.plan),a.plan_sha256])
    readers={'two_releases_two_histories':four,'three_grip_histories':three}
    for item in request['runs']:
        module=readers[item['group']]
        spec,checksum=item['plan']
        four.require(Path(module.__file__).name==item['script'][0] and
                     sha256(Path(module.__file__).read_bytes()).hexdigest()==item['script'][1],
                     'Different already registered archive reader')
        # The signed reader accepts a path string. It resolves this string against its own project root.
        module.main(SimpleNamespace(plan=spec,plan_sha256=checksum,grid_dir=a.grid_dir,out=a.out/item['group']))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
