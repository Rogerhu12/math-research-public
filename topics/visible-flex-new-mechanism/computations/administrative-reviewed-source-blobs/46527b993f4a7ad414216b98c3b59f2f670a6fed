"""Track selected 3/13/odd/odd indices and evaluate both true secondary cubic projections on each grid."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns

import numpy as np

from r935_four_even_height_spectral_coordinates_near_the_double_octic import Grid
from r935_recompute_the_quartic_and_two_secondary_works_on_four_mode_meridians import Works


def run(old,cfg,out,group):
    begin=monotonic_ns();excluded=0
    doc=dict(identity=cfg['identity'],group=group,static=cfg['static'],states=[],status='restoring',
             certification='floating half-line and azimuthal response diagnostic')
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def save():
        doc['exclusive_science_ns']=monotonic_ns()-begin-excluded
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n')
            p.replace(out/'summary.json')
        io(write)
    def emit(text,v):io(lambda:print('FOUR_MODE_OCTIC_SEARCH',group,text,v,flush=True))
    io(lambda:out.mkdir(exist_ok=True,parents=True))
    try:
        opts=cfg['search']
        if Q(old['sigma'])!=1:raise ValueError('the physical mean in the two tensors must equal one')
        levels=opts['levels']
        grids=[Grid(old,cfg,n,L) for n,L in levels]
        ranking=grids[0].candidates()
        if group==0:
            # Empirical normalization check at the authenticated parent, on every numerical grid.
            base=[]
            for g in grids:
                idx=[g.closest(j) for j in (3,13)]
                rec=Works(g,opts['angles'],[3,13],idx).data([])
                base.append(rec);emit('unmodified parent quartic',
                    dict(count=g.n,q_squared=[r['s'] for r in rec['roots']],reciprocity=rec['quartic_reciprocity']))
            doc['unmodified_parent']=base;save()
        for rank in range(group,len(ranking),opts['groups']):
            if rank>=opts['selected']:break
            score,modes,indices=ranking[rank]
            row=dict(rank=rank,linear_cost=float(score),modes=modes,indices=indices,levels=[])
            doc['states'].append(row)
            c=np.zeros(opts['coordinates']);prev=None
            try:
                for level,g in enumerate(grids):
                    c,test=g.fit(modes,indices,c,opts)
                    stage=dict(level=level,points=g.n,length=levels[level][1],coefficients=c.tolist(),spectral=test)
                    row['levels'].append(stage)
                    if test['norm']>opts['response_tolerance']:
                        emit('spectral tolerance unresolved',[rank,modes,level,test['norm']]);save();break
                    response=Works(g,opts['angles'],modes,indices).data(modes[2:])
                    stage['response']=response
                    stage['coefficient_change_from_previous']=None if prev is None else float(np.linalg.norm(c-prev))
                    prev=c.copy()
                    emit('four resolved numerical levels',dict(rank=rank,modes=modes,grid=g.n,
                         normalized=test['norm'],reciprocity=response['quartic_reciprocity'],
                         rays=[dict(x=r['x'],s=r['s'],couplings=[
                             [p['pairings'][str(k)] for k in modes[2:]] for p in r['axes']]) for r in response['roots']]))
                    save()
            except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as e:
                row['error']=repr(e);emit('candidate exception',[rank,repr(e)])
            save()
        doc['status']='all assigned profile attempts returned'
    finally:
        save();io(lambda:print('FOUR_MODE_OCTIC_SEARCH_EXCLUSIVE_NS',group,doc['exclusive_science_ns'],flush=True))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('static','config','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--group',type=int,required=True)
    a=p.parse_args();run(json.loads(a.static.read_text()),json.loads(a.config.read_text()),a.out,a.group)
