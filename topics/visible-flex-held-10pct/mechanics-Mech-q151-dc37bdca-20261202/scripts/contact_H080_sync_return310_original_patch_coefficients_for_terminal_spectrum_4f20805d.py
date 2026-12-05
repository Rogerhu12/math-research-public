"""Recover the measured angular fields with their original two material pressure patches."""
import argparse
from contextlib import ExitStack
from copy import deepcopy
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H080_return310_actual2048_retained_terminal_material_tangent_4f20805d as terminal
import numpy as np


HERE = Path(__file__).resolve()
PARENT = '34d6a4859d425c395d87a0ee3578c0ff98e50dcc5cae6b328d3a5b57bf8c6e89'
PRODUCER = '20103470ed38ca9e830c835e7a7352ac561071744903beba8d424ad0e89e9159'
FOOTPRINT = '5d30576c8f63d93b647ea86f4b7fbabb5c5021dc810534a1048d01b7ad0828d6'
check, digest = terminal.checked, terminal.digest


def write(path, doc):
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_suffix('.partial')
    tmp.write_text(json.dumps(doc, indent=2, allow_nan=False) + '\n')
    tmp.replace(path)


def differences(old, new, name=''):
    if isinstance(old, dict) and isinstance(new, dict):
        rows = []
        for key in sorted(old.keys() | new.keys()):
            if key in old and key in new:
                rows.extend(differences(old[key], new[key], name + '.' + key))
            else:
                rows.append(dict(field=name + '.' + key, old=old.get(key), new=new.get(key)))
        return rows
    if isinstance(old, list) and isinstance(new, list) and len(old) == len(new):
        return [r for i,(p,q) in enumerate(zip(old,new))
                for r in differences(p,q,f'{name}[{i}]')]
    if type(old) is type(new) and old == new:
        return []
    return [dict(field=name, old=old, new=new)]


def compare_patch_sets(saved, fresh):
    eps = np.finfo(float).eps
    # Dimensionless relative difference in the two covariant metric tensors,
    # including the mixed term of a nearly orthogonal material frame.
    for old,new in zip(saved.patches,fresh.patches):
        check(set(old)==set(new),'Different patch coefficient schema')
        variable = {'g_sigma_sigma','g_sigma_u','g_u_u','sigma_bound'}
        check(all(old[k]==new[k] for k in old.keys()-variable),
              'Different measured center, radius, orientation or material coordinates')
        for k in variable:
            scale = (np.sqrt(old['g_sigma_sigma']*old['g_u_u']) if k=='g_sigma_u' else abs(old[k]))
            check(np.isfinite(new[k]) and scale>0 and abs(old[k]-new[k])<=64*eps*scale,
                  'Regenerated material metric differs beyond numerical roundoff: '+k)
    probes = []
    for p in saved.patches:
        # Interior, center, near the boundary, and exterior, on both shoulder charts.
        t = np.array([-1.05,-.995,-.75,-.25,0.,.5,.91,.999,1.05])
        sigma = p['sigma0'] + p['sigma_bound']*t[:,None]
        u = p['u0'] + p['radius_mm']/np.sqrt(p['g_u_u'])*t[None,:]
        for side in (-1,1):
            lhs = saved.scalar_jets('shoulder',side*sigma,u,side)
            rhs = fresh.scalar_jets('shoulder',side*sigma,u,side)
            err = np.max(np.abs(lhs-rhs),axis=(1,2,3))
            size = np.maximum(1.,np.max(np.abs(lhs),axis=(1,2,3)))
            check(np.isfinite(err).all() and np.all(err <= 2048*eps*size),
                  'Different window displacement or first/second material derivatives')
            probes.append(dict(label=p['label'],side=side,grid=[len(t),len(t)],
                               maximum_by_derivative=err.tolist(),scales=size.tolist()))
    return probes


def run(a):
    import contact_H080_sync_return310_M24_pressure36_4f20805d as producer
    import contact_material_footprint_ritz_4f20805d as material
    check(digest(Path(terminal.__file__))==PARENT and digest(Path(producer.__file__))==PRODUCER and
          digest(Path(material.__file__))==FOOTPRINT and digest(a.patch_registration)==a.patch_registration_sha256,
          'Different material, reconstruction entry or stored-patch registration')
    reg = json.loads(a.patch_registration.read_bytes())
    frame, endpoint = reg['original_frame'], reg['terminal']
    wanted = frame['old_owner']
    check(terminal.X==endpoint['accepted_x_sha256'] and terminal.D==endpoint['accepted_d_sha256'] and
          terminal.ENDPOINT==endpoint['accepted_state_sha256'] and terminal.OPERATOR==endpoint['operator'],
          'Different 2048 terminal owner')
    root = a.grid_dir/'pressure_assembly'
    log = a.out/'pressure_patch_replay.json'
    audit = dict(failed_run=reg['failed_run'], accepted_2048_endpoint=terminal.ENDPOINT,
                 expected_owner=wanted, owner_checks={}, stage='starting original reconstruction')
    make = material.Footprints.from_pressure
    saved = producer.saved

    def registered(cls,shell,fingers,factors):
        check(len(fingers)==2 and fingers==frame['pressure_centers'] and list(factors)==frame['radius_factors'],
              'Wrong pressure patches requested by the original assembly')
        current = make(shell,fingers,factors)
        original = cls(deepcopy(wanted['patches']))
        check(len(current.patches)==len(original.patches)==2 and original.size==current.size==36,
              'Different number of physical displacement columns')
        audit.update(stage='recorded regenerated coefficients',fresh_patches=current.patches,
                     patch_differences=differences(original.patches,json.loads(json.dumps(current.patches)),'patches'))
        write(log,audit)
        for rel,key in (('screen/identity.json','screen_sha256'),('reference/identity.json','reference_sha256')):
            path = root/rel
            check(digest(path)==frame[key] and json.loads(path.read_bytes())['owner']==wanted,
                  'Different original screen or reference '+rel)
        progress = a.out/'field'/'progress.json'
        check(digest(progress)==endpoint['progress_sha256'] and
              json.loads(progress.read_bytes())['model_contract']['physical_parent']==endpoint['physical_contract'] and
              endpoint['physical_contract']['patches']==original.patches,'Different original 2048 material operator')
        audit['six_jet_checks']=compare_patch_sets(original,current)
        audit['stage']='using exact archived coefficients'
        write(log,audit)
        return original

    def checked_saved(folder,owner,compute):
        check(folder in (root/'screen',root/'reference') and (folder/'identity.json').is_file(),
              'Original pressure arrays missing')
        audit['owner_checks'][folder.name]=differences(wanted,owner,'owner')
        write(log,audit)
        check(owner==wanted,'Different archived physical parent or source rule')
        return saved(folder,owner,compute)

    with ExitStack() as stack:
        # A future budget restart may use this wrapper as the execution entry.
        # The spectrum cache still uses the original 2048 physical operator.
        stack.enter_context(patch.object(terminal,'HERE',HERE))
        stack.enter_context(patch.object(material.Footprints,'from_pressure',classmethod(registered)))
        stack.enter_context(patch.object(producer,'saved',checked_saved))
        return terminal.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out','resume','patch-registration'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('plan','resume','patch-registration'):
        parser.add_argument('--'+key+'-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        write(args.out/'failure_terminal_spectrum.json',dict(type=type(exc).__name__,message=str(exc),
              traceback=traceback.format_exc()[-4500:]))
        raise
