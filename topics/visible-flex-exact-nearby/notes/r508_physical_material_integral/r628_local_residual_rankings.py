"""Measure where the certified source and the two exact-test Taylor bounds are spent."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from r628_darboux_null_test_pairings import ENERGY, UP, cell, weights
from r628_full_cauchy_response import load_input


def file_at(root, name):
    (path,) = list(root.rglob(name))
    return path


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def top(values, nodes):
    order = np.argsort(-values, kind='stable')
    total = values.sum()
    counts = [int(np.searchsorted(np.cumsum(values[order]), frac * total) + 1)
              for frac in (.5, .8, .95, .99)]
    return dict(total=float(total), counts=counts, first=[
        [int(i), float(nodes[i]), float(nodes[i+1]), float(values[i])] for i in order[:12]])


def allocate(cost, cap):
    order = np.argsort(-cost, kind='stable')
    energy = ENERGY ** 2
    used = np.minimum(cap[order], np.maximum(0., energy - np.r_[0., np.cumsum(cap[order][:-1])]))
    contribution = np.zeros_like(cap)
    contribution[order] = used * cost[order]
    hit = np.flatnonzero(np.cumsum(cap[order]) >= energy)
    level = cost[order[hit[0]]] if len(hit) else 0.
    bound = (level * energy + np.dot(np.maximum(cost-level, 0.), cap)) * UP
    return bound, contribution


def time_average(nodes, acceleration):
    # The finite scalar gradient is continuous at all interior knots (R628).
    # For a window [a,b], ||p(t)|| <= E/sqrt(b-a)
    # + int_a^t (u-a)||p'(u)||du/(b-a) + int_t^b (b-u)||p'(u)||du/(b-a).
    # The second quantity has its maximum at one of the two cell endpoints.
    n = len(acceleration)
    cap = np.full(n, np.inf)
    rights = (np.diff(nodes)+5e-13)*UP
    for i in range(n):
        for reach in (0, 1, 2, 4, 8, 16, 32):
            for back in ((0,) if reach==0 else (0,reach//2,reach)):
                l=max(0,i-back);r=min(n,i+reach-back+1)
                a,b=nodes[l],nodes[r]
                length=b-a-5e-13
                if length<=0:
                    raise ValueError('unresolved averaging width')
                indexes=np.arange(l,r)
                left=(nodes[indexes+1]-a+5e-13)*rights[indexes]*acceleration[indexes]
                right=(b-nodes[indexes]+5e-13)*rights[indexes]*acceleration[indexes]
                penalty=max(sum(left[:t-l])+sum(right[t-l:]) for t in (i,i+1))
                cap[i]=min(cap[i], (ENERGY/np.sqrt(length)+penalty/length)*UP)
    return cap


def main(root, output):
    nodes, jets, rows=load_input(file_at(root,'all-material-real-jets.npz'),
                                 file_at(root,'full-material-coefficient-budgets.json.gz'))
    wave=file_at(root,'two-wave-hessians-and-radial-jumps.npz')
    with np.load(wave) as q:
        if not np.array_equal(q['nodes'],nodes):raise ValueError('different wave knots')
        deriv=q['derivatives']
    pars=[weights(r,h) for r,h in zip(rows,jets)]
    matrices=np.stack([cell(p,d)[0] for p,d in zip(pars,deriv)]) * UP
    length=(np.diff(nodes)+2e-13)*UP
    w=np.array([r['G']['w'] for r in rows])
    vel=np.minimum(w*jets[:,1],w*w*jets[:,6])*UP
    angular=np.minimum(w*jets[:,2],w*w*jets[:,7])*UP
    old=np.stack((np.minimum(jets[:,0],3.02e-7),vel,np.minimum(angular,615*ENERGY)),axis=1)*UP
    if nodes[-1]-nodes[0]<2:raise ValueError('global trace constant')
    # m_j occurs on both sides of the per-order Hilbert trace inequality.
    h=np.minimum(old[:,0],np.sqrt(1.1)*ENERGY*UP)
    a=np.minimum(old[:,2],np.sqrt(1063.)*ENERGY*UP)
    # I2032 has independent physical observations including the whole time cell.
    h[2032]=min(h[2032],2.172777e-11)
    a[2032]=min(a[2032],5.256120e-9)
    vel[2032]=min(vel[2032],5.212381e-8)
    acc=(w*w*jets[:,3]+np.array([r['G']['u'] for r in rows])*vel)*UP
    vel=np.minimum(vel,time_average(nodes,acc))
    tight=np.stack((h,vel,a),axis=1)*UP
    result=[]
    diagnostics=np.empty((4119,2,2))
    for k in range(2):
        m=matrices[:,:,:,k]
        f=np.max(m.sum(axis=2),axis=1)
        prices=[]
        for j,b in enumerate((old,tight)):
            cap=length*np.sum(b*b,axis=1)*UP
            upper,part=allocate(f,cap)
            direct=length*np.einsum('ij,ijk,ik->i',b,m,b)
            diagnostics[:,k,j]=part
            prices.append(dict(absoluteUpper=.5*min(upper,np.sum(direct)*UP)*UP,
                               allocation=top(part,nodes), direct=top(direct,nodes)))
        result.append(prices)
    low=file_at(root,'complement-packed.npz')
    if digest(low)!='3fc09eb755455fb19e47c2eadf30a4e4f04d8734ccbdbbf32f9dbe983248dda3':
        raise ValueError('different signed physical low complement')
    with np.load(low) as data:
        if not np.array_equal(data['nodes'],nodes) or not np.array_equal(data['order'],np.arange(25)):
            raise ValueError('different low radial forcing')
        force=data['cellZ2'].sum(axis=1)
    output.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(output/'local-source-and-pairing-budgets.npz',
                        nodes=nodes, old=old, improved=tight, allocated=diagnostics,
                        lowForceSquared=force)
    report=dict(pairings=result,lowForce=top(force,nodes),waveSHA=digest(wave),
                normalization='dtheta/(2pi); allocation is an upper-bound extremizer')
    (output/'rankings.json').write_text(json.dumps(report)+'\n')
    print('R628_LOCAL_RANKINGS',json.dumps(dict(
          pairings=[[{'upper':v['absoluteUpper'],'costlyCells':v['allocation']['first'][:4],
                     'counts':v['allocation']['counts']} for v in p] for p in result],
          lowForce=report['lowForce'])),flush=True)


if __name__=='__main__':
    main(*(Path(x) for x in sys.argv[1:]))
