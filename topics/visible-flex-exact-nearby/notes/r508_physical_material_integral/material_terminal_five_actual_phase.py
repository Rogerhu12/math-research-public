"""Evaluate the true R607 phase covector on the five updated physical P6 trials."""
import argparse
import json
from pathlib import Path

import numpy as np
from material_terminal_complete_field_phase_cost import HASHES
from material_terminal_phase_row import digest, only
from material_two_turn_meridian_center import NODE_SHA
from r508_material_scalar import Ball

UP = 1.0000001


def interval(v):
    c=np.asarray(v.c); r=np.broadcast_to(v.r,c.shape)
    return [np.nextafter(c-r,-np.inf).tolist(), np.nextafter(c+r,np.inf).tolist()]


def responses(root, side, columns):
    manifest = only(root, 'part.json')
    info = json.loads(manifest.read_text())
    count = info['end'] - info['first']
    if (info['side'] != side or info['originalMesh'] != NODE_SHA or
            info['kind'][-5:] != ['normal']*5 or len(info['kind']) != columns):
        raise ValueError('unexpected coordinates in the original physical response')
    def member(name):
        path = only(root, name)
        if digest(path) != info['files'][name]:
            raise ValueError(('different recovered member', name))
        return np.load(path, mmap_mode='r', allow_pickle=False)
    values = member('values.npy')
    inner = member('interiors.npy')
    energy = member('weak-actions.npz')['energy']
    parameters = member('parameters.npy')
    clock = member('nodes.npy')
    if (values.shape != (count+1,355,columns) or inner.shape != (count,5,355,columns)
            or energy.shape != (count,3,columns) or np.min(energy) < 0
            or clock.shape != (count+1,) or parameters.shape != (2,columns)):
        raise ValueError('wrong physical meridian shapes')
    return info, clock, parameters[:,-5:], values[:,:,-5:], inner[:,:,:,-5:], energy[:,:,-5:]


def measure(root, side, out):
    ar = responses(root/'original', side, 8)
    inc = responses(root/'increment', side, 5)
    if (ar[0]['first'] != inc[0]['first'] or ar[0]['end'] != inc[0]['end']
            or not np.array_equal(ar[1], inc[1])):
        raise ValueError('different physical fields or intervals')
    start, end = ar[0]['first'], ar[0]['end']
    energy_norm = (np.sqrt(ar[5])+np.sqrt(inc[5]))*UP+1e-145
    center = Ball(np.zeros(5))
    uncertainty = np.zeros((3,5))
    first = 1216
    parts = sorted((only(root/name, 'actual-field-phase.npz') for name in ('phase0','phase1','phase2','phase3')),
                   key=lambda path: int(np.load(path)['first']))
    for path, code in zip(parts, HASHES):
        if digest(path) != code:
            raise ValueError('different directed phase density')
        with np.load(path, allow_pickle=False) as data:
            a,b = int(data['first']),int(data['end'])
            if a != first: raise ValueError('uncovered phase interval')
            first = b
            l,r = max(start,a),min(end,b)
            if l >= r: continue
            if not np.array_equal(ar[1][l-start:r-start+1], data['nodes'][l-a:r-a+1]):
                raise ValueError('different phase time grid')
            body=data['body']; arithmetic=np.broadcast_to(data['arithmetic'],body.shape)
            if body.shape!=(b-a,7,355) or np.min(arithmetic)<0:
                raise ValueError('invalid actual phase test array')
            fees = data['coefficientL2Squared'][l-a:r-a]
            uncertainty += np.sum(np.sqrt(fees[:,:,None])*energy_norm[l-start:r-start],axis=0)*UP+1e-140
            for i in range(l,r):
                j,k = i-start,i-a
                u = np.concatenate((ar[3][j:j+2],ar[4][j]))
                v = np.concatenate((inc[3][j:j+2],inc[4][j]))
                phase = Ball(body[k,:,:,None],arithmetic[k,:,:,None])
                center = center + (phase*(Ball(u)+v)).sum(axis=0).sum(axis=0)
    if first != 3160: raise ValueError('incomplete negative band')
    pars = Ball(ar[2])+inc[2]
    result = dict(side=side,first=start,end=end,field=interval(center),coefficient=uncertainty.tolist(),
                  parameters=interval(pars),names=inc[0]['names'],densityHashes=HASHES)
    out.mkdir(parents=True,exist_ok=True)
    (out/'phase-half.json').write_text(json.dumps(result,default=lambda x:x.tolist())+'\n')


def join(root,out):
    south = json.loads(only(root/'south','phase-half.json').read_text())
    north = json.loads(only(root/'north','phase-half.json').read_text())
    if ((south['first'],south['end'],north['first'],north['end']) != (0,2032,2032,4119)
            or south['parameters'] != north['parameters'] or south['names'] != north['names']):
        raise ValueError('incompatible phase halves')
    def box(x):
        return Ball.endpoints(*np.array(x))
    field = box(south['field']) + box(north['field'])
    uncertainty = np.sum(np.array(south['coefficient'])+north['coefficient'],axis=0)*UP+1e-140
    field = Ball(field.c,field.r+uncertainty)
    parameters = box(south['parameters'])
    read = json.loads(only(root,'eta-readout.json').read_text())
    eta = Ball.endpoints(*read['signedInterval'])
    actual = field + eta*parameters.at(0)
    # Segment restriction of the five Bernstein controls, applied to enclosures.
    S = Ball(float(1.715474e-7))
    L,R = ((S-k)/(2*S) for k in (1.699864e-7,-1.699864e-7))
    def split(seq,t):
        left=[seq[0]];right=[seq[-1]]
        while len(seq)>1:
            seq=[(1-t)*a+t*b for a,b in zip(seq[:-1],seq[1:])]
            left.append(seq[0]);right.append(seq[-1])
        return left,right[::-1]
    rest = split([actual.at(i) for i in range(5)],L)[1]
    restricted = split(rest,(R-L)/(1-L))[0]
    output = dict(full=interval(actual),field=interval(field),scaledEta=interval(eta),
                  coefficient=uncertainty.tolist(),parameters=interval(parameters),
                  selectedMagnitude=max(float(x.mag()) for x in restricted)*UP,
                  names=south['names'],scope='true R607 phase on combined reference meridian; independent PDE residual and cap charges are separate')
    out.mkdir(parents=True,exist_ok=True)
    line=json.dumps(output,default=lambda a:a.tolist())
    (out/'true-phase-on-five-trials.json').write_text(line+'\n')
    print('TRUE_PHASE_ON_FIVE_TRIALS',line,flush=True)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path);parser.add_argument('out',type=Path)
    parser.add_argument('--side',choices=('south','north'))
    args=parser.parse_args()
    if args.side: measure(args.root,args.side,args.out)
    else: join(args.root,args.out)
