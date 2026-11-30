"""Finite angular Cauchy gains on the actual two grids with changing ordered contacts."""
from copy import deepcopy
from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import RATIO
import numpy as np
from scipy.optimize import linprog
from r935_angular_controls_of_connected_cauchy_circle_bands import AngularControls


class MetricRows:
    def __init__(self,d,chart,modes):
        g=d.grid
        self.y,self.p=g.y,g.p
        f=chart.forward(g.y,g.p)
        M=chart.F.reference(f[:,0,0])['M']
        self.target=f[:,1:3]@M@f[:,1:3].swapaxes(1,2)
        C=np.linalg.inv(np.linalg.cholesky(self.target))
        self.original=d.six[:,1:3]
        self.units=modes.jets(g.y,g.p,3)[:,:,1:3]
        self.B=C@self.original
        self.P=np.einsum('nij,nkjc->nkic',C,self.units)

    def read(self,x,limit,need):
        Z=self.B+np.einsum('nkic,k->nic',self.P,x)
        G=Z@Z.swapaxes(1,2)
        lam,U=np.linalg.eigh(G)
        q=np.abs(lam-1.);i,k=np.unravel_index(np.argmax(q),q.shape)
        raw=self.original[i]+np.einsum('kic,k->ic',self.units[i],x)
        stats=dict(eta=float(q[i,k]),sixth=float(np.mean(q**6)**(1./6.)),
                  at=[float(self.y[i]),float(self.p[i])],spectrum=lam[i].tolist(),
                  raw_gram=(raw@raw.T).tolist(),target=self.target[i].tolist())
        if not need:
            return stats,[],[]
        rows=[];values=[]
        for col,sign in ((0,-1.),(1,1.)):
            excess=sign*(lam[:,col]-1.)
            ix=np.argsort(excess)[-limit:]
            v=U[ix,:,col]
            tangent=np.einsum('ni,nic->nc',v,Z[ix])
            dm=2*sign*np.einsum('nc,ni,nkic->nk',tangent,v,self.P[ix])
            rows.append(dm);values.append(excess[ix].copy())
        return stats,rows,values


def merit(gram,physical,reference):
    if any(s['suspect_coincidences'] for s in physical):
        return np.inf
    ek=max(g['eta'] for g in gram);six=max(g['sixth'] for g in gram)
    worse_k=0.;worse_s=0.;worse_m=0.;peak_k=0.;peak_s=0.
    for now,before in zip(physical,reference,strict=True):
        tau2=(RATIO*now['diameter'])**2
        peak_k=max(peak_k,now['tau_k']-1.)
        peak_s=max(peak_s,now['worst_raw']/tau2)
        ma,mb=now['macro'],before['macro']
        if ma['distance'] is not None and mb['distance'] is not None:
            sa=ma['required']-ma['distance'];sb=mb['required']-mb['distance']
            worse_m=max(worse_m,(sa-max(0.,sb))/now['diameter'])
        threshold=max(1.,before['tau_k'])
        worse_k=max(worse_k,now['tau_k']-threshold)
        for a,b in zip(now['rows'],before['rows'],strict=True):
            worse_s=max(worse_s,(a['squared_debit']-max(0.,b['squared_debit']))/tau2)
    return ek+.3*six+2*peak_k+3*peak_s+6*worse_k+12*worse_s+12*worse_m


def short(rows):
    return [dict(name=s['name'],diameter=s['diameter'],k=s['tau_k'],ball=s['worst_raw'],
                 close=len(s['suspect_coincidences']),fixed_image=s['macro']['distance'],required_image=s['macro']['required']) for s in rows]


def solve_modal(diffs,chart,field,co,all_domains,rules,build,checkpoint):
    modes=AngularControls(field,co,rules['gain_frequency'],rules['translation_scale'])
    metric=[MetricRows(d,chart,modes) for d in diffs]
    n=modes.size;zero=np.zeros(n)
    rng=np.random.default_rng(50127)
    direction=rng.uniform(-1.,1.,size=n);direction/=max(1.,np.max(abs(direction)))
    checking=modes.check(diffs[0].grid.y[::23],diffs[0].grid.p[::23],direction)
    if not np.isfinite(checking) or max(checking,modes.identity_debit)>2.e-8:
        raise ArithmeticError('inconsistent angular Hermite modal six '+repr([checking,modes.identity_debit]))
    safe=rules['normalized_contact_coefficient'];near=rules['curvature_near'];lim=rules['physical_rows']
    first=[dom.read(field,modes,zero,safe,lim,False,near)[0] for dom in all_domains]
    test_center=.012*direction
    fd=rng.uniform(-1.,1.,size=n)
    step=2.**-16
    pairs=[];replayed=[]
    for i,domain in enumerate(all_domains):
        debit=domain.genuine_replay_debit(build,field,modes,test_center)
        replayed.append(dict(domain=i,checks=debit))
        if any(not np.isfinite(q['maximum_per_jet']).all() or max(q['maximum_per_jet'])>rules['replay_tolerance'] for q in debit):
            raise ArithmeticError('direct current or earlier material replay mismatch '+repr(replayed[-1]))
        result=domain.read(field,modes,test_center,safe,lim,True,near)
        for kind,records,fn in (
                ('two-sided sphere',result[4],lambda w,r:domain.fixed_value(field,modes,w,safe,r)),
                ('normal curvature',result[7],lambda w,r:domain.fixed_curvature(field,modes,w,r)),
                ('two-phase whole image',[] if result[10] is None else [result[10]],lambda w,r:domain.fixed_macro(field,modes,w,r))):
            if not records:
                continue
            # The selected sign, actual incident labels, principal direction, and actual
            # diameter pair are fixed only in this independent directional check.
            r=max(records,key=lambda a:np.linalg.norm(a[-1]))
            plus=fn(test_center+step*fd,r);minus=fn(test_center-step*fd,r)
            obs=(plus-minus)/(2*step);pred=np.dot(r[-1],fd)
            err=abs(obs-pred);scale=max(1.,abs(obs),abs(pred))
            pairs.append(dict(domain=i,kind=kind,observed=float(obs),predicted=float(pred),error=float(err),
                              beta=float(domain.clouds[r[0]].phase.beta)))
            if not np.isfinite([obs,pred]).all() or err>rules['directional_tolerance']*scale:
                raise ArithmeticError('angular conormal physical derivative failed: '+repr(pairs[-1]))
    cur=zero.copy();initial=[m.read(cur,1,False)[0] for m in metric]
    score=merit(initial,first,first)
    history=[];first_sent=None
    for iteration in range(rules['gain_iterations']):
        lhs=[];rhs=[];count=0
        def constraint(J,value,slacks):
            value=np.asarray(value,float)
            if not len(value):return
            lhs.append(np.column_stack((J,np.broadcast_to(slacks,(len(value),3)))))
            rhs.append(-value)
        for m in metric:
            _,J,values=m.read(cur,rules['spectral_rows'],True)
            for j,v in zip(J,values,strict=True):
                constraint(j,v,[-1.,0.,0.])
        for i,dom in enumerate(all_domains):
            out=dom.read(field,modes,cur,safe,lim,True,near)
            actual,_,_,_,_,jm,vals,_,raw,macro_rows,_=out
            tau=RATIO*actual['diameter'];tau2=tau*tau
            before=first[i]
            # Absolute curvature and ball constraints have separate nonnegative slacks.
            for J,val in zip(jm,vals,strict=True):
                goal=1.+rules['remaining_excess_fraction']*max(0.,before['tau_k']-1.)
                constraint(J,val+near-goal,[0.,-1.,0.])
            for phase,sg,debit,J in raw:
                prior=before['rows'][2*phase+int(sg>0)]['squared_debit']
                bound=rules['remaining_excess_fraction']*max(0.,prior)
                # Positive fixed normalization of RV at this linearization, including
                # d(D/10) in the actual raw V gradient. Every trial remeasures D.
                constraint(J/tau2,(debit-bound)/tau2,[0.,0.,-1.])
            for deficit,deriv in macro_rows:
                b=before['macro']
                allowance=0. if b['distance'] is None else max(0.,b['required']-b['distance'])
                constraint(4*deriv[None,:]/actual['diameter'],[4*(deficit-allowance)/actual['diameter']],[0.,-1.,0.])
            count+=sum(len(v) for v in vals)+sum(len(row[2]) for row in raw)+len(macro_rows)
        trust=rules['gain_trust']/(1+.3*iteration)
        hi=rules['gain_bound']
        bounds=[(max(-trust,-hi-x),min(trust,hi-x)) for x in cur]+[(0.,None)]*3
        # Remove arbitrary extreme-point choices in the weak or inactive profile directions.
        # These epigraphs penalize the increment only. Every new coefficient remains eligible.
        weights=.02+np.maximum.reduce([np.mean(abs(m.P),axis=(0,2,3)) for m in metric])
        weights/=weights.sum()
        main=np.vstack(lhs)
        aug=np.block([[main,np.zeros((len(main),n))],
                      [np.eye(n),np.zeros((n,3)),-np.eye(n)],
                      [-np.eye(n),np.zeros((n,3)),-np.eye(n)]])
        fit=linprog(np.r_[np.zeros(n),1.,rules['curvature_cost'],rules['ball_cost'],rules['increment_cost']*weights],
                A_ub=aug,b_ub=np.r_[np.concatenate(rhs),np.zeros(2*n)],bounds=bounds+[(0.,None)]*n,method='highs')
        item=dict(iteration=iteration,status=int(fit.status),description=fit.message,physical_rows=count,
                  total_rows=sum(map(len,rhs)),line=[])
        history.append(item)
        if not fit.success:
            break
        dx=fit.x[:n];item['linear_slacks']=fit.x[n:n+3].tolist()
        item['weighted_increment_norm']=float(weights@abs(dx))
        if not np.isfinite(dx).all():
            raise ArithmeticError('nonfinite Cartesian direction')
        checkpoint(modes,cur,dx,dict(iteration=iteration,linear_slacks=item['linear_slacks'],
                    physical_rows=count,total_rows=item['total_rows'],signed_directional_checks=pairs,
                    angle_column_debit=checking,complete_trial_already_measured=False))
        best=None;best_trial=None
        for step0 in rules['gain_lines']:
            original=cur+step0*dx
            balanced,rec=modes.balance_translations(original,hi)
            choices=[(original,None)]
            if rec is not None and np.max(abs(balanced-original))>1.e-9:
                choices.append((balanced,rec))
            for z,correction in choices:
                try:
                    v=[m.read(z,1,False)[0] for m in metric]
                    phys=[dom.read(field,modes,z,safe,lim,False,near)[0] for dom in all_domains]
                    value=merit(v,phys,first)
                    item['line'].append(dict(scale=step0,ring_position_balance=correction,gram=v,physical=short(phys),
                                             score=float(value) if np.isfinite(value) else None))
                    if np.isfinite(value) and np.max(abs(z-cur))>1.e-10 and (best_trial is None or value<best_trial[0]):
                        best_trial=value,z,v,phys,step0,correction
                    if np.isfinite(value) and value<score-1.e-10 and (best is None or value<best[0]):
                        best=value,z,v,phys,step0,correction
                        if iteration==0 and first_sent is None and np.max(abs(z))>1.e-10:
                            first_sent=z.copy()
                            quick=dict(rows_at_zero=initial,selected_contacts_at_zero=first,
                                chosen_actual_gram=v,chosen_actual_physics=phys,original_angular_labels=modes.labels,
                                finite_weights=z.tolist(),signed_directional_checks=pairs,real_two_jet_checks=replayed,
                                angular_jet_identity=checking,inner_history=deepcopy(history),
                                linear_step_fraction=step0,ring_position_balance=correction,score=float(value),
                                first_measured_improvement_streamed=True,offer_only=False,continuous_certificate=False)
                            yield modes,z.copy(),quick
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    item['line'].append(dict(scale=step0,ring_position_balance=correction,error=str(exc)))
        offer_only=best is None
        if best is None:
            if best_trial is None or iteration:
                break
            best=best_trial
        score,cur,v,phys,step0,balance=best
        diagnostics=dict(rows_at_zero=initial,selected_contacts_at_zero=first,
                         chosen_actual_gram=v,chosen_actual_physics=phys,
                         original_angular_labels=modes.labels,finite_weights=cur.tolist(),
                         signed_directional_checks=pairs,real_two_jet_checks=replayed,angular_jet_identity=checking,inner_history=deepcopy(history),
                         linear_step_fraction=step0,ring_position_balance=balance,score=float(score),offer_only=offer_only,continuous_certificate=False)
        if iteration or first_sent is None or not np.array_equal(cur,first_sent):
            yield modes,cur.copy(),diagnostics
        if offer_only:return
