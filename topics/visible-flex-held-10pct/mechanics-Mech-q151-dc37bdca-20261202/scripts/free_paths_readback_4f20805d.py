"""Independent fixed-field readback of q151 free-amplitude or free-phase trajectories.

Read producer checkpoint NPZs and their ancestry, restore the original native
Ritz coordinates, and sample two new shell grids. No call to an equilibrium
optimizer is made. Partially written reports resume at completed batch boundaries.
"""
import argparse
from collections import defaultdict
from copy import copy
import csv
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

from contact_readback_4f20805d import audit_level,compare,regions,quadrature,sha
from free_shell_4f20805d import FreeShell
from q151_ritz import L,R,forms


HERE = Path(__file__).resolve().parent


def plain(obj):
    return json.dumps(obj,allow_nan=False,sort_keys=True,separators=(',',':'))


def publish(path,payload):
    data = (plain(payload)+'\n').encode()
    tmp = path.with_name(path.name+'.tmp')
    tmp.write_bytes(gzip.compress(data,mtime=0) if path.suffix=='.gz' else data)
    tmp.replace(path)


def choose_root(root, path, doc):
    sig = doc.get('checkpoint_signature','')
    tag = path.stem.removesuffix('-'+sig[:12]) if sig else path.stem
    candidates = [root/(tag+'-checkpoints')/sig[:16], root/(tag+'-checkpoints'), root/sig[:16], root]
    if sig:
        candidates += sorted(p for p in root.rglob(sig[:16]) if p.parent.name==tag+'-checkpoints')
    for p in candidates:
        if p.is_dir() and next(p.glob('*.npz'),None) is not None:
            return p
    raise ValueError(f'No checkpoint NPZs found for {tag} with signature {sig[:16]}')


def verified_rows(path,root,doc,receipt):
    expected_n = doc['n_coeff']
    fixed = doc['kind']=='amplitude'
    parents = {}
    entries = []
    outputs = receipt.get('outputs',{}) if receipt else {}
    for row in doc['states']:
        branch,idx,degree = row['branch'],int(row['index']),float(row['degree'])
        filename = f'{branch}-{degree:g}-{idx}.npz'
        p = root/filename
        with np.load(p,allow_pickle=False) as z:
            x = z['x']
            if x.shape!=(expected_n,) or not np.isfinite(x).all():
                raise ValueError(f'Incompatible coefficients: {filename}')
            if 'record' not in z or json.loads(str(z['record'].item()))!=row:
                raise ValueError(f'Checkpoint and path numerical records differ: {filename}')
            previous = None if 'parent' not in z else str(z['parent'].item())
        key = (branch,degree) if fixed else 'continuous-forward-and-return'
        initial = f'initial-{branch}-{degree:g}' if fixed else 'natural-A'
        expected = parents.get(key,initial)
        if previous is not None and previous!=expected:
            raise ValueError(f'Incorrect predecessor hash for {filename}')
        if doc.get('checkpoint_signature') and previous is None:
            raise ValueError(f'Missing signed checkpoint predecessor: {filename}')
        raw = hashlib.sha256(x.tobytes()).hexdigest()
        parents[key] = raw
        digest = sha(p)
        if outputs:
            hashes = {v['sha256'] for k,v in outputs.items() if Path(k).name==filename}
            if digest not in hashes:
                raise ValueError(f'Official receipt does not match {filename}')
        entries.append(dict(path=p,group=branch,idx=idx,degree=degree,row=row,
                            npz_sha256=digest,x_sha256=raw,parent=previous))
    if len({(e['group'],e['idx'],e['degree']) for e in entries})!=len(entries):
        raise ValueError('Duplicate branch, degree and state index')
    if outputs:
        checks = {v['sha256'] for k,v in outputs.items() if Path(k).name==path.name}
        if sha(path) not in checks:
            raise ValueError('Official receipt does not match path JSON')
    return entries


def gradients(shell,states,nr,nt,order,source_knots):
    """Use the production Koiter first variation on independent quadrature weights."""
    grad = np.zeros((len(states),shell.size))
    u = np.arange(nt)*2*np.pi/nt
    for chart,extent in [('shoulder',L),('cap',R)]:
        n = nr if chart=='shoulder' else max(2,round(nr*R/L))
        original = shell._geom.data['knots'] if source_knots and chart=='shoulder' else None
        q,w,_ = quadrature(extent,n,order,original)
        for side in (1,-1):
            for start in range(0,len(q),8):
                sl = slice(start,start+8)
                field = shell.sample(chart,q[sl],u,side)
                ref = copy(shell.s)
                ref.a,ref.b,_,jac = forms(field.grid.y0)
                deti = 1/jac**2
                ref.detai,ref.ai = deti,(ref.a[2]*deti,-ref.a[1]*deti,ref.a[0]*deti)
                ref.weights = jac*w[sl,None]*(2*np.pi/nt)
                tmp = copy(shell)
                tmp.basis,tmp.grid,tmp.s = field.basis,field.grid,ref
                for i,(_,_,_,x,_) in enumerate(states):
                    grad[i] += tmp.energy_gradient(x)[1]
    return grad


def control_residuals(shell,W,entries,gs):
    """Apply the same S=0 or (C,S) tangent charts as PathSolver.control."""
    result = [None]*len(entries)
    groups = defaultdict(list)
    for j,e in enumerate(entries):
        groups[(e['degree'],e['row']['target_mm'] is not None)].append(j)
    for (degree,fixed),indices in groups.items():
        _,rows = shell.projected_equator(np.deg2rad(degree))
        rays = rows@W
        A = rays if fixed else rays[1:2]
        Q = null_space(A)
        # Avoid forming W@Q and its additional O(n^3) matrix multiply.
        reduced = Q.T@(W.T@gs[indices].T)
        norm = None
        if not fixed:
            radial = rays[0]@Q
            norm = np.linalg.norm(radial)
            orient = np.column_stack((radial/norm,null_space(radial[None,:])))
            reduced = orient.T@reduced
        for j,g in zip(indices,reduced.T):
            g = g.copy()
            active = not fixed and entries[j]['row']['C_mm']<=1.e-7
            boundary_force = float(g[0]/norm) if active else None
            if active:
                g[0] = min(g[0],0.)
            result[j] = dict(projected_inf=float(abs(g).max(initial=0.)),
                             projected_l2=float(np.linalg.norm(g)),active_C_nonnegative=active,
                             boundary_reaction_N=boundary_force)
    return result


def equator(shell,x,field,radial,degree):
    angle = np.deg2rad(2*degree)
    u = field.grid.u
    position = field.jets(x)[0,0]
    radius = np.einsum('uc,uc->u',position,radial)
    cs = np.array([2*np.mean(radius*np.cos(2*u)),2*np.mean(radius*np.sin(2*u))])
    ori = np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
    return (ori@cs).tolist()


def control_points(shell,x,row,field,radial):
    degree = row['degree']
    off,linear = shell.projected_equator(np.deg2rad(degree))
    ring = off+linear@x
    target = row['target_mm']
    res = max(abs(ring[1]),max(-ring[0],0.) if target is None else abs(ring[0]-target))
    return dict(saved_ring_C_S_mm=[row['C_mm'],row['S_mm']],native_ring_C_S_mm=ring.tolist(),
        native_ring_constraint_residual_mm=float(res),q0_C_S_mm=equator(shell,x,field,radial,degree))


def write_csv(path,rows):
    tmp = path.with_name(path.name+'.tmp')
    flat = []
    for r in rows:
        state = {k:r[k] for k in ('ordinal','branch','index','degree','target_mm','x_sha256','global_2pct','regional_2pct')}
        state.update(native_C_mm=r['controls_fine']['native_ring_C_S_mm'][0],
                     q0_C_mm=r['controls_fine']['q0_C_S_mm'][0],q0_S_mm=r['controls_fine']['q0_C_S_mm'][1],
                     native_residual=r['saved_projected_gradient'],
                     fine_residual=(r['projected_gradient_fine'] or {}).get('projected_inf'))
        state.update({k:r['fine'][k] for k in ('membrane_J','bending_J','shell_J')})
        for k,hit in r['fine']['extrema'].items():
            state.update({k+'_'+n:v for n,v in hit.items() if n!='sample'})
        flat.append(state)
    with tmp.open('w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(flat[0]) if flat else ['ordinal','branch','index'])
        w.writeheader()
        w.writerows(flat)
    tmp.replace(path)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--path',type=Path,required=True)
    p.add_argument('--checkpoint-dir',type=Path,required=True)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--csv',type=Path)
    p.add_argument('--receipt',type=Path,help='optional Actions run.json with output member hashes')
    p.add_argument('--nr',type=int,default=16)
    p.add_argument('--nt',type=int,default=64)
    p.add_argument('--order',type=int,default=4)
    p.add_argument('--batch-size',type=int,default=12)
    p.add_argument('--hotspot-rounds',type=int,default=1)
    p.add_argument('--native-knots',action='store_true')
    p.add_argument('--no-gradient',action='store_true',help='omit independent residual; leave its result unassessed')
    p.add_argument('--indices',help='read specific path-list ordinals; default is all')
    a = p.parse_args()
    if min(a.nr,a.nt,a.order,a.batch_size)<1 or a.hotspot_rounds<0:
        p.error('positive numerical counts are required')
    doc = json.loads(a.path.read_text())
    if doc.get('schema')!='q151-free-path-4f20805d-v1':
        p.error('unrecognized free-path producer schema')
    if doc.get('kind') not in ('amplitude','cycle') or not doc['states']:
        p.error('expected a nonempty free amplitude or phase path')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    if a.csv:
        a.csv.parent.mkdir(parents=True,exist_ok=True)
    srcs = {n:sha(HERE/n) for n in (Path(__file__).name,'contact_readback_4f20805d.py',
             'free_shell_4f20805d.py','q151_ritz.py','q151_geometry.py','ritz_tangent.py')}
    original = doc.get('provenance',{})
    geometry = {n:sha(a.cache/n) for n in ('15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz')}
    if original.get('input_sha256') and original['input_sha256']!=geometry:
        raise ValueError('Original q151 geometry hashes differ from the producer')
    for n in ('free_shell_4f20805d.py','q151_ritz.py','q151_geometry.py','ritz_tangent.py'):
        if n in original.get('script_sha256',{}) and srcs[n]!=original['script_sha256'][n]:
            raise ValueError('Use the actual source version that defines the stored basis: '+n)
    claimed_angles=original.get('settings',{}).get('phase_snapshot_angles_deg')
    if claimed_angles is not None and claimed_angles!=doc['raw_angles_deg']:
        raise ValueError('Signed phase snapshot map differs from the coefficient receipt')
    signature = doc.get('checkpoint_signature')
    if signature:
        contract = [original['input_sha256'],original['script_sha256'],original['parameter_sha256'],
                    original['settings'],original['numpy']]
        if hashlib.sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()!=signature:
            raise ValueError('Path checkpoint signature is inconsistent with its provenance')
    official = json.loads(a.receipt.read_text()) if a.receipt else None
    entries = verified_rows(a.path,choose_root(a.checkpoint_dir,a.path,doc),doc,official)
    ids = list(range(len(entries))) if not a.indices else list(dict.fromkeys(map(int,a.indices.split(','))))
    if not ids or any(j<0 or j>=len(entries) for j in ids):
        p.error('invalid path-list ordinals')
    contract = dict(path_sha256=sha(a.path),checkpoint_signature=signature,receipt_sha256=sha(a.receipt) if a.receipt else None,
                    geometry_sha256=geometry,source_sha256=srcs,nr=a.nr,nt=a.nt,order=a.order,
                    native_knots=a.native_knots,hotspot_rounds=a.hotspot_rounds,gradient=not a.no_gradient,indices=ids)
    result = dict(schema='q151-free-path-readback-v1',request=contract,producer=original,
        checkpoint_ancestry='record + parent SHA chain' if all(e['parent'] is not None for e in entries) else 'record only; legacy checkpoints',
        kind=doc['kind'],size=doc['size'],h_mm=doc['h_mm'],scale=doc['scale'],native_grid=[doc[k] for k in ('nr','nt','K','M')],
        producer_status=doc.get('status'),producer_states=len(entries),planned_states=len(ids),complete=False,records=[])
    if a.out.exists():
        with (gzip.open(a.out,'rt') if a.out.suffix=='.gz' else a.out.open()) as s:
            result = json.load(s)
        if result['request']!=contract:
            raise ValueError('Existing readback belongs to a different source or requested mesh')
    for r in result['records']:
        e = entries[r['ordinal']]
        if r['npz_sha256']!=e['npz_sha256'] or r['x_sha256']!=e['x_sha256']:
            raise ValueError('Restored checkpoint changed since the previous readback')
    done = {r['ordinal'] for r in result['records']}
    todo = [i for i in ids if i not in done]
    if a.csv and result['records']:
        write_csv(a.csv,result['records'])
    if not todo and result.get('complete'):
        return
    shell = FreeShell(a.cache,doc['nr'],doc['nt'],doc['K'],doc['M'],doc['h_mm'],
                     scale=doc['scale'],angles=doc['raw_angles_deg'],grid_dir=a.grid_dir)
    if shell.size!=doc['n_coeff'] or not np.isclose(shell.natural_C,doc['C0_mm'],rtol=1e-10,atol=1e-9):
        raise ValueError('Original coefficient space or ring amplitude could not be restored')
    grids = {}
    for mul in (1,2):
        u = np.arange(mul*a.nt)*2*np.pi/(mul*a.nt)
        field = shell.sample('shoulder',np.array([0.]),u,1)
        grids[mul] = field,np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=-1)
    W = None if a.no_gradient else shell.whitener(shell.gauge)
    for start in range(0,len(todo),a.batch_size):
        batch = todo[start:start+a.batch_size]
        data = [entries[i] for i in batch]
        states = []
        for i,e in zip(batch,data):
            with np.load(e['path'],allow_pickle=False) as z:
                x = z['x']
            states.append((e['group'],i,e['row'],x,np.zeros(2)))
        levels,proj,ctrl = {},{},{}
        for mul in (1,2):
            nr,nt = mul*a.nr,mul*a.nt
            info,levels[mul] = audit_level(shell,states,nr,nt,a.order,a.native_knots,a.hotspot_rounds,mul)
            result.setdefault('readback_grids',{})[str(mul)] = info
            ctrl[mul] = [control_points(shell,s[3],s[2],*grids[mul]) for s in states]
            if W is None:
                proj[mul] = [None]*len(data)
            else:
                gs = gradients(shell,states,nr,nt,a.order,a.native_knots)
                proj[mul] = control_residuals(shell,W,data,gs)
        for j,(ordinal,e,s) in enumerate(zip(batch,data,states)):
            lo,hi = levels[1][j],levels[2][j]
            tests,regional = compare(lo,hi),regions(lo,hi)
            c = ctrl[2][j]
            if not np.allclose(c['saved_ring_C_S_mm'],c['native_ring_C_S_mm'],rtol=1e-8,atol=1e-8):
                raise ValueError('Reconstructed original control grid disagrees with checkpoint: '+str(e['path']))
            row = e['row']
            gtest = (None if W is None else proj[2][j]['projected_inf']<=doc['stationarity_gate'])
            result['records'].append(dict(ordinal=ordinal,branch=e['group'],degree=e['degree'],index=e['idx'],
                target_mm=row['target_mm'],filename=e['path'].name,npz_sha256=e['npz_sha256'],x_sha256=e['x_sha256'],
                parent=e['parent'],saved_membrane_J=row['membrane_J'],saved_bending_J=row['bending_J'],
                saved_projected_gradient=row['projected_gradient'],controls_coarse=ctrl[1][j],controls_fine=c,
                projected_gradient_coarse=proj[1][j],projected_gradient_fine=proj[2][j],
                fine_residual_within_native_gate=gtest,global_2pct=all(v['passes'] for v in tests.values()),
                regional_2pct=all(v['passes'] for r in regional.values() for v in r.values()),
                failed_regional_metrics=[region+'/'+k for region,vs in regional.items() for k,v in vs.items() if not v['passes']],
                coarse={k:lo[k] for k in ('membrane_J','bending_J','shell_J','extrema')},
                fine={k:hi[k] for k in ('membrane_J','bending_J','shell_J','extrema')},
                global_comparison={k:v['relative_difference'] for k,v in tests.items()}))
        result['complete'] = len(result['records'])==len(ids)
        publish(a.out,result)
        if a.csv:
            write_csv(a.csv,result['records'])
        print(f"Read {len(result['records'])}/{len(ids)} saved fields",flush=True)


if __name__=='__main__':
    main()
