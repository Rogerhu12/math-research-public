"""Receive the new M15 saddle archive with the previously verified minimum at the same thickness."""
import argparse
from pathlib import Path
from unittest.mock import patch

import read_a30_K81_M15_two_connected_roles_and_same_thickness_signed_barrier_after_the_measured_common_section_4f20805d as pair


def receive(args):
    request = pair.signed([str(args.request), args.request_sha])
    pair.common.source.original(Path(pair.__file__), request['reader'][1])
    cached = request['received_minimum']
    summary = pair.signed(cached['summary'])
    well = pair.signed(cached['trace'])
    previous = summary['roles']['minimum']
    source = previous['source']
    leaf = pair.common.prior.BASE / cached['trace'][0]
    pair.require(source == dict(file=leaf.name, bytes=leaf.stat().st_size, sha256=cached['trace'][1]) and
                 summary['accepted_minimum'] == well['accepted_root'] and
                 previous['status'] == well['status'] == 'measured_connected_root' and
                 previous['archive'] == well['archive'] and summary['common'] == request['common'] and
                 summary['original_M13_pair'] == request['original_pair'] and
                 (summary['degree'], summary['h_mm'], summary['K'], summary['M']) == (30,.00365,81,15),
                 'Different accepted minimum or same-wall comparison')
    archive = request['roles']['saddle']['archive']
    pair.require(request['roles']['minimum']['archive'] is None and archive is not None and
                 all(archive[k] == v for k,v in request['expected_saddle'].items()),
                 'Different independent saddle job or a redundant minimum archive')
    read_role = pair.one_role

    def measured_role(a,p,role,base,old,folder):
        registered = read_role(a,p,role,base,old,folder)
        if role == 'saddle':
            return registered
        pair.require(registered['status'] == 'archive not bound' and
                     all(registered[k] == well[k] for k in
                         ('role','request','contract','common_M15_G5','guide_M13_G5')),
                     'Different measured common state, connected guide or role')
        return well

    write_document = pair.write

    def write_or_reference(path, data):
        if path == args.out / 'minimum_M15_source_and_trace.json':
            pair.require(data == well, 'Received minimum differs from its signed trace')
            return dict(commit=cached['commit'], path=cached['trace'][0],
                        bytes=source['bytes'], sha256=source['sha256'])
        return write_document(path, data)

    with patch.object(pair, 'one_role', measured_role), patch.object(pair, 'write', write_or_reference):
        pair.receive(args)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','request'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    args=cli.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    receive(args)
