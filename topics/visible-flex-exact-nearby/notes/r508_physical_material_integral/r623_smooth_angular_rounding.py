"""Simultaneous angular rounding for the two R623 smooth 709 volume loads on P6."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

WEIGHTS = '3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'
SOURCE = '9bc9004f43bea2ee75404746de8c0fcbf484cdf04a841c96344e429dc1ec6276'
RESERVES = '1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3'
RHO = (4.79154174e-10, 2.43e-10)
RAYS = ((1.,0.),(0.,1.),(33/64,1.),(1.,-5/8))
UP = 1.00000002
DOWN = .99999998
TINY = 1.e-100


def member(folder, filename, identity=None):
    matches = list(folder.rglob(filename))
    if len(matches) != 1:
        raise ValueError(('missing or duplicate input', filename))
    f = matches[0]
    if identity:
        h = hashlib.sha256()
        with f.open('rb') as stream:
            for block in iter(lambda: stream.read(1024*1024), b''):
                h.update(block)
        if h.hexdigest() != identity:
            raise ValueError(('changed input', filename))
    return f


def one(nodes, weight, center, density, ray):
    # Sum both literal signed columns first. Multiplication by each of these
    # dyadic coefficients and accumulation are enclosed separately.
    h = np.diff(nodes)
    alpha = np.asarray(ray)
    mass = np.r_[1.,np.full(354,.5)]
    lam = (3*np.arange(355))**2
    raw = np.einsum('esjc,c->esj',center,alpha,optimize=False)
    cast = 2.e-15*np.einsum('esjc,c->esj',abs(center),abs(alpha),optimize=False)+TINY
    end = np.zeros((len(nodes),355))
    end[:-1] += raw[:,0]
    end[1:] += raw[:,1]
    cap = np.zeros_like(end)
    cap[:-1] += cast[:,0] + 2.e-15*abs(raw[:,0])
    cap[1:] += cast[:,1] + 2.e-15*abs(raw[:,1])
    endpoint = h[:,None]*mass*(weight[:,2,None]+weight[:,1,None]*lam)/56
    shared = np.zeros_like(end)
    shared[:-1] += endpoint
    shared[1:] += endpoint
    bubble = (4*weight[:,None,None,0]*mass[None,None,:]/
              (h[:,None,None]*np.arange(3,12,2)[None,:,None]))
    c2 = (np.sum((abs(end)+cap)**2/(shared*DOWN))+
          np.sum((abs(raw[:,2:])+cast[:,2:])**2/(bubble*DOWN)))*UP+TINY
    # density includes h and the component quadrature. It dominates the square
    # of each stored nodal angular rms as well as the sum of 709*num^2.
    level = np.einsum('esc,c->es',np.sqrt(density),abs(alpha))*UP+TINY
    split = np.sum(level**2/weight[:,[0,2]],axis=0)*UP+TINY
    common = np.sqrt(np.sum(split)/709)*UP+TINY
    # The endpoint and bubble pressures below have already summed all angular
    # orders in the physical dual normalization (1,2,...,2). The least
    # endpoint diagonal in that norm is at the constant mode.
    sup_d = np.array([1.,1.,2.,2.,2.,2.,2.])
    t = 1.e-11*np.sqrt(h[:,None])*(
        sup_d[None,:]*level[:,0,None]/h[:,None]+level[:,1,None])+TINY
    et = np.zeros(len(nodes))
    et[:-1] += t[:,0]
    et[1:] += t[:,1]
    ass2 = (np.sum(et**2/(shared[:,0]*DOWN))+
            np.sum(t[:,2:]**2/(bubble[:,:,0]*DOWN)))*UP+TINY
    den = float(alpha@alpha)*DOWN
    allcases = {}
    for factor in (1.,.1):
        bound = (np.sqrt(c2)+np.sqrt(ass2)+factor*common)*UP+TINY
        allcases[str(factor)] = dict(ordinaryJointUpper=bound,
                                     normalizedSquared=UP*bound**2/den+TINY)
    return dict(ray=list(ray),signedCenterSquared=c2,assemblySquared=ass2,
                oneTimesNumSquared=common**2*UP+TINY,
                paidDensityBySlot=split.tolist(),prices=allcases)


def solve(folder, out):
    with np.load(member(folder,'installed-weights.npz',WEIGHTS),allow_pickle=False) as z:
        nodes=z['nodes']; principal=z['principal']
    with np.load(member(folder,'two-negative-material-loads.npz',SOURCE),allow_pickle=False) as z:
        if not np.array_equal(z['nodes'],nodes):
            raise ValueError('different physical source grid')
        center=z['negativeResidual']; density=z['referenceDensitySquares']
    with np.load(member(folder,'extra-physical-principal-weights.npz',RESERVES),allow_pickle=False) as z:
        if not np.array_equal(z['nodes'],nodes):
            raise ValueError('different reserve grid')
        names=z['key'].tolist(); extra=z['extra']
    report=json.loads(member(folder,'two-negative-material-loads.json').read_text())
    if (report['output']!=SOURCE or
            [(report[k]['steps'],report[k]['packets']) for k in ('sn','ns')] !=
            [(13291,10),(18334,18)]):
        raise ValueError('different accumulated substep counts')
    if (center.shape!=(4119,7,355,2) or density.shape!=(4119,2,2) or
            np.min(density)<0 or not np.all(np.isfinite(density)) or
            not np.all(np.isfinite(center)) or not np.all(np.diff(nodes)>0)):
        raise ValueError('different joined angular or time representation')
    results={}
    for rho in RHO:
        baseline=(principal/34+rho)*(1-2.e-12)
        if np.min(baseline)<=0:
            raise ValueError('nonpositive baseline')
        results[str(rho)]={'original':[one(nodes,baseline,center,density,ray) for ray in RAYS]}
        for ray,i in zip(RAYS[2:],(4,9)):
            key='%g:%g:%d:%g:%g'%(rho,2.1e-6,i,.90,.065)
            used=extra[names.index(key)]
            weight=(principal/(2*(1+1/.90))+rho)*(1-2.e-12)
            weight[:,:2]+=.25*used*.99999999
            results[str(rho)][key]=one(nodes,weight,center,density,ray)
    doc=dict(source=SOURCE,weightSHA=WEIGHTS,reserveSHA=RESERVES,
             quadrature=11,physicalModeRange=[0,354],inverseMassSum=709,
             priceStatus={'1.0':'Original full per-node numerical budget, using joint synthesis and analysis.',
                          '0.1':'Sharper implementation bound conditional on the original scalar-power path and the stagewise proof.'},
             results=results,scope='Signed 709 volume on P6 on its actual wave intervals; turning pressure, genuine coefficient transfer and continuous complement are separate.')
    out.mkdir(exist_ok=True,parents=True)
    f=out/'angular-rounding-of-two-signed-material-loads.json'
    f.write_text(json.dumps(doc,sort_keys=True)+'\n')
    print('JOINT_ANGULAR_MATERIAL_ARITHMETIC',hashlib.sha256(f.read_bytes()).hexdigest(),json.dumps(doc,sort_keys=True),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path)
    parser.add_argument('out',type=Path)
    solve(**vars(parser.parse_args()))
