"""Read the original zero-amplitude history and both 30-degree neighboring walls sequentially."""
import argparse
from copy import copy
from hashlib import sha256
import json
from pathlib import Path
import traceback

import read_H060_common_zero_original_measured_field_4f20805d as zero
import read_a30_K81_two_measured_neighbor_walls_and_conditional_flanks_4f20805d as thirty


CASES = (
    ('H060_zero',zero,'H060_common_zero_original_measured_state_and_source_progress.json'),
    ('a30_thicker',thirty,'actual_a30_K81_neighbor_wall_and_flank_fields.json'),
    ('a30_thinner',thirty,'actual_a30_K81_neighbor_wall_and_flank_fields.json'),
)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    args=parser.parse_args()
    registrations=thirty.wall.registered([args.registration,args.sha256])
    reports={}
    failures=[]
    for name,reader,filename in CASES:
        child=copy(args)
        child.out=args.out/name
        child.grid_dir=args.grid_dir/name
        child.out.mkdir(parents=True,exist_ok=True)
        child.grid_dir.mkdir(parents=True,exist_ok=True)
        record=registrations[name]
        try:
            entry=Path(reader.__file__)
            thirty.require(entry.name==Path(record['entry'][0]).name and
                           sha256(entry.read_bytes()).hexdigest()==record['entry'][1],'Changed original source reader')
            registration=thirty.wall.registered(record['registration'])
            reader.run(child,registration)
            output=child.out/filename
            raw=output.read_bytes()
            reports[name]=dict(member=output.relative_to(args.out).as_posix(),bytes=len(raw),
                               sha256=sha256(raw).hexdigest(),archive_id=registration['archive_id'],
                               archive_sha256=registration['archive_sha256'],status=json.loads(raw).get('status'))
        except Exception as exc:
            failures.append(name)
            error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
            thirty.wall.archived.save(child.out/'original_read_failure.json',error)
            reports[name]=dict(status='read_failure',failure=str(exc))
        thirty.wall.archived.save(args.out/'three_original_numerical_readbacks.json',reports)
    if failures:
        raise RuntimeError('Archive readback failed for '+', '.join(failures))


if __name__=='__main__':
    main()
