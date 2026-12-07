"""Receive the stop, last stage and saved work of the three-column 90-degree calculation."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import publish_original_small_numerical_documents_from_completed_298_readers_4f20805d as ordinary


def receive(args):
    signed = ordinary.original.previous.signed
    plan = signed([str(args.plan), args.plan_sha256])
    arc = plan['archive']
    original = signed(plan['original_plan'])
    job = signed(plan['original_job'])
    entry, entry_sha = plan['original_entry']
    base = Path(__file__).resolve().parents[1]
    ordinary.require(ordinary.digest((base / entry).read_bytes()) == entry_sha and
                     Path(entry).name == job['script'] and
                     job['args'][job['args'].index('--plan')+1] == '{task}/'+plan['original_plan'][0] and
                     job['args'][job['args'].index('--plan-sha256')+1] == plan['original_plan'][1] and
                     arc['archive_name'] == 'q151-extension-%s-1-%s' % (arc['run_id'], job['name']),
                     'Different original three-column calculation')
    args.out.mkdir(parents=True, exist_ok=True)
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    copies, groups, absent = {}, {}, []
    def copy_document(z, name):
        body, doc = ordinary.document(z, name)
        ordinary.save(args.out / name, body)
        copies[name] = {'bytes': len(body), 'sha256': ordinary.digest(body)}
        return doc

    with TemporaryDirectory(dir=args.grid_dir) as tmp:
        path = Path(tmp)/'original.zip'
        ordinary.original.source.archive.archive_download(arc, path)
        with ZipFile(path) as z:
            names = set(z.namelist())
            ordinary.require(len(names) == len(z.namelist()), 'Duplicate original member')
            for name in plan['original_documents']:
                if name in names:
                    copy_document(z, name)
                else:
                    absent.append(name)
            for folder, keys in plan['work_directories'].items():
                name = folder+'/identity.json'
                doc = copy_document(z, name) if name in names else None
                group = {'identity': copies.get(name), 'parent_matches': None, 'arrays': {}}
                if doc is not None:
                    owner = doc['owner']
                    group['parent_matches'] = all(owner.get(k) == original[v] for k, v in
                            [('parent_endpoint','endpoint'), ('x','x'), ('d','d'), ('operator','operator'),
                             ('actual','received')]) and owner.get('plan') == plan['original_plan'][1]
                for key in keys:
                    suffix = 'reference_arrays/'+key+'.npz'
                    member = folder+'/'+suffix
                    reg = None if doc is None else doc['arrays'].get(key)
                    detail = {'member': member, 'present': member in names, 'registered': reg}
                    if member in names:
                        body = z.read(member)
                        digest = ordinary.digest(body)
                        detail.update(bytes=len(body), sha256=digest, matches_registered_file=
                                      None if reg is None else
                                      (reg['path'] == suffix and reg['npz_sha256'] == digest))
                    group['arrays'][key] = detail
                groups[folder] = group
    receipt = dict(archive=arc, original_plan=plan['original_plan'], original_job=plan['original_job'],
                   original_entry=plan['original_entry'], original_documents=copies, absent_documents=absent,
                   saved_work=groups, new_material_integrations=0, new_equilibria=0)
    body = json.dumps(receipt, separators=(',', ':'), allow_nan=False).encode()+b'\n'
    ordinary.require(len(body) < ordinary.LIMIT, 'Oversized original member list')
    ordinary.save(args.out/'original_H080_soft_sync90_three_column_stop_and_saved_work.json', body)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'out', 'grid-dir'):
        cli.add_argument('--'+key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    receive(cli.parse_args())
