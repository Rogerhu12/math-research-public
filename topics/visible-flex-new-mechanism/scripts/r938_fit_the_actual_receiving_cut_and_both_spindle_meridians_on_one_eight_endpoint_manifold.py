"""Search the continuous ruling label jointly with the two physically registered mirror curves."""
import numpy as np
from scipy.optimize import linprog
import r938_fit_the_real_spindle_transition_times_on_the_eight_physical_endpoint_constraints as base
import r938_change_the_actual_registered_spindle_rim_and_both_mirror_exit_curvatures_on_one_common_bridge as cuts


def margin_score(reads,opt):
    def excess(report):
        z=[max(0.,r['maximum']+opt['requested_headroom'].get(k,0.))
           for k,r in report['families'].items() if not k.startswith('Bernstein_')]
        return max(z)+.035*np.linalg.norm(z)
    return max(excess(r) for r in reads)


def tangent(grid,y,lo,hi,trust,travel,opt):
    c=grid.model
    rows,b,details=base.rows(grid,y)
    offset=0
    for name,n in details.items():
        b[offset:offset+n]-=opt['requested_headroom'].get(name,0.)
        offset+=n
    if offset!=len(b):raise ValueError('Row and reserve layout changed')
    n=c.n;E=grid.ends(y,True);G=np.vstack([g for g,h in rows]);elastic=np.concatenate([h for g,h in rows])
    eye=np.eye(n);A=np.vstack((np.column_stack((G*trust,np.zeros((len(G),n)),elastic)),
        np.column_stack((eye,-eye,np.zeros(n))),np.column_stack((-eye,-eye,np.zeros(n)))))
    low=np.maximum(-1.,(lo-y)/trust);high=np.minimum(1.,(hi-y)/trust)
    if travel:
        if travel>0:low[c.Pcol]=max(low[c.Pcol],travel)
        else:high[c.Pcol]=min(high[c.Pcol],travel)
    bounds=list(zip(low,high))+[(0.,1.)]*n+[(0.,None)]
    if np.any(high<low):return None,dict(status='Receiving cut outside the permitted interval')
    r=linprog(np.r_[np.zeros(n),np.full(n,opt['displacement_cost']/n),1.],
        A_ub=A,b_ub=np.r_[b,np.zeros(2*n)],A_eq=np.column_stack((E[1]*trust,np.zeros((8,n+1)))),b_eq=-E[0],bounds=bounds,
        method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    return (r.x[:n]*trust if r.success else None),dict(status=r.message,
        objective=float(r.fun) if r.success else None,rows=len(A),unknowns=A.shape[1],families=details)


def find(c,opt,checkpoint):
    work=cuts.Grid(c,*opt['work']);guard=cuts.Grid(c,*opt['selection'])
    ng=c.g.n;nc=c.time_basis.shape[1]
    lo=np.r_[np.full(ng,-.74),np.full(c.na,-opt['radius_control_cap']),np.full(nc,-opt['time_control_cap']),
        opt['receiving_cut_range'][0]-c.Pstart,opt['length_interval'][0]-c.L0,opt['height_interval'][0]-c.H0]
    hi=np.r_[np.full(ng,1.8),np.full(c.na,opt['radius_control_cap']),np.full(nc,opt['time_control_cap']),
        opt['receiving_cut_range'][1]-c.Pstart,opt['length_interval'][1]-c.L0,opt['height_interval'][1]-c.H0]
    origin=np.zeros(c.n);y=origin.copy();trace=[]
    read=lambda z:[base.joint.summary(g,z) for g in (work,guard)]
    parent=read(origin);score=lambda r:margin_score(r,opt)
    step=np.zeros(c.n);step[c.Pcol]=3.e-6
    plus=work.ends(step,False);minus=work.ends(-step,False);j=work.ends(y,True)[1][:,c.Pcol]
    e=float(np.max(abs((plus-minus)/(2*step[c.Pcol])-j)))
    xp=work.world(step,False)[0];xm=work.world(-step,False)[0];jp=work.world(y,True)[1][:,:,c.Pcol]
    actual=float(np.max(abs((xp-xm)/(2*step[c.Pcol])-jp)))
    initial=dict(actual_P=float(c.Pstart),old_circumferential_error=c.old_end_shape_error.tolist(),
        old_rim_reconstruction=c.cut.original_error.tolist(),fast_port=c.cut.fast_registration_error.tolist(),
        full_curve_P_column_error=actual,terminal_P_column_error=e,raw=parent)
    if max(e,actual)>opt['cut_jacobian_tolerance']:raise ArithmeticError('The new physical cut derivative disagrees with its finite variation: '+str((e,actual)))
    if not base.joint.allowed(parent):raise ValueError('Restored physical point failed its own endpoint or curvature guard')
    current=parent;checkpoint(y,trace,current,initial)
    for ix,(gb,ra,ti,cp,dl,dh) in enumerate(opt['cut_trusts']):
        trust=np.r_[np.full(ng,gb),np.full(c.na,ra),np.full(nc,ti),cp,dl,dh]
        # Start two genuinely different cuts from exactly the same saved geometry.
        # Once one has been selected, subsequent work follows its actual full registered field.
        branches=opt['first_cut_branches'] if not np.any(y) else [0.]
        center=y.copy();startscore=score(current)
        best=None
        for branch in branches:
            d,r=tangent(work,center,lo,hi,trust,branch,opt)
            entry=dict(method='actual continuous hard cut and two registered curves',slot=ix,travel_fraction=branch,
                center=center.tolist(),direction=None if d is None else d.tolist(),program=r,trials=[],selected=0.)
            trace.append(entry);checkpoint(y,trace,current,initial)
            if d is None:continue
            for a in opt['cut_fractions']:
                q=center+a*d;z,history=base.restore(work,q,origin,lo,hi,trust,opt)
                trial=dict(factor=a,proposed=q.tolist(),restoration=history,feasible=z is not None)
                entry['trials'].append(trial)
                if z is not None:
                    rr=read(z);val=score(rr);P=c.cut_radius(z)
                    ok=base.joint.allowed(rr) and abs(P-c.Pstart)>=opt['minimum_new_cut']
                    trial.update(merit=val,actual=z.tolist(),admitted=ok,P=P,H=c.H0+z[c.Hcol],L=c.L0+z[c.Lcol],
                        raw_physical=[r['physical_peak'] for r in rr],ends=[r['end_differences'] for r in rr])
                    if ok and (best is None or val<best[0]):best=(val,z,rr,a,len(trace)-1)
                checkpoint(y,trace,current,initial)
        if best is not None and (best[0]<startscore-1e-9 or (not np.any(y) and best[0]<=startscore+opt['new_branch_allowance'])):
            _,y,current,a,j=best;trace[j]['selected']=a;checkpoint(y,trace,current,initial)
        if np.any(y) and score(current)<opt['stop_at']:break
    return y,trace,current,initial
