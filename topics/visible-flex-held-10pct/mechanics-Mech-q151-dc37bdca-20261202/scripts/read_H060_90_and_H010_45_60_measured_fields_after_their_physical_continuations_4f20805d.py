"""Collect the three completed material continuation archives under their original body and angle."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from inspect_registered_location_files_and_current_relative_references_4f20805d import audit

import read_H010_45_and_60_resumed_intermediate_material_controls_4f20805d as intermediate
import read_H060_resumed_full_amplitude_from_its_original_material_source_fields_4f20805d as endpoint


def verified(path,sha):
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=sha:
        raise ValueError('Different registered source '+str(path))
    return data


def run(args):
    source=json.loads(verified(args.request,args.request_sha))
    base=endpoint.prior.thin.original.BASE
    for module,spec in ((endpoint,source['endpoint_reader']),(intermediate,source['intermediate_reader'])):
        if Path(module.__file__).resolve()!=(base/spec[0]).resolve():
            raise ValueError('Different archive reader')
        verified(base/spec[0],spec[1])
    expected=['H060_90','H010_45','H010_60']
    if list(source['cases'])!=expected:
        raise ValueError('Different material controls or case order')
    args.out.mkdir(parents=True,exist_ok=True)
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    records={}
    errors=[]
    for label,spec in source['cases'].items():
        case=SimpleNamespace(out=args.out/label,grid_dir=args.grid_dir/label,request=Path(spec[0]),request_sha=spec[1],base=base)
        case.out.mkdir(parents=True,exist_ok=True)
        case.grid_dir.mkdir(parents=True,exist_ok=True)
        try:
            plan=json.loads(verified(base/case.request,case.request_sha))
            if label=='H060_90':
                expected_case='H060-90-full-amplitude-from-its-original-complete-material-sources'
                if plan['physical_job']['name']!=expected_case:
                    raise ValueError('Different 90 degree physical archive')
                endpoint.main(case)
            else:
                if plan['degree']!=int(label.split('_')[1]):
                    raise ValueError('Different fixed angle for intermediate fields')
                intermediate.run(case,plan)
        except Exception as exc:
            errors.append(label)
            endpoint.prior.save(case.out/'reader_stop.json',dict(type=type(exc).__name__,message=str(exc)))
        members={}
        for path in sorted(case.out.rglob('*.json')):
            data=path.read_bytes()
            members[path.relative_to(case.out).as_posix()]=dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
        records[label]=dict(registration=spec,reader_completed=label not in errors,ordinary_json=members)
        endpoint.prior.save(args.out/'three_original_material_continuation_receipts.json',
                            dict(cases=records,scientific_archive_errors=errors,new_material_integrations=0,new_equilibria=0))
    if errors:
        raise RuntimeError('Archive reader stopped for '+', '.join(errors))
    audit(args.out)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('request','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    run(parser.parse_args())
