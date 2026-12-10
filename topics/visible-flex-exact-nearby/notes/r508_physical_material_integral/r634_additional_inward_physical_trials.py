"""Select new trial incidences with the existing middle seeds, and propagate only the new material waves."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

import r634_two_cap_incidences as phys

PRIOR={'south':'2010a7c15a8fe2c67f6c233671dc322060abdb6378c4723a81ca35650e556cde',
       'north':'c92a583e6964a0f604fa478582f9cfcbc1b6f31bf23e00dee7622a51c589b24a'}


def selected(work,number):
    info=json.loads(phys.unique(work,'additional-turn-pressures.json').read_text())
    dim=None
    data=[]
    for side in ('south','north'):
        p=phys.unique(work,side+'-five-complete-wave-cap-rows.npz')
        assert phys.digest(p)==PRIOR[side]
        q=phys.unique(work,info[side]['file'])
        assert phys.digest(q)==info[side]['sha256']
        with np.load(p,allow_pickle=False) as old,np.load(q,allow_pickle=False) as add:
            j=add['orders']
            assert np.array_equal(j,np.arange(5,5+len(j)))
            a=np.concatenate((old['centers'],add['physicalMidpointActions']))
            err=np.concatenate((old['radii'],add['wholeObservationRadii']))
        assert a.shape==err.shape==(5+len(j),66)
        if dim is None:dim=len(a)
        assert dim==len(a)
        data.append((a,err))
    (s,se),(n,ne)=data
    # Canonical mid data are adjacent unit height / unit momentum. Only a trial
    # selection uses the P32 Wronskian. The later full physical action is independent.
    def skew(x,y):return x[:,::2]@y[:,1::2].T-x[:,1::2]@y[:,::2].T
    def mag(x,y):return x[:,::2]@y[:,1::2].T+x[:,1::2]@y[:,::2].T
    center=skew(n,s)
    rad=mag(abs(n),se)+mag(ne,abs(s))+mag(ne,se)+1e-12*(mag(abs(n),abs(s))+1.)
    # Correlated complete-cap rows choose a small set of supplemental physical
    # inputs by the central Schur pivot. All later tests take the full entry errors.
    ind=[2,3,4];jd=[2,3,4];scores=[]
    for _ in range(min(number,dim-5)):
        anchor=center[np.ix_(ind,jd)]
        if np.linalg.cond(anchor)>1e10:break
        bc=center[:,jd]@np.linalg.solve(anchor,center[ind,:])
        scores_now=[]
        for i in range(5,dim):
            for j in range(5,dim):
                if i in ind or j in jd:continue
                score=abs(center[i,j]-bc[i,j])/(1.+np.sqrt(rad[i,j])+.003*(i+j)**2)
                scores_now.append((score,-i,-j))
        _,i,j=max(scores_now);ind.append(-i);jd.append(-j);scores.append(float(_))
    if len(ind)<4:raise ArithmeticError('middle selection returned no supplemental inputs')
    return {'south':jd[3:],'north':ind[3:],'selectionScores':scores,'seedDimension':66}


def run(side,work,out,ncol):
    out.mkdir(parents=True,exist_ok=True)
    which=selected(work,ncol);ids=np.asarray(which[side]);ncol=len(ids)
    info=json.loads(phys.unique(work,'additional-turn-pressures.json').read_text())[side]
    path=phys.unique(work,info['file'])
    assert phys.digest(path)==info['sha256']
    with np.load(path,allow_pickle=False) as p:
        at=np.searchsorted(p['orders'],ids)
        assert np.array_equal(p['orders'][at],ids)
        pressure=p['meanAndCosinePressure'][:,at]
        r=p['energyDual'][at];b=p['massDual'][at]
    assert pressure.shape==(772,ncol)
    base=phys.unique(work,'material-eight-shard-0-47927124421/rows.bin').parent.parent
    bank=phys.CollarBank(base,phys.SOUTH[0]-1e-13,phys.NORTH[1]+1e-13)
    assert bank.files=={f'material-eight-shard-{i}-47927124421':h for i,h in enumerate(phys.BANK_SHA)}
    south=side=='south'
    flow=phys.FourierFlow(bank,phys.ORDER,2048,ncol)
    state=np.zeros((phys.ORDER+1,ncol,2))
    state[ids,np.arange(ncol),0]=flow.lam[ids]
    state[:,:,1]=(1 if south else -1)*pressure[:phys.ORDER+1]
    cuts=list(map(Q,(phys.SOUTH[0],phys.SOUTH[1])))+[phys.MID]+list(map(Q,(phys.NORTH[0],phys.NORTH[1])))
    cells=[]
    for i,(header,*_) in enumerate(bank.rows):
        a,b0=map(Q,header[:2])
        for k in range(4):
            u,v=max(a,cuts[k]),min(b0,cuts[k+1])
            if u<v:cells.append((i,u,v,k))
    if not south:cells.reverse()
    assert len(cells)==3933
    previous=cuts[0 if south else -1];batch=[];blocks=[];last=None;middle=None
    for it,(i,l,h,k) in enumerate(cells):
        incoming,ex=(l,h) if south else (h,l)
        assert previous==incoming
        if k in (0,3):
            y=flow.physical(state)
            ctrl=np.broadcast_to(y,(4,)+y.shape).copy()
        else:
            state,ctrl=phys.step(flow,i,l,h,state,south)
        named=ctrl if south else ctrl[::-1]
        assert np.isfinite(ctrl).all() and (last is None or np.array_equal(last,named[0]))
        last=named[-1].copy()
        if ex==phys.MID:middle=last.copy()
        batch.append(((float(i),float(l),float(h),float(k)),ctrl))
        if len(batch)==64 or it==len(cells)-1:
            t=out/f'literal-{len(blocks):03d}.npz'
            np.savez_compressed(t,indices=np.array([e[0] for e in batch]),controls=np.array([e[1] for e in batch]))
            blocks.append((t.name,phys.digest(t),len(batch)));batch=[]
        previous=ex
    assert previous==cuts[-1 if south else 0] and middle is not None
    p=out/(side+'-new-cap-waves.npz')
    np.savez_compressed(p,orders=ids,middle=middle,opposite=last,initialPressure=pressure,
                        energyDual=r,massDual=b)
    report=dict(side=side,selection=which,banks=phys.BANK_SHA,pressureSource=info['sha256'],
                endData=phys.digest(p),blocks=blocks,spans=list(map(str,cuts)),cells=len(cells))
    (out/'literal-wave-index.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('NEW_PHYSICAL_CAP_TRIALS',side,ids.tolist(),len(cells),phys.digest(p),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=('south','north'))
    p.add_argument('work',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--columns',type=int,default=4)
    a=p.parse_args();run(a.side,a.work,a.out,a.columns)
