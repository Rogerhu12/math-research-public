"""Test the four existing adjoint defects with the two R596 coefficient forms.

The physical fields, Riesz rows, continuous radial and physical-column actions
are read from the completed distributed posterior. No material solve is made.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from itertools import product
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from r623_actual_principal_reserves import read_witnesses
from r623_native_reference_material_defects import EXTRA, WEIGHTS
from r633_global_material_observation_certificate import inverse
from r633_distributed_adjoint_native_defects import upward_sqrt

D = np.longdouble
Q = Fraction
UP = D('1.00000012')
SMALL = D('1e-90')
SIGMA = D('6.035906e-14')
E_Z = D('7.082200e-10')
BETA = 18 * (1 + 1/D('.065')) / D('.0998')
MU = D('4.79154174e-10')
POST = '9ff7555d8e572aa07f8f9f1f9b80745e710281da6abefd351a0a390586a94e78'
ORIGINAL = '40accab244bbb7f2c9865b4549f6a75df6c93efc4ddd20e830b30a109d6f855a'
TABLES = ['e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848',
          'fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff']


def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def item(root, pattern, sha):
    p, = root.rglob(pattern)
    if digest(p) != sha:
        raise ValueError(('different original input', p.name))
    return p


def upward(v):
    return np.asarray(np.maximum(v, 0)*UP + SMALL, dtype=float)


def saved(root, old, n):
    energy = np.empty((n, 3, 4), dtype=D)
    native = np.empty_like(energy)
    physical = np.empty_like(energy)
    trace = np.zeros((2, 4), dtype=D)
    end = 0
    for left, right, checksum in old['inputs']:
        if left != end or not left < right <= n:
            raise ValueError('nonconsecutive material actions')
        name = f'four-adjoint-actions-{left}-{right}.npz'
        with np.load(item(root/'packets', name, checksum), allow_pickle=False) as a:
            if list(a['names']) != old['fields'] or (int(a['first']), int(a['end'])) != (left,right):
                raise ValueError('different reference fields')
            energy[left:right] = a['energy']
            native[left:right] = a['native']
            physical[left:right] = a['trueDifference']
            trace += a['trace'].astype(D)
        end = right
    if end != n or not all(np.isfinite(v).all() and np.min(v) >= 0
                           for v in (energy,native,physical,trace)):
        raise ValueError('missing positive majorant')
    return energy, native, physical, trace


def coefficients(root, nodes, bank_error, index):
    name = ('new.ndjson', 'selected-table.ndjson')[index]
    table = np.array([json.loads(s) for s in
                      item(root/'features', name, TABLES[index]).read_text().splitlines()], dtype=D)
    if table.shape != (582,8) or np.min(table[:,2:]) < 0:
        raise ValueError('incomplete six-slot physical enclosure')
    fees = np.empty((len(nodes)-1, 4), dtype=D)
    for e,(l,r) in enumerate(zip(nodes[:-1],nodes[1:],strict=True)):
        active = (table[:,0] < r) & (l < table[:,1])
        if not np.any(active):
            raise ValueError(('uncovered true material cell',e))
        fees[e] = np.max(table[active,2:6],axis=0) + bank_error[e]
    return fees*UP + SMALL


def costs(fees, energy, native, physical, metric):
    # For each test parent, the same scalar field supplies all three energy
    # coordinates. The extra rho and the positive angular surplus enter once.
    y = np.sqrt(energy)
    a,m,g,v = (col[:,None] for col in fees.T)
    coeff = np.stack((a*y[:,0]+m*y[:,1], m*y[:,0]+g*y[:,1], v*y[:,2]),axis=1)
    ratio = np.sqrt(a/g)
    k = np.concatenate((a+m*ratio, g+m/ratio, v),axis=1)*UP + SMALL
    ky = np.sum(k[:,:,None]*energy, axis=1)
    # Each expression below bounds the action on a unit local metric ball.
    # The bound using K follows by polarization of the symmetric interval.
    dm = metric[:,:,None]
    arithmetic = np.sqrt(np.sum(native*native/dm,axis=1))
    square = np.sqrt(ky*np.max(k/metric,axis=1)[:,None]) + arithmetic
    three = np.sqrt(np.sum((coeff+native)**2/dm,axis=1))
    # For the direct true-vs-native prices the coefficient correction already
    # includes the true first-jet changes and the four native bank allowances.
    direct = np.sqrt(np.sum((physical+native)**2/dm,axis=1))
    return np.minimum(square,three)*UP+SMALL, direct*UP+SMALL


def terminal(root, result, old, complete, feedback):
    p = item(root/'gram','domain-lower.zip',complete['domainGramFile'])
    with ZipFile(p) as archive:
        name, = [n for n in archive.namelist() if n.endswith('-global-observations.json')]
        gram = json.loads(archive.read(name))
    if gram['key'] != 'domain' or gram['proposal'] != old['source']:
        raise ValueError('different upper Gram or distributed observations')
    gi = inverse([[Q(v) for v in row[:4]] for row in gram['gram'][:4]])
    rows=[]
    for box in complete['boxes']:
        ctr = [Q(x) for x in box['center']]
        dx = [Q(h)-Q(w)+Q(float(v)) for h,w,v in
              zip(box['radii'],old['feedback'],feedback,strict=True)]
        if min(dx) < 0:
            raise ValueError('inconsistent complete source radius')
        maxima=[]
        for signs in product((-1,1),repeat=4):
            x = [t+s*h for t,s,h in zip(ctr,signs,dx,strict=True)]
            maxima.append(sum(x[i]*gi[i][j]*x[j] for i in range(4) for j in range(4)))
        rows.append(dict(center=box['center'],radius=[str(v) for v in dx],square=str(max(maxima))))
    y = upward_sqrt(max(Q(row['square']) for row in rows))
    fresh = Q('2.259636e-12')+upward_sqrt(Q('7.082200e-11')**2+Q('36.927315')*y*y)
    result['bernstein'] = rows
    result['y'] = str(y)
    result['candidate'] = str(fresh)
    result['unheld'] = str(min(fresh,Q('7.104796e-10')))
    result['held'] = str(min(fresh+Q('.0036')*Q('1.503783e-9'),Q('7.158933e-10')))
    return {'y':float(y),'candidate':float(fresh),'unheld':float(Q(result['unheld'])),
            'held':float(Q(result['held']))}


def run(root,out):
    old = json.loads(item(root/'original','distributed-four-scalar-defects.json',POST).read_text())
    complete = json.loads(item(root/'original','actual-controlled-distributed-source.json',ORIGINAL).read_text())
    if complete['defect'] != POST:
        raise ValueError('old source and residual do not match')
    with np.load(item(root/'weights','installed-weights.npz',WEIGHTS),allow_pickle=False) as f:
        nodes = f['nodes'].astype(D)
        principal = f['principal'].astype(D)
    with np.load(item(root/'extra','extra-physical-principal-weights.npz',EXTRA),allow_pickle=False) as f:
        if not np.array_equal(f['nodes'],nodes):
            raise ValueError('different positive field reserve mesh')
        surplus = f['extra'][f['key'].tolist().index(old['covarianceWeight'])].astype(D)
    w = principal/(2*(1+1/D('.90')))+MU
    w[:,:2] += surplus/4
    w *= D('.999999')
    feature, = (root/'features').rglob('features.zip')
    wave = read_witnesses(feature)
    if (not np.array_equal(wave[:,0],nodes[:-1]) or not np.array_equal(wave[:,1],nodes[1:])
        or np.min(wave[:,8:])<0 or np.min(w)<=0 or principal.shape!=(4119,3)):
        raise ValueError('different material rows')
    energy,native,physical,trace = saved(root, old, len(w))
    scale = E_Z + D('.061151')*np.max(np.diff(nodes))*np.sqrt(D(1+1062**2))*np.sqrt(BETA)*SIGMA
    scale = scale*UP+SMALL
    # At either cut the zero-end part vanishes. The exact interval evaluation
    # norm from flat H1 to H^(1/2) is sqrt(coth(length)), including the mean.
    trace_norm = E_Z/np.sqrt(np.tanh(nodes[-1]-nodes[0]))*UP
    # Keep the previous actual cap price and separately cover both R608
    # trace perturbations supporting J_A-J_0. These can be paid together.
    caps_direct = (D('.00015')*trace[0]+D('.00012')*trace[1])*trace_norm
    caps_j0 = caps_direct+(D('.00000160')*trace[0]+D('.00000074')*trace[1])*trace_norm
    supported = D('2.132998e-10')*np.sqrt(energy.sum(axis=(0,1)))*scale*UP + SMALL
    fixed = SIGMA*(np.array(old['referenceRiesz'],dtype=D)+np.array(old['rounding'],dtype=D))
    continuous = SIGMA*np.sqrt(BETA)*np.array(old['zeroDerivative'],dtype=D)
    parameters = np.array(old['parameterFeedback'],dtype=D)
    best = np.array(old['feedback'],dtype=D)
    choices=['original']*4
    records=[]
    for i in (0,1):
        fee = coefficients(root,nodes,wave[:,8:12].astype(D),i)
        for j in range(33):
            lam = D(j)/32
            metric = ((1-lam)*w/SIGMA**2+lam/scale**2)*(1-D('1e-10'))
            k,direct = costs(fee,energy,native,physical,metric)
            for label,values,other in (
                    ('ordered',k,supported+caps_j0),
                    ('direct',direct,caps_direct)):
                body=np.sqrt(np.sum(values*values,axis=0))
                term=upward(fixed+continuous+parameters+other+body)
                candidate=f'{label}-{i}-{j}/32'
                for c in range(4):
                    if term[c]<best[c]:
                        best[c]=term[c]; choices[c]=candidate
                records.append(dict(table=i,stateFraction=j,model=label,body=upward(body).tolist(),
                                    whole=term.tolist(),worst=np.argmax(values,axis=0).tolist()))
    data=dict(old=POST,source=ORIGINAL,orderedTables=TABLES,fields=old['fields'],
              covariance=old['covarianceWeight'],scalarDrivenH1=float(E_Z),
              retainedH1=float(scale),referenceAndRound=upward(fixed).tolist(),
              continuous=upward(continuous).tolist(),parameters=upward(parameters).tolist(),
              cutDirect=upward(caps_direct).tolist(),cutWithSupported=upward(caps_j0).tolist(),
              supported=upward(supported).tolist(),choices=choices,feedback=np.minimum(upward(best),np.asarray(old['feedback'],dtype=float)).tolist(),
              traces=trace.astype(float).tolist(),records=records)
    brief=terminal(root,data,old,complete,data['feedback'])
    out.mkdir(parents=True,exist_ok=True)
    target=out/'four-ordered-actual-source-observations.json'
    target.write_text(json.dumps(data,sort_keys=True,allow_nan=False)+'\n')
    print('FOUR_SIGNED_MATERIAL_SOURCE_REPRICES',
          json.dumps({k:data[k] for k in ('choices','feedback','referenceAndRound','continuous','parameters',
                                           'cutDirect','cutWithSupported','supported')},sort_keys=True),
          json.dumps(brief,sort_keys=True),digest(target),flush=True)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    run(args.root,args.out)
