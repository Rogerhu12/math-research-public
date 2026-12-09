"""Observe both Darboux volume forms on the actual continuous R618 response."""
import argparse
import json
from pathlib import Path

import numpy as np

from r628_complete_original_source_tests import RHO, one
from r628_darboux_null_test_pairings import cell, weights, allocate, ETA, XI
from r628_full_cauchy_response import load_input
from r623_phase_trials_on_skew_reactions import EXTRA, PRINCIPAL, member

UP = 1.0000005
DOWN = .999999
SCALE = np.array([8.03818554,7.82275949])
BETA = 18*(1+1/.065)/.0998


def up(x):
    return float(np.nextafter(float(x)*UP+1e-138,np.inf))


def row_majorants(matrices, W, width):
    # For a positive vector v, diag((Mv)/v)-M has a sum-of-squares form
    # with nonnegative coefficients M_ij v_i v_j, for every symmetric
    # entrywise nonnegative matrix. Numerical eigenvectors are only choices of v.
    p=(.061151*width*UP)**2
    beta=BETA*UP
    zslots=np.stack((p,np.ones_like(p),1062**2*p),axis=1)
    def one_set(v):
        v=np.maximum(abs(v),1e-75)
        diag=(np.einsum('ijk,ik->ij',matrices,v)/v)*UP+1e-115
        cost=np.max(diag/W,axis=1)+beta*np.sum(diag*zslots,axis=1)
        return diag,cost*UP
    diag,best=one_set(np.ones_like(W))
    for b in [0.,.5,1.,2.,8.]:
        # Equalize the trial load in the retained metric and the zero-node cost.
        scale=np.sqrt(1/W+b*beta*zslots)
        scaled=matrices*scale[:,:,None]*scale[:,None,:]
        vec=np.linalg.eigh(scaled)[1][:,:,-1]
        trial,c=one_set(scale*abs(vec))
        choose=c<best
        diag[choose]=trial[choose];best[choose]=c[choose]
    return diag,best


def estimate(M,W,width,field_bound,shell,gamma,xi,trial,pcal):
    diag,cost=row_majorants(M,W,width)
    cap=width*np.sum(diag*field_bound**2,axis=1)*UP
    records=[]
    for t in np.unique(np.quantile(cost,[0,.25,.5,.75,.9,.95,.975,.99,.995,.999,1])):
        # Split the actual test majorant. An error in a floating quotient
        # can only increase the allowance made on the complementary portion.
        keep=np.minimum(1,t/np.maximum(cost,1e-120))
        keep_hi=np.minimum(1.,keep*UP+1e-135)
        keep_lo=np.clip(keep*DOWN-1e-135,0,1)
        keep_lo[keep==1.]=1.-2e-14
        if t==cost.max():keep_lo[:]=keep_hi[:]=1.
        D=diag*keep_hi[:,None]*UP
        tested=np.sqrt(np.max(cost*keep_hi)*UP)*gamma
        known=trial*np.sqrt(np.max(D)*UP)+xi*(pcal*np.sqrt(np.max(D)*UP)
                            +.0036*np.sqrt(np.max(D[shell])*UP))
        price=up((tested+known)**2+np.sum((1-keep_lo)*cap)*UP)
        records.append(dict(threshold=float(t),squared=price,dualSquare=up(np.max(cost*keep_hi)),
            known=up(known),implicit=up(tested)))
    best=min(records,key=lambda r:r['squared'])
    return best,int(np.argmax(cost)),up(cost.max())


def main(root,out):
    n,physical,rows=load_input(one(root,'all-material-real-jets.npz'),
                               one(root,'full-material-coefficient-budgets.json.gz'))
    with np.load(one(root,'two-wave-hessians-and-radial-jumps.npz')) as d:
        if not np.array_equal(d['nodes'],n):raise ValueError('different physical waves')
        q,jump,cut=d['derivatives'],d['jumps'],d['outer']
    original=json.loads(one(root,'null-lagrangian-pairings.json').read_text())
    response=json.loads(one(root,'shared-gauge-response.json').read_text())
    with np.load(member(root,'installed-weights.npz',PRINCIPAL)) as p:
        if not np.array_equal(p['nodes'],n):raise ValueError('different principal weight')
        pr=p['principal']
    with np.load(member(root,'extra-physical-principal-weights.npz',EXTRA)) as e:
        if not np.array_equal(e['nodes'],n):raise ValueError('different recovered surplus')
        ex=e['extra'][e['key'].tolist().index(response['negativeRay'])]
    mu=RHO[0]
    if response['negativeRay']!='4.79154e-10:2.1e-06:9:0.9:0.065':raise ValueError('wrong physical contraction')
    weight=pr/(2*(1+1/.90))+mu;weight[:,:2]+=ex/4
    W=weight[:,[2,0,1]]*DOWN
    h=np.diff(n);wide=(h+2e-13)*UP
    gamma=up(response['postControlSource']+response['gaugeGain']*response['postControlGauges'])
    xi=up(response['control'])
    E=2.538909e-9
    tt=4.395e-17;pcal=1.236115e-5+3.358096e-11*31.433103+1.002192e-11*95.329815
    eta=up((tt+xi*pcal+8.546210e-14)/16)
    pars=[weights(r,y) for r,y in zip(rows,physical,strict=True)]
    mats=np.stack([cell(p,v)[0] for p,v in zip(pars,q,strict=True)])
    if not np.isfinite(mats).all() or mats.min()<0:raise ValueError('invalid physical majorant')
    w=np.array([r['G']['w'] for r in rows])
    b=np.stack((np.minimum(physical[:,0],np.sqrt(709*1.1)*E),
        np.minimum(w*physical[:,1],w*w*physical[:,6]),
        np.minimum.reduce([w*physical[:,2],w*w*physical[:,7],np.full(len(w),615*E)])),axis=1)*UP
    shell=np.asarray([bool(r['G']['shell']) for r in rows])
    held_support=shell.copy()
    held_support[3142:3159]=True
    density=np.array([p['J']*p['iw']**2 for p in pars])*UP
    node=np.zeros_like(jump);node[1:-1]=np.minimum(density[:-1],density[1:])[:,None]*jump[1:-1]*UP
    result=[]
    for j in range(2):
        mat=mats[:,:,:,j].copy()
        edges=.5*(node[:-1,j]+node[1:,j])*(1063+1/(h*DOWN))*UP
        # The first endpoint estimate is a local H1 energy price, not a pointwise
        # term. Its discarded part must use that same H1 estimate.
        full=mat+edges[:,None,None]*np.eye(3)[None,:,:]
        co,at,cost=estimate(full,W,wide,b,held_support,gamma,xi,tt,pcal)
        f=np.max(mat.sum(axis=2),axis=1)+edges
        global_square=up(allocate(f,wide*np.sum(b*b,axis=1),E))
        scalar=up(.5*min(global_square,co['squared']))
        o=original['results'][j]
        if o['test']!=[1,3][j]:raise ValueError('test coefficient ordering')
        # The original absolute mixed coefficients are linear in the independent
        # local metric jet, with other factors bounded on the entire old segment.
        # For the pure metric pair they are quadratic in that jet.
        ratios=np.maximum(eta/ETA, np.where(shell,xi/XI,0.))*UP
        mc=np.array([p['pm']*np.hypot(x[1,j],x[2,j]) for p,x in zip(pars,q)])
        mv=np.array([p['vm']*x[0,j] for p,x in zip(pars,q)])
        mix=up(E*np.sqrt(wide@(ratios**2*(mc**2+mv**2))))
        pp=np.array([p['mp']*x[1,j]+p['mv']*x[0,j] for p,x in zip(pars,q)])
        metric=up(.5*wide@(ratios**2*pp))
        boundary=up(o['free']+o['outerNew']+o['polar'])
        all=up(scalar+mix+metric+boundary)
        result.append(dict(test=o['test'],worstCell=at,worstSquaredObservation=cost,
            split=co,wholeH1Square=global_square,scalarVolumeAndJumps=scalar,mixed=mix,
            metricSelf=metric,allBoundary=boundary,total=all,normalized=up(all/SCALE[j])))
    report=dict(control=xi,scaledBackMetric=eta,sourceWithGauges=gamma,tested=result)
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print('R628_ORDERED_QUADRATIC_OBSERVATIONS',json.dumps(report),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path)
    arg=p.parse_args();main(arg.input,arg.output)
