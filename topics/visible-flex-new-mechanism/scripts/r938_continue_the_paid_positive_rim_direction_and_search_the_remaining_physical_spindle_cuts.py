"""Resume the saved positive-cut program, preserving its two physical origin reads and full direction."""
import numpy as np
from r938_fit_the_actual_receiving_cut_and_both_spindle_meridians_on_one_eight_endpoint_manifold import cuts, base, margin_score, tangent


def find(c,opt,checkpoint,paid,y0):
    work=cuts.Grid(c,*opt['work']);guard=cuts.Grid(c,*opt['selection'])
    ng=c.g.n;nc=c.time_basis.shape[1]
    lo=np.r_[np.full(ng,-.74),np.full(c.na,-opt['radius_control_cap']),np.full(nc,-opt['time_control_cap']),
        opt['receiving_cut_range'][0]-c.Pstart,opt['length_interval'][0]-c.L0,opt['height_interval'][0]-c.H0]
    hi=np.r_[np.full(ng,1.8),np.full(c.na,opt['radius_control_cap']),np.full(nc,opt['time_control_cap']),
        opt['receiving_cut_range'][1]-c.Pstart,opt['length_interval'][1]-c.L0,opt['height_interval'][1]-c.H0]
    origin=np.zeros(c.n);y=origin.copy();trace=[]
    read=lambda z:[base.joint.summary(g,z) for g in (work,guard)]
    if not np.array_equal(y0,origin) or paid['status']!='entered' or paid['permanent_zero_knots']!=c.shared:
        raise ValueError('The saved first cut point is not the frozen origin')
    initial=paid['starting_registered_cut'];parent=paid['current']
    if parent!=initial['raw'] or initial['actual_P']!=c.Pstart or not base.joint.allowed(parent):
        raise ValueError('The two saved registration reads came from different initial coordinates')
    first,=paid['steps']
    if (first['slot']!=0 or first['travel_fraction']!=opt['first_cut_branches'][0] or first['selected']!=0
            or first['trials'] or first['center']!=origin.tolist() or first['program']['rows']!=1147
            or first['program']['unknowns']!=187 or first['program']['objective']!=opt['paid_first_objective']):
        raise ValueError('Unexpected first positive-cut linear program')
    paid_d=np.array(first['direction'],dtype=float)
    if paid_d.shape!=origin.shape or not np.all(np.isfinite(paid_d)):
        raise ValueError('The first archived direction is incomplete')
    current=parent;score=lambda r:margin_score(r,opt)
    checkpoint(y,trace,current,initial)
    for ix,(gb,ra,ti,cp,dl,dh) in enumerate(opt['cut_trusts']):
        trust=np.r_[np.full(ng,gb),np.full(c.na,ra),np.full(nc,ti),cp,dl,dh]
        # Start two genuinely different cuts from exactly the same saved geometry.
        # Once one has been selected, subsequent work follows its actual full registered field.
        branches=opt['first_cut_branches'] if not np.any(y) else [0.]
        center=y.copy();startscore=score(current)
        best=None
        for branch in branches:
            inherited=ix==0 and branch==first['travel_fraction']
            if inherited:
                d,r=paid_d,first['program']
            else:
                d,r=tangent(work,center,lo,hi,trust,branch,opt)
            entry=dict(method='actual continuous hard cut and two registered curves',slot=ix,travel_fraction=branch,
                restored_direction=inherited,center=center.tolist(),direction=None if d is None else d.tolist(),program=r,trials=[],selected=0.)
            trace.append(entry);checkpoint(y,trace,current,initial)
            if d is None:continue
            # The first positive full-amplitude candidate reached serialization but its
            # geometry was not saved. Reserve it as spent; use an untried amplitude.
            fractions=opt['untried_first_positive_fractions'] if inherited else opt['cut_fractions']
            if inherited and opt['cut_fractions'][0] in fractions:
                raise ValueError('Restored program would repeat the lost first physical trial')
            for a in fractions:
                q=center+a*d;z,history=base.restore(work,q,origin,lo,hi,trust,opt)
                trial=dict(factor=a,proposed=q.tolist(),restoration=history,feasible=z is not None)
                entry['trials'].append(trial)
                if z is not None:
                    rr=read(z);val=score(rr);P=c.cut_radius(z)
                    ok=base.joint.allowed(rr) and abs(P-c.Pstart)>=opt['minimum_new_cut']
                    trial.update(merit=val,actual=z.tolist(),admitted=bool(ok),P=float(P),H=float(c.H0+z[c.Hcol]),L=float(c.L0+z[c.Lcol]),
                        raw_physical=[r['physical_peak'] for r in rr],ends=[r['end_differences'] for r in rr])
                    if ok and (best is None or val<best[0]):best=(val,z,rr,a,len(trace)-1)
                checkpoint(y,trace,current,initial)
        if best is not None and (best[0]<startscore-1e-9 or (not np.any(y) and best[0]<=startscore+opt['new_branch_allowance'])):
            _,y,current,a,j=best;trace[j]['selected']=a;checkpoint(y,trace,current,initial)
        if np.any(y) and score(current)<opt['stop_at']:break
    return y,trace,current,initial
