"""Allocate a verified part of the local material principal form to two physical residuals."""
import argparse
import io
import json
import zipfile
from pathlib import Path

import numpy as np

from r607_negative_wave_trials import NORTH, SOUTH
from r607_south_physical_dtn import digest
from r623_correlated_material_tests import DIRECTIONS
from r623_material_gram_dual_residual import geometry, one
from r623_negative_residual_material_weights import WEIGHTS, RHO
from r623_typed_material_pairings import rates

BANK = '68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868'
FEATURES = 'a5050c589c5035ad2278057eac4135d3d8ad91a107a6a2db70308d5d45e0d67d'
UP = 1.00000001
DOWN = .99999999
TINY = 1.e-100
CASES = ((1.e-6, .25), (1.9e-6, .25), (2.1e-6, .25))
YOUNG = ((1/16,1/16),(.50,.40),(.85,.10),(.90,.065),(1/16,.85))
RAYS = (4, 9)


def read_witnesses(path):
    if digest(path) != FEATURES:
        raise ValueError('different preserved feature archive')
    with zipfile.ZipFile(path) as z:
        m = [i for i in z.infolist() if i.file_size == 8 + 4119*12*8]
        if len(m) != 1:
            raise ValueError('missing or duplicate wave-energy member')
        data = z.read(m[0])
    import hashlib
    if hashlib.sha256(data).hexdigest() != BANK or data[:8] != b'MEREN001':
        raise ValueError('incorrect full material wave energies')
    return np.frombuffer(data[8:], dtype='<f8').reshape(-1, 12)


def certify(room, cap, density, objective, base, fraction):
    active = room > 0
    # The numerical minimizer only selects a particular diagonal multiplier.
    # Every selected entry and its global trace are rechecked below.
    def choose(lam):
        wanted = np.sqrt(np.maximum(objective, 0.) * fraction /
                         np.maximum(lam * density, 1.e-150))
        return np.clip((wanted-base) / fraction, 0., room)
    left, right = 0., 1.
    while np.sum(choose(right)*density) > .999999*cap:
        right *= 2.
    for _ in range(90):
        mid = (left+right)*.5
        if np.sum(choose(mid)*density) > .999999*cap:
            left = mid
        else:
            right = mid
    selected = choose(right)*DOWN
    if np.any(selected[~active] != 0) or np.any(selected > room):
        raise ValueError('requested source weight outside physical allowance')
    trace = UP*float(np.sum(density*selected)) + TINY
    if not trace < cap or not cap/35 < 6.32113e-8:
        raise ValueError('original two-mode physical pivot would be exhausted')
    return selected, trace


def nominal_body(nodes,source,weights):
    """Absolute removal price of the small, signed reference P6 volume rows."""
    if digest(source)!='9bc9004f43bea2ee75404746de8c0fcbf484cdf04a841c96344e429dc1ec6276':
        raise ValueError('different original signed 709 low load')
    with np.load(source,allow_pickle=False) as z:
        if not np.array_equal(nodes,z['nodes']):
            raise ValueError('different original source grid')
        center=z['negativeResidual']
        radius=z['coefficientMomentRadius']
        density=z['referenceDensitySquares']
        pads=z['rootPadSquares']
    m=np.r_[1.,np.full(354,.5)]
    freq2=(3*np.arange(355))**2
    h=np.diff(nodes)
    k=weights[:,2,None]+weights[:,1,None]*freq2
    perEnd=h[:,None]*m*k/56
    shared=np.zeros((len(nodes),355))
    shared[:-1]+=perEnd;shared[1:]+=perEnd
    wb=(4*m[None,None,:]*weights[:,None,None,0]/
        (h[:,None,None]*np.arange(3,12,2)[None,:,None]))*DOWN
    cases=[]
    for col in range(2):
        c=center[:,:,:,col]
        ep=np.zeros_like(shared)
        ep[:-1]+=c[:,0];ep[1:]+=c[:,1]
        ep=abs(ep)*UP
        roundEnd=np.zeros_like(shared)
        roundEnd[:-1]+=radius[:,0,col,None]+3e-15*abs(c[:,0])
        roundEnd[1:]+=radius[:,1,col,None]+3e-15*abs(c[:,1])
        # Preserve the exact signed addition at every shared radial node.
        # An entrywise budget covers the two binary64 additions.
        mode=(np.sum((ep+3e-15*roundEnd)**2/(shared*DOWN))+
              np.sum(c[:,2:]**2/wb))*UP+TINY
        err=(np.sum(roundEnd**2/(shared*DOWN))+
             np.sum(radius[:,2:,col,None]**2/wb))*UP+TINY
        # Independent complete integral bound; no Fourier/radial mode is dropped.
        gR=(float(np.sum(density[:,0,col]/weights[:,0]+
                         density[:,1,col]/weights[:,2]))*UP+TINY)
        # The old pad fee is only a fallback; the tiny true turning cap and
        # the localized padded form have separate physical norm measurements.
        pad=float(np.sum(pads[:,:,col]/weights))*UP+TINY
        cases.append(dict(signedP6=mode,storedRowArithmetic=err,
            allModelP6=min((np.sqrt(mode)+np.sqrt(err))**2*UP,gR),
            allModelH1=gR,oldPadWeighted=pad))
    return cases


def evaluate(weights, scores, features, clock, gauss, roots, groups, out):
    wave = read_witnesses(features)
    if digest(weights) != WEIGHTS:
        raise ValueError('different original common weights')
    with np.load(weights, allow_pickle=False) as z:
        nodes = z['nodes']; principal = z['principal']
    if not np.array_equal(nodes[:-1], wave[:, 0]) or not np.array_equal(nodes[1:], wave[:, 1]):
        raise ValueError('unaligned physical grids')
    nr = len(nodes)-1
    A, B, old = geometry(gauss, clock, roots)
    d = rates(A, B, old, gauss, groups)
    # Only fully contained cells are used. In this interior the actual and
    # R608 substituted Hessians give exactly the same D,S,G (chi=1).
    ix = np.flatnonzero((nodes[:-1] >= SOUTH[1]) & (nodes[1:] <= NORTH[0]))
    kmin = np.maximum(0., ((principal-np.array([1.e-10,1.e-10,1.e-9])) / .05)*DOWN-TINY)
    excess = np.zeros((nr,2)); mixed = np.zeros(nr)
    for i in ix:
        l,r=nodes[i:i+2]
        a = A.searchsorted(l,'right')-1; b=B.searchsorted(r,'left')+1
        if a<0 or b>len(A) or a>=b:
            raise ValueError(('missing original clock',i))
        # MEREN001 last four slots are the original full retained OPERATOR
        # compression estimates, including the time cubic and angular tails.
        D,S,G = (d[a:b,:3].max(axis=0)+wave[i,8:11])*UP+TINY
        excess[i] = (kmin[i,:2]-[D,G])*DOWN-TINY
        mixed[i] = S
    # Use outward costs for the whole signed test pair. Their squared norms
    # are integrated on each entire element and already include all 355 modes.
    q2 = np.stack((wave[:,2]**2+wave[:,3]**2,wave[:,4]**2+wave[:,5]**2),axis=1)*UP+TINY
    energy=[]; incident=[]
    for side in ('south','north'):
        with np.load(one(scores,side+'-negative-weak-source-energy.npz'),allow_pickle=False) as z:
            if not np.array_equal(z['directions'],DIRECTIONS):
                raise ValueError('different residual directions')
            energy.append((z['nodes'],z['slotSquared']))
            incident.append(z['high'])
    if not np.array_equal(np.r_[energy[0][0],energy[1][0][1:]],nodes):
        raise ValueError('different source grid')
    F = np.concatenate([x[1] for x in energy])
    rawHigh=np.concatenate(incident)
    high=np.einsum('edp,wd->ewp',rawHigh,abs(DIRECTIONS))
    hw=np.stack((high[:,:,0]+high[:,:,1],high[:,:,2]+high[:,:,3],high[:,:,4]),axis=-1)**2*UP+TINY
    if F.shape!=(nr,4,len(DIRECTIONS),3) or np.min(F)<0:
        raise ValueError('different physical residual orientation')
    norm2 = np.sum(DIRECTIONS**2,axis=1)
    prior=one(scores,'combined-negative-weak-source-energy.json')
    if digest(prior)!='d7a092e02e8b84c8ab83dc0a06bfc682c13e9f97f76116f2a40124269e479a33':
        raise ValueError('different complete negative source readout')
    checked=json.loads(prior.read_text())['answers']
    for j,rho in enumerate(RHO):
        w=(principal/34+rho)*(1-2.e-12)
        computed=np.sum(F/w[:,None,None,:],axis=(0,3))/norm2[None,:]
        if not np.allclose(computed,checked[j]['normalizedSquared'],rtol=2.e-6,atol=1.e-90):
            raise ValueError('the two signed meridians differ from their previous complete source energies')
    nominal=one(scores,'two-negative-material-loads.npz')
    original={}
    for rho in RHO:
        w=(principal/34+rho)*(1-2.e-12)
        original[str(rho)]=dict(body=nominal_body(nodes,nominal,w),
            highOnly=(np.sum(hw/w[:,None,:],axis=(0,2))*UP/norm2+TINY).tolist())
    # The same four physical ports and their two scalar endpoints are used.
    # Include the independently normalized eta discrepancy on the weak side.
    for bw,bz in YOUNG:
        for w0,w1,z0,z1,old_mu,new_mu in (
            (.001839096,1.463023e-7,.00004815194,2.353897e-11,1e-9,3e-10),
            (.002062864,1.442909e-7,.00004815199,2.353897e-11,1e-7,9e-8)):
            weak=np.array([w0+(1.6e-7)**2*(1/new_mu-1/old_mu),w1])
            spent=(4*(1+bw)*weak+18*(1+bz)*np.array([z0,z1])/.0998+1e-8)*UP
            if np.any(spent>=np.array([.025,.000002])):
                raise ArithmeticError('original material parameter pivot reserve')
    best={}; keep={}
    diag0,diag1=excess.T
    active=(diag0>0)&(diag1>0)&(diag0*diag1>mixed**2*UP+TINY)
    for wfrac in (0.,.15,.35,.55,.75,.95):
        room=np.zeros_like(excess)
        room[active,0]=wfrac*np.maximum(0.,diag0[active]-mixed[active]**2*UP/diag1[active])*DOWN
        remain=diag0[active]-room[active,0]
        room[active,1]=np.maximum(0.,diag1[active]-mixed[active]**2*UP/remain)*DOWN
        if np.any((diag0[active]-room[active,0])*(diag1[active]-room[active,1])<mixed[active]**2):
            raise ArithmeticError('unpaid mixed multiplier')
        for rho in RHO:
            for bw,bz in YOUNG:
                base=(principal/(2*(1+1/bw))+rho)*(1-2.e-12)
                for cap,fraction in CASES:
                    for ray in RAYS:
                        # Both original scalar orientations use the same choice
                        # on a ray. The orthogonal field channels are also saved.
                        obj=np.maximum(F[:,0,ray,:2],F[:,1,ray,:2])
                        used,tr=certify(room,cap,q2,obj,base[:,:2],fraction)
                        new=base.copy();new[:,:2]+=fraction*used*DOWN
                        e=np.sum(F/new[:,None,None,:],axis=(0,3))*UP/norm2[None,:]+TINY
                        value=max(e[0,ray],e[1,ray])
                        key='%g:%g:%d:%g:%g'%(rho,cap,ray,bw,bz)
                        if key not in best or value<best[key]['target']:
                            best[key]=dict(rho=rho,witnessTrace=tr,rankTwoPrice=UP*tr/35,
                                pivotRemainingLower=(6.32113e-8-UP*tr/35)*DOWN,
                                ray=DIRECTIONS[ray].tolist(),radialFraction=wfrac,weakYoung=bw,zeroYoung=bz,zeroMultiplier=18*(1+1/bz)*UP,
                                beforeExtra=float(max(np.sum(F[:,ori,ray,:]/base)*UP/norm2[ray] for ori in (0,1))),
                                sourceShare=fraction,target=float(value),
                                oldTarget=float(max(checked[RHO.index(rho)]['normalizedSquared'][ori][ray] for ori in (0,1))),
                                normalizedByChannel=e[:,ray].tolist(),activeCells=int(active.sum()))
                            keep[key]=used
    out.mkdir(parents=True,exist_ok=True)
    dest=out/'extra-physical-principal-weights.npz'
    names=sorted(keep)
    np.savez_compressed(dest,nodes=nodes,key=names,extra=np.stack([keep[k] for k in names]))
    doc=dict(originalSource=original,physicalFrames=best,source='Two R623 loads on the fixed negative bank only.',
        interval=[float(SOUTH[1]),float(NORTH[0])],weights=digest(dest),wave=BANK)
    f=out/'actual-negative-source-principal-reserves.json'
    f.write_text(json.dumps(doc,sort_keys=True)+'\n')
    print('TRUE_NEGATIVE_PRINCIPAL_RESERVES',digest(f),json.dumps(doc,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('weights','scores','features','clock','gauss','roots','groups','out'):
        p.add_argument(name,type=Path)
    evaluate(**vars(p.parse_args()))
