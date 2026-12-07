"""Continue the measured G5/8192 integral for the spring-held 270-degree field."""
import argparse
from copy import copy
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d as owner

check = owner.check
common = owner.common
STOP = 'failure_2447_independent_material_sources.json'


def restore_member(archive, folder, reference, continuing_tiles=None):
    name, size, digest = reference[:3]
    check(archive.getinfo(name).file_size == size, 'Different member length: '+name)
    data = common.extract(archive, None, name, digest)
    path = folder / name
    if path.is_file():
        if owner.digest(path) == digest:
            return
        check(continuing_tiles is not None, 'Different existing completed source: '+name)
        with owner.np.load(BytesIO(data), allow_pickle=False) as original:
            identity = json.loads(original['metadata'].item())['identity']
        with owner.np.load(path, allow_pickle=False) as saved:
            state = json.loads(saved['metadata'].item())
            arrays = [saved[k] for k in ('sums','gradient','peaks')]
            check(state['identity'] == identity and state['payload'] == [owner.raw(v) for v in arrays]
                  and type(state['next_tile']) is int
                  and continuing_tiles['done'] < state['next_tile'] <= continuing_tiles['total'],
                  'Different local material field, rule or cursor')
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix+'.restore')
    temporary.write_bytes(data)
    temporary.replace(path)


def restore_measured(a, plan, registered, original, proof):
    import read_H040_soft_free270_2447_measured_independent_material_rules_and_actual_angular_face_grid_4f20805d as reader
    check(owner.digest(Path(reader.__file__)) == plan['reader'][1] and
          owner.digest(Path(reader.stored.__file__)) == registered['numerical_reader'][1],
          'Different independent archive readers')
    arc = registered['archive']
    check(arc == proof['original_archive'] and registered['worker'] == proof['worker'] and
          registered['parameters'] == proof['plan'] and original['endpoint'] == proof['incoming_endpoint'],
          'Different material source, plan or original endpoint')
    with TemporaryDirectory(dir=a.grid_dir) as scratch:
        scratch = Path(scratch)
        path = scratch/'actual_319.zip'
        common.download(arc, path)
        check(path.stat().st_size == arc['archive_bytes'] and owner.digest(path) == arc['archive_sha256'],
              'Different 319 source archive')
        with ZipFile(path) as archive:
            received = dict(original_archive=arc, worker=registered['worker'], plan=registered['parameters'],
                            new_equilibria=0, new_integrations=0, new_path_controls=0)
            reader.receive(reader.stored.Members(archive), original, registered, registered['parameters'][1], received, scratch)
            check(received == proof and received['actual_stops'][STOP]['stop']['type'] == 'TimeoutError',
                  'Different measured material archive or original stop')
            current = received['initial_field']
            state = received['accepted_field']
            key = (current['x'], current['d'])
            rows = received['measured_material_cursors']
            check(len(rows) == 2 and {(r['x'],r['d']) for r in rows} == {key} and
                  (state['x'],state['d']) == key and not state['history'] and state['state'] is None and
                  set(current['verified_sources']) == {'g5t4096','g3t4096'} and
                  set(current['face_grids']) == {'48x512','48x1024','comparison'} and
                  received['correction_source'] is None, 'Different accepted field or completed sources')
            by_rule = {r['rule']: r for r in rows}
            coarse, fine = by_rule['g3t4096'], by_rule['g5t8192']
            t3, t5 = coarse['tiles'], fine['tiles']
            check((t3['done'],t3['total'],t5['done'],t5['total'],t5['remaining']) == (1308,1308,1443,2218,775)
                  and coarse['stationary'] and len(coarse['forces']) == 2 and 'observed' not in fine,
                  'Different material quadrature progress')
            for ref in (t3['member'], coarse['observed'], *coarse['forces']):
                restore_member(archive, a.out, ref)
            restore_member(archive, a.out, t5['member'], t5)
    owner.save(a.out/'received_2447_source_at_1443_tiles.json',
               dict(archive=arc, measured=plan['measured'], field=list(key), model=proof['model'],
                    completed_g3=t3, incoming_g5=t5, earlier_stop=received['actual_stops'][STOP]['source'],
                    signed_faces=received['original_document'], face_grids=[[48,512],[48,1024]]))


def run(a):
    plan = common.signed([str(a.plan),a.plan_sha256])
    registered = common.signed(plan['reader_plan'])
    proof = common.signed(plan['measured'])
    check(owner.HERE == (owner.BASE/registered['worker'][0]).resolve() and
          owner.digest(owner.HERE) == registered['worker'][1], 'Different original 2447-space physical entry')
    original = common.signed(registered['parameters'])
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    apply_original_restore = owner.restore

    def restore(args, physical):
        check(physical == original, 'Changed original material plan')
        restore_measured(args, plan, registered, physical, proof)
        apply_original_restore(args, physical)

    # Only the measured initial field may reuse the two signed face grids.
    old = '    read_faces(x0,d0)\n    initial=read_sources(x0,d0)'
    new = """    ident = raw(x0)+'_'+raw(d0)
    check(ident==measured_key and ctrl.operator_identity==measured_model['operator'] and
          (raw(ctrl.A),raw(ctrl.W),raw(ctrl.shell._reference))==
          (measured_model['A'],measured_model['W'],measured_model['H0']), 'Different measured face field')
    result['faces'][ident]=measured_faces
    save(output,result)
""" + old
    initial = proof['initial_field']
    assess = common.replace(owner.assess,old,new,measured_key=initial['x']+'_'+initial['d'],
                            measured_model=proof['model'], measured_faces=initial['face_grids'])
    child = copy(a)
    child.plan = owner.BASE/registered['parameters'][0]
    child.plan_sha256 = registered['parameters'][1]
    with patch.object(owner,'restore',restore), patch.object(owner,'assess',assess):
        return owner.run(child)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume',type=Path)
    cli.add_argument('--resume-sha256')
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args = cli.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        owner.save(args.out/STOP, dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
