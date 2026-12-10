"""Select additional distinct incoming cap fields from all 64 measured boundary heights."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import r634_two_cap_incidences as phys
from r634_additional_inward_physical_trials import PRIOR

LOW_ORDER={'south':[2,3,4,5,6,7,9],'north':[2,3,4,6,9,8,5]}
ANCHOR={'south':[2,4,5,6,7,9],'north':[2,3,6,9,8,5]}
PHASE=('south','north')
MAXIMUM=8

def inputs(work,side):
    old=phys.unique(work,side+'-five-complete-wave-cap-rows.npz')
    assert phys.digest(old)==PRIOR[side]
    bank=[]
    for report,expected in [('additional-turn-pressures.json',range(5,16)),('complete-turn-pressures-16-63.json',range(16,64))]:
        doc=json.loads(phys.unique(work,report).read_text())[side]
        p=phys.unique(work,doc['file'])
        assert phys.digest(p)==doc['sha256']
        with np.load(p,allow_pickle=False) as f:
            key='pressure' if 'pressure' in f else 'meanAndCosinePressure'
            J=f['orders']
            assert list(J)==list(expected)
            pressure=f[key]
            bank.append((f['physicalMidpointActions'],f['wholeObservationRadii'],
                         np.pad(pressure,((0,820-pressure.shape[0]),(0,0))),f['energyDual'],f['massDual'],doc['sha256']))
    with np.load(old,allow_pickle=False) as f:
        h=np.vstack((f['centers'],bank[0][0],bank[1][0]))
        e=np.vstack((f['radii'],bank[0][1],bank[1][1]))
    assert h.shape==e.shape==(64,66) and np.isfinite(h).all() and np.isfinite(e).all()
    return (h,e,np.hstack([b[2] for b in bank]),np.concatenate([b[3] for b in bank]),
            np.concatenate([b[4] for b in bank]),[b[5] for b in bank])

def choose(work,all_data):
    src=json.loads(phys.unique(work,'full-additional-physical-entries.json').read_text())
    assert src['physicalOrders']==[LOW_ORDER[s] for s in PHASE]
    (s,se),(n,ne)=[d[:2] for d in all_data]
    def prod(a,b,sign):
        return a[:,::2]@b[:,1::2].T+sign*a[:,1::2]@b[:,::2].T
    center=prod(n,s,-1)
    rad=prod(abs(n),se,1)+prod(ne,abs(s),1)+prod(ne,se,1)
    measured=np.ix_(LOW_ORDER['north'],LOW_ORDER['south'])
    center[measured]=.5*(np.asarray(src['hi'])+np.asarray(src['lo']))
    rad[measured]=.5*(np.asarray(src['hi'])-np.asarray(src['lo']))
    selected=[list(ANCHOR[side]) for side in PHASE]
    rest=[set(range(5,64))-set(LOW_ORDER[side]) for side in PHASE]
    history=[]
    for _ in range(MAXIMUM):
        J,I=selected
        A=center[np.ix_(I,J)]
        E=center-center[:,J]@np.linalg.solve(A,center[I,:])
        left=np.linalg.solve(A.T,center[:,J].T).T
        right=np.linalg.solve(A,center[I,:])
        # Prices and interpolation growth select trials only. Every final true entry
        # is produced by the later independent full-volume and two-cap test.
        rowcond=np.sqrt(1+(left*left).sum(axis=1))
        colcond=np.sqrt(1+(right*right).sum(axis=0))
        pool=[]
        for i in rest[1]:
            for j in rest[0]:
                score=abs(E[i,j])/(1+np.sqrt(max(rad[i,j],0))+.003*(i+j)**2)
                score=score/np.sqrt(rowcond[i]*colcond[j])
                pool.append((float(score),-i,-j))
        win,ni,nj=max(pool);i,j=-ni,-nj
        assert np.isfinite(win) and win>0
        J.append(j);I.append(i);rest[0].remove(j);rest[1].remove(i)
        history.append([i,j,float(E[i,j]),win])
    out={s:v[len(ANCHOR[s]):] for s,v in zip(PHASE,selected)}
    out.update(proposedPivots=history,originalMiddleObservations=66,
               conditionedOnActualSix=[ANCHOR[s] for s in PHASE])
    return out

def run(side,work,out):
    out.mkdir(parents=True,exist_ok=True)
    all_data=[inputs(work,s) for s in PHASE]
    which=choose(work,all_data)
    ids=np.asarray(which[side]);ncol=len(ids)
    _,_,h,rr,bb,identities=all_data[PHASE.index(side)]
    pressure=h[:,ids-5];r=rr[ids-5];b=bb[ids-5]
    assert ncol==MAXIMUM and pressure.shape==(820,ncol)
    assert not set(ids)&set(LOW_ORDER[side])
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
    p=out/(side+'-expanded-cap-waves.npz')
    np.savez_compressed(p,orders=ids,middle=middle,opposite=last,initialPressure=pressure,
                        energyDual=r,massDual=b)
    report=dict(side=side,selection=which,banks=phys.BANK_SHA,pressureSources=identities,
                endData=phys.digest(p),blocks=blocks,spans=list(map(str,cuts)),cells=len(cells))
    (out/'expanded-wave-index.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('EXPANDED_PHYSICAL_CAP_TRIALS',side,ids.tolist(),len(cells),phys.digest(p),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=PHASE)
    p.add_argument('work',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();run(args.side,args.work,args.out)
