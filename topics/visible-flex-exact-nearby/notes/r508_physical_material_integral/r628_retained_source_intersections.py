"""Localize the remaining retained force and coefficient allowances on the original mesh."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

from material_terminal_weighted_force import diagonal

N = 4119
RHO = (4.79154174e-10, 2.43e-10)
UP = 1.000000002
PILOT = (617, 618, 3392, 3393)
ORDERS = np.arange(47)
MASS = np.where(ORDERS, .5, 1.)
WEIGHT_SHA = '3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def one(base, name):
    (path,) = base.rglob(name)
    return path


def positive_sum(rows):
    return np.sum(rows, axis=0, dtype=np.longdouble).astype(float) * UP


def intervals(mask):
    edges = np.diff(np.r_[False, mask, False].astype(int))
    return [[int(a), int(b)] for a, b in zip(np.where(edges == 1)[0], np.where(edges == -1)[0])]


def run(root, receipt_file, out):
    out.mkdir(parents=True, exist_ok=True)
    receipt = json.loads(receipt_file.read_text())
    weights_file = one(root, 'installed-weights.npz')
    if sha(weights_file) != WEIGHT_SHA:
        raise ValueError('incorrect installed weights')
    with np.load(weights_file, allow_pickle=False) as w:
        nodes, principal = w['nodes'], w['principal']
    h = np.diff(nodes)
    if h.shape != (N,) or principal.shape != (N, 3) or not np.all(h > 0):
        raise ValueError('meridian geometry')
    low = np.zeros((N, 47))
    source_sha = {}
    for tag, select in [('low', slice(0, 25)), ('middle', slice(25, 47))]:
        path = one(root, f'signed-q-integrals-{tag}.npz')
        source_sha[path.name] = sha(path)
        with np.load(path, allow_pickle=False) as d:
            if not np.array_equal(d['nodes'], nodes) or not np.array_equal(d['order'], ORDERS[select]):
                raise ValueError(path)
            low[:, select] = d['q2']
    if source_sha['signed-q-integrals-low.npz'] != 'b1c7861d2b64cb99dd494f644f249a59fdf0b586add2b5468befeebb0fc18d90':
        raise ValueError('older low band')
    high = np.zeros((N, 2), np.longdouble)
    clocks = np.zeros_like(high)
    leaves = 0
    for part, expected, *_rest, summary_sha in receipt['rows']:
        path = one(root, f'weighted-{part}.json')
        report = json.loads(path.read_text())
        summary = one(root, f'summary-{part}.json')
        source_sha[path.name] = sha(path)
        if sha(summary) != summary_sha or report['weightsSHA256'] != WEIGHT_SHA:
            raise ValueError(('different certified allocation', part))
        leaves += expected
        for k, rho in enumerate(RHO):
            rows = report['result'][str(rho)]
            if len(rows['detail']) != expected or sorted(row[0] for row in rows['detail']) != list(range(expected)):
                raise ValueError(('physical leaf IDs', part, rho))
            local = np.zeros(N, np.longdouble)
            for _leaf, pieces in rows['detail']:
                for i, width, independent, joint, series, chosen in pieces:
                    if not (0 <= i < N and 0 < width <= h[i]*(1+1e-12) and 0 <= chosen <= min(independent,joint,series)*(1+1e-12)+1e-138):
                        raise ValueError(('overlap', part, i))
                    local[i] += np.longdouble(width) * np.longdouble(chosen)**2
                    clocks[i,k] += width
            norm = math.sqrt(local.sum())
            reference = json.loads(summary.read_text())[str(rho)][-1]
            if rows['root'][-1] != reference or abs(norm-reference) > 8e-10*reference+1e-137:
                raise ValueError(('source archive and original positive sum differ',part,k,norm,reference))
            high[:,k] += local
    if leaves != 33043 or np.max(np.abs(clocks-h[:,None])/h[:,None]) > 1e-9:
        raise ValueError('incomplete original time or angular coverage')
    high = np.asarray(high,float)*UP
    model_file = one(root, 'all-physical-model-errors.npz')
    source_sha[model_file.name] = sha(model_file)
    with np.load(model_file,allow_pickle=False) as d:
        if not np.array_equal(d['reserve'], RHO):
            raise ValueError('different covariance parameters')
        model = d['model2']
    if model.shape != (N,2,3,3) or any(np.min(a)<0 or not np.isfinite(a).all() for a in (model,low,high)):
        raise ValueError('source square array')
    model = model[...,2] # original joint field + parameter column for each control
    weights = [(principal/34+r)*(1-3e-12) for r in RHO]
    direct = np.stack([low/(MASS*(w[:,2,None]+9*ORDERS**2*w[:,1,None])) for w in weights],axis=1)*UP
    # Ranking is only a choice of new supports. Actual outside fees below
    # are recomputed independently over the complement for each control.
    score = np.zeros(N)
    for k in range(2):
        for cost in (high[:,k], direct[:,k,:].sum(axis=1), *model[:,k,:].T):
            score += cost/max(float(cost.sum()),1e-265)
    block = 16
    starts = np.arange(0,N,block)
    ordered = starts[np.argsort(-np.add.reduceat(score,starts),kind='stable')]
    def price(mask):
        result=[]
        for k,w in enumerate(weights):
            sq, *_ = diagonal(low*mask[:,None],h,ORDERS,w)
            bands=np.sqrt([positive_sum(sq[:25]),positive_sum(sq[25:]),positive_sum(high[mask,k])])*UP
            result.append(dict(force=np.linalg.norm(bands)*UP,bands=bands.tolist(),
                modelControls=(np.sqrt(positive_sum(model[mask,k,:]))*UP).tolist()))
        return result
    trials={}
    for blocks in (0,1,2,4,8,16,32,64,128,len(starts)):
        mask=np.zeros(N,bool)
        for start in ordered[:blocks]:
            mask[start:min(N,start+block)]=True
        trials[str(blocks)] = dict(count=int(mask.sum()),ranges=intervals(mask),
            reused=[i for i in PILOT if mask[i]], outside=price(~mask))
    report=dict(rule='16 consecutive original cells, ranked by normalized positive force and three model square sums in both original weights',
        cellRankingIsDiagnostic=True, outsidePriceScope='certified old force and coefficient errors restricted to these cells; weak representative interfaces and all other source terms separate',
        originalPhysicalLeaves=leaves, whole=trials['0']['outside'], pilot=price(np.isin(np.arange(N),PILOT)),
        topCells=np.argsort(-score,kind='stable')[:32].tolist(), trials=trials, inputSHA256=source_sha)
    archive=out/'retained-cell-squares.npz'
    np.savez_compressed(archive,nodes=nodes,orders=ORDERS,reserve=RHO,high2=high,originalQ2=low,model2=model,
                        principal=principal,rank=score,blockStarts=ordered)
    report['arraySHA256']=sha(archive)
    (out/'retained-cell-squares.json').write_text(json.dumps(report)+'\n')
    for k in ('0','2','8','32','64'):
        t=trials[k]
        print('R628_RETAINED_CELL_RANK',k,t['count'],t['ranges'][:12],t['outside'],flush=True)


if __name__ == '__main__':
    run(*(Path(x) for x in sys.argv[1:]))
