"""Four transposed physical responses for the two original Riesz rows and two distributed observations."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

import material_terminal_bk_physical_responses as solver
from r623_negative_material_loads import MESH_SHA
from r633_higher_material_shift import PACKETS, SIGNATURE, field_error, packet

N = 355
NE = 4119
COLUMNS = 4
NAMES = ['H1 original trial 1', 'H1 original trial 3', 'distributed domain 0', 'distributed domain 1']
ORIENTATION = ['transpose'] * COLUMNS
PROPOSAL = '48d0b7d64b7a849c2f483788e562149db0d4e8c112a011950aa0568b779cdaf0'
SCALE = 2**38


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def member(root, name):
    paths = list(root.rglob(name))
    if len(paths) != 1:
        raise ValueError((name, len(paths)))
    return paths[0]


def assemble(root, out):
    out.mkdir(parents=True, exist_ok=True)
    shape = (NE, 7, N, 2)
    field = np.lib.format.open_memmap(out / 'q-body.npy', mode='w+', dtype='<f8', shape=shape)
    error = np.lib.format.open_memmap(out / 'q-radius.npy', mode='w+', dtype='<f8', shape=shape)
    nodes = np.empty(NE + 1)
    first = 0
    fees = []
    for group, _, _, sha in PACKETS:
        start, end, subnodes, center, radius = packet(member(root, 'material-q-riesz-%02d.npz' % group), group)
        if start != first or (start and nodes[start] != subnodes[0]):
            raise ValueError(('disconnected original Riesz load', start))
        field[start:end] = center
        error[start:end] = radius
        nodes[start:end+1] = subnodes
        fees.append([start, end, sha, field_error(subnodes, radius)])
        first = end
    if first != NE:
        raise ValueError('incomplete material mesh')
    field.flush()
    error.flush()
    del field, error
    np.save(out / 'nodes.npy', nodes, allow_pickle=False)
    if digest(out / 'nodes.npy') != MESH_SHA:
        raise ValueError('material coordinates do not reproduce the original 4119 elements')

    source = member(root, 'global-node-proposals.npz')
    if digest(source) != PROPOSAL:
        raise ValueError('different distributed observation')
    nodal = np.zeros((NE + 1, N, 2))
    with np.load(source, allow_pickle=False) as z:
        ix, t, p = z['nodes'], z['time'], z['domain']
        if (ix.shape != (98,) or ix[0] != 0 or ix[-1] != NE or
                np.any(np.diff(ix) <= 0) or not np.array_equal(nodes[ix], t) or
                p.shape != (98, N, 6) or p.dtype != np.dtype('int64')):
            raise ValueError('unmatched finite meridian observations')
        p = p[:, :, :2]
        if np.max(np.abs(p.astype(object))) >= 2**52:
            raise ValueError('inexact binary nodal load')
        nodal[ix] = p.astype(float) / SCALE
    np.save(out / 'nodal.npy', nodal, allow_pickle=False)
    summary = dict(names=NAMES, kind=ORIENTATION, proposal=PROPOSAL, rieszSignature=SIGNATURE,
                   meshesAndRetainedRadii=fees, endpointScale=SCALE,
                   files={s:digest(out / s) for s in ('nodes.npy','q-body.npy','q-radius.npy','nodal.npy')},
                   note='The two global domain columns are physical dyadic nodal scalar sources. The first two sources retain the radii of the ordinary moments. Their continuous zero-P6 derivative source is a separate Riesz term. All four boundary and gauge/physical parameter right-hand sides are zero.')
    (out / 'manifest.json').write_text(json.dumps(summary, sort_keys=True)+'\n')
    print('FOUR_DISTRIBUTED_LOADS', json.dumps(summary, sort_keys=True), flush=True)


class Loads:
    def __init__(self, root, nodes):
        meta = json.loads((root / 'manifest.json').read_text())
        if (meta['proposal'] != PROPOSAL or meta['names'] != NAMES or
                meta['kind'] != ORIENTATION or meta['rieszSignature'] != SIGNATURE or
                meta['endpointScale'] != SCALE):
            raise ValueError('unmatched adjoint load')
        for name, sha in meta['files'].items():
            if digest(root / name) != sha:
                raise ValueError(('changed input',name))
        if not np.array_equal(nodes,np.load(root / 'nodes.npy', allow_pickle=False)):
            raise ValueError('different mesh for the meridian factors')
        self.q = np.load(root / 'q-body.npy', mmap_mode='r')
        self.rad = np.load(root / 'q-radius.npy', mmap_mode='r')
        self.nodal = np.load(root / 'nodal.npy', mmap_mode='r')
        if (self.q.shape != (NE,7,N,2) or self.rad.shape != self.q.shape or
                self.nodal.shape != (NE+1,N,2)):
            raise ValueError('incomplete adjoint array')
        self.k = self.cols = COLUMNS
        self.names = NAMES
        self.kind = ORIENTATION
        self.scale = np.ones(COLUMNS)
        self.normal = np.zeros(COLUMNS, dtype=bool)
        self.cut = np.zeros((2,N,COLUMNS))
        self.ports = np.zeros((2,COLUMNS))

    def __getitem__(self, key):
        cell, shape = key if isinstance(key,tuple) else (key,slice(None))
        rows = np.zeros((7,N,COLUMNS))
        rows[:, :, :2] = self.q[cell]
        rows[0, :, 2:] = self.nodal[cell]
        if cell == NE-1:
            rows[1, :, 2:] = self.nodal[NE]
        return rows[shape]


def measure(out, root):
    part = json.loads((out / 'part.json').read_text())
    for name in ('values.npy','interiors.npy','parameters.npy','nodes.npy','weak-actions.npz'):
        if digest(out / name) != part['files'][name]:
            raise ValueError(('different recovered response',name))
    first, end = part['first'], part['end']
    loads = Loads(root, np.load(root/'nodes.npy'))
    values = np.load(out/'values.npy', mmap_mode='r')
    bubbles = np.load(out/'interiors.npy', mmap_mode='r')
    center = np.zeros((COLUMNS,COLUMNS),dtype=np.longdouble)
    arithmetic = np.zeros_like(center)
    rounding = np.zeros_like(center)
    for i in range(first, end):
        k = i-first
        trial = np.concatenate((values[k:k+2],bubbles[k]),axis=0).reshape(-1,COLUMNS)
        ordinary = loads[i].reshape(-1,COLUMNS)
        center += ordinary.T @ trial
        arithmetic += np.abs(ordinary).T @ np.abs(trial)
        rounding[:2] += loads.rad[i].reshape(-1,2).T @ np.abs(trial)
    def listed(a):
        return np.asarray(a,dtype=float).tolist()
    receipt = dict(first=first,end=end,proposal=PROPOSAL,center=listed(center),
                   arithmetic=listed(np.nextafter(np.asarray(3e-9*arithmetic+1e-200,dtype=float),np.inf)),
                   originalOrdinaryRieszRadius=listed(np.nextafter(np.asarray((1+1e-8)*rounding+1e-200,dtype=float),np.inf)),
                   rows=NAMES,columns=NAMES)
    (out/'adjoint-actions.json').write_text(json.dumps(receipt,sort_keys=True,allow_nan=False)+'\n')


def combine(args):
    solver.merge(args)
    summary = json.loads((args.out/'summary.json').read_text())
    a,b = [json.loads((p/'adjoint-actions.json').read_text()) for p in (args.south,args.north)]
    if (a['first'],a['end'],b['end']) != (0,b['first'],NE) or any(
            v['proposal'] != PROPOSAL or v['rows'] != NAMES or v['columns'] != NAMES for v in (a,b)):
        raise ValueError('unmatched signed material contractions')
    A,B = np.asarray(a['center']),np.asarray(b['center'])
    rad = sum(np.asarray(v[k]) for v in (a,b) for k in ('arithmetic','originalOrdinaryRieszRadius'))
    rad += (abs(A)+abs(B))*1e-14+1e-195
    result = dict(observationOnReferenceAdjoints=(A+B).tolist(),radius=(rad*(1+1e-12)).tolist(),
                  source=PROPOSAL,observations=NAMES,orientation=ORIENTATION,
                  fieldH1Squared=summary['fieldH1SquaredUpper'],parameters=summary['parameters'],
                  borderResidual=summary['borderResidual'],
                  scope='R_i(Y_j) on these four stored physical P6 adjoint candidates. The actual R607 scalar right hand side, operator difference, continuous radial defect and original phase still require contraction.')
    path = args.out/'distributed-adjoint-observations.json'
    path.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('FOUR_DISTRIBUTED_ADJOINTS',path.read_text(),digest(path),flush=True)

if __name__=='__main__':
    solver.Loads=Loads
    ap=argparse.ArgumentParser(description=__doc__);subs=ap.add_subparsers(dest='action',required=True)
    p=subs.add_parser('assemble');p.add_argument('base',type=Path);p.add_argument('out',type=Path)
    for mode in ('forward','backward','merge','join'):
        p=subs.add_parser(mode)
        if mode in ('forward','backward'):
            p.add_argument('--side',choices=('north','south'),required=True)
            names=('input','bk','loads','out')+(('solution','forward') if mode=='backward' else ())
        else:names=('south','north','out')+(('meeting',) if mode=='join' else ())
        for v in names:p.add_argument('--'+v,type=Path,required=True)
    a=ap.parse_args()
    if a.action=='assemble':assemble(a.base,a.out)
    elif a.action=='forward':solver.forward(a)
    elif a.action=='backward':
        solver.backward(a);measure(a.out,a.loads)
    elif a.action=='merge':combine(a)
    else:solver.join(a)
