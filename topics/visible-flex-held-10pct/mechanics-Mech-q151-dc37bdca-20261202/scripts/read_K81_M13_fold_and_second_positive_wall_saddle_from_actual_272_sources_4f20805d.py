"""Read the K81 M13 fold and the resumed M13 saddle at the second thickness from their own archives."""
import argparse
import traceback
from copy import copy
from pathlib import Path

import read_a30_K81_M13_measured_fold_and_native_frame_in_the_same_archive_4f20805d as fold
import read_a90_M13_second_wall_saddle_after_its_measured_537_G5_sources_4f20805d as wall


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=fold.signed.read_registered([a.registration,a.sha256])
    a.out.mkdir(parents=True,exist_ok=True)
    summary={}
    for key,reader in (('a30',fold),('a90',wall)):
        args=copy(a)
        args.out=a.out/key
        args.grid_dir=a.grid_dir/key
        source=p[key]
        try:
            fold.archive.original(Path(reader.__file__),p['readers'][key])
            if key=='a30':
                fold.archive.original(Path(fold.retained.__file__),source['retained_fold_reader'])
            value=reader.run(args,source)
            summary[key]=dict(success=True,archive_id=source['archive_id'],status=value.get('status'),
                source_files=sorted(v.relative_to(args.out).as_posix() for v in args.out.rglob('*.json')))
        except Exception as exc:
            summary[key]=dict(success=False,archive_id=source['archive_id'],error=repr(exc),traceback=traceback.format_exc())
        fold.archive.save(a.out/'measured_fold_and_two_thickness_sources.json',summary)
    fold.require(all(row['success'] for row in summary.values()),'See the original retained source records')


if __name__=='__main__':
    main()
