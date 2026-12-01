"""Price material points that acquire an elliptic initial branch in a rejected physical trial."""
import numpy as np


def masks(old,new):
    changed=new['sign']!=old['sign']
    born=new['mask'] & (~old['mask']|changed)
    lost=old['mask'] & (~new['mask']|changed)
    kept=old['mask'] & new['mask'] & ~changed
    return born,lost,kept


def weak_rows(C,grid,grid_id,controls,trial):
    # Rebuild both masks and the positive debts for both actual fields.
    _,old_debt,old=grid.cone_debts(controls,True)
    _,new_debt,new=grid.cone_debts(trial,True)
    born,lost,kept=masks(old,new)
    e0=np.sum(np.maximum(old_debt,0.)**2,axis=0)
    e1=np.sum(np.maximum(new_debt,0.)**2,axis=0)
    delta=float(np.sum(e1)-np.sum(e0))
    entering=float(np.sum(e1[born]))
    retiring=float(np.sum(e0[lost]))
    surviving=float(np.sum(e1[kept]-e0[kept]))
    if abs(delta-(entering-retiring+surviving))>max(2e-10,1e-12*abs(delta)):
        raise ArithmeticError('elliptic mask partition disagrees with the full squared debt')
    rows={}
    checked=[]
    with grid.slice(0):
        native=grid.base[0]
        jets=[native[...,k,:]+grid.apply(controls,k)[0] for k in range(6)]
    for ix,iu in zip(*np.where(born & (e1>0))):
        at=(0,int(ix),int(iu));sign=float(new['sign'][ix,iu])
        six=np.array([d[ix,iu] for d in jets])
        values,vectors=C.principal(six)
        signed=sign*values
        for k in np.flatnonzero(signed<=min(signed)+1e-10):
            cov,value,pq=C.curvature_covectors(six,vectors[:,k],sign)
            # Retain half the baseline margin on its weak material ray. A
            # currently tiny positive value below the Gaussian cutoff may persist.
            cap=.5*value if value<0 else value
            scale=max(abs(value),1e-4)
            key=('witnessed-elliptic-entry',grid_id,*at,sign,
                 *np.round(np.outer(pq,pq).ravel(),10))
            jac=C.coefficient_row(grid,at,cov)
            if len(checked)<2:
                perturbation=trial-controls
                step=.01
                actual=[C.curvature_functional(C.actual_six(grid,controls+t*perturbation,at),pq,sign)
                        for t in (-step,step)]
                numerical=(actual[1]-actual[0])/(2*step)
                predicted=float((jac@perturbation.ravel())[0])
                error=abs(numerical-predicted)
                if error>max(2e-8,2e-6*abs(predicted)):
                    raise ArithmeticError(('newly elliptic actual weak-ray variation',predicted,numerical))
                checked.append(error)
            rows[key]=(jac/scale,(value-cap)/scale)
    return rows,dict(grid=grid_id,entering_points=int(np.sum(born)),loss_points=int(np.sum(lost)),
                     indebted_entering_points=int(np.sum(born & (e1>0))),weak_ray_fd=checked,
                     entering=entering,lost=retiring,retained_change=surviving,net=delta)


def separate(C,contacts,trial):
    total=sum(g.npoints for g in contacts.gs)
    aggregate={'entering':0.,'lost':0.,'retained_change':0.,'net':0.}
    first=len(contacts.walls)
    summary=[]
    for i,grid in enumerate(contacts.gs):
        rows,report=weak_rows(C,grid,i,contacts.c,trial)
        contacts.walls.update(rows)
        for name in aggregate:
            aggregate[name]+=report[name]/total
        summary.append(report)
    added=len(contacts.walls)-first
    C.R.emit('actual-positive-branch-mask-exchange',parent=C.R.sha(contacts.c),
             rejected_field=C.R.sha(trial),added_hard_rows=added,all_material_time_points=total,
             mean_decomposition=aggregate,weak_ray_fd=[x for s in summary for x in s['weak_ray_fd']],material_counts=[{k:v for k,v in s.items() if k.endswith('points')}
                                                          for s in summary])
    return added

def probe(C,direction_path,step):
    from argparse import ArgumentParser
    from pathlib import Path
    from types import SimpleNamespace
    p=ArgumentParser(allow_abbrev=False,add_help=False)
    for name in ('parent','shoulder','warm'):
        p.add_argument('--'+name,type=Path,required=True)
    for name in ('spans','modes','time-degree','radial','angles','phases'):
        p.add_argument('--'+name,type=int,required=True)
    a,_=p.parse_known_args()
    s=C.R.Space(a.shoulder,a.parent,a.spans,a.modes,a.time_degree)
    s.diameter_search=3.694
    s.curvature_search=2.704
    c=C.R.load_field(a.warm,s,observe=True)
    with np.load(direction_path,allow_pickle=False) as z:
        d=z['direction'].reshape(s.shape)
        if C.R.sha(d)!=str(z['direction_sha']) or C.R.sha(c)!=str(z['base']):
            raise ValueError('probe requires the actual saved rejected direction and parent')
    g=[C.R.B.Grid(s,a.radial+j,a.angles+k,a.phases+l,offset,'mask-probe-'+str(i))
       for i,(j,k,l,offset) in enumerate(((0,0,0,.5),(5,13,2,.231),(11,25,4,.137)))]
    contacts=SimpleNamespace(gs=g,c=c,walls={})
    separate(C,contacts,c+float(step)*d)
