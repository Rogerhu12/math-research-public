"""Separate finite two-moving-point normal-ball constraints on the current physical surface."""
import numpy as np
from fractions import Fraction
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack, hstack
import r938_control_the_covariant_acceleration_of_the_wide_annulus_while_moving_both_ends_of_its_normal_ball_pairs as prior
import r938_keep_the_complete_world_radius_displacement_inside_every_fixed_rim_ball_support_interval as corridor

fit=prior.fit
keys=prior.keys
frames=prior.frames
contacts=prior.contacts
restrictions=prior.restrictions
directed_controls=prior.directed_controls


def step(work,c,op,stage,windows,pairs,checkpoint=None):
    s=work.s;n=s.n;rows=[];rhs=[];groups=[];arr=[];positions=[]
    def put(tag,value,jac):
        vec=value.ravel();m=csr_matrix(jac.reshape(n,-1).T);k=keys.index(tag)
        if not np.all(np.isfinite(vec)) or not np.all(np.isfinite(m.data)):raise ValueError('Nonfinite physical differential')
        rows.append(hstack((m,csr_matrix((-np.ones(len(vec)),(np.arange(len(vec)),np.full(len(vec),k))),shape=(len(vec),len(keys)))),format='csr'))
        rhs.append(-vec);groups.append((tag,vec))
    Y,J=s.with_derivatives(work.x,work.u,c,True)
    N,dN,physical=frames(Y,J)
    for key,v,a in fit.collar.signed_rows(work,Y,J,work.choose(Y)):
        if key=='curvature':put(key,v,a)
    pair,loc=contacts(work,Y,J,N,dN,op)
    for k,v,a in pair:put(k,v,a)
    limit=op['metric_tangent_and_hessian_trust'][stage]
    for i,q in enumerate(physical):
        mat=csr_matrix(q.reshape(n,-1).T)
        arr.append(mat)
        positions.append(float(limit[i])/np.sqrt(3))
    del J,physical,pair
    W,J=s.with_derivatives(work.x,work.u,c,False)
    for key,v,a in fit.collar.signed_rows(work,W,J,work.choose(W)):
        if key in ('gram','phase'):put(key,v,a)
    base=vstack(rows,format='csr');b=np.concatenate(rhs)
    dr=restrictions(s)
    for d,t in zip(dr,op['spline_derivative_trust'][stage],strict=True):arr.append(d);positions.append(t)
    trs=vstack(arr,format='csr');tl=np.concatenate([np.full(block.shape[0],limit) for block,limit in zip(arr,positions,strict=True)])
    tr=hstack((trs,csr_matrix((trs.shape[0],len(keys)))),format='csr')
    old=np.array([max(0.,max(float(np.max(v)) for name,v in groups if name==k)) for k in keys])
    weights=op['group_weights'][stage]/(1+old)
    objective=np.r_[np.full(n,op['net_coefficient_penalty']/n),weights];bounds=list(zip(-c,s.bound-c,strict=True))+[(0,None)]*len(keys)
    # This full block is present in every master. It protects every retained
    # static source from a finite radial change at each of the two entire world layouts.
    RJ,lower,upper,summary=windows
    window=vstack([RJ,-RJ],format='csr')
    window=hstack((window,csr_matrix((2*RJ.shape[0],len(keys)))),format='csr')
    window_b=np.r_[upper,-lower]
    if np.any(window_b<0):raise ValueError('A radius window excludes the current physical position')
    # The full model is retained. Working cuts are enriched with its actual worst rows,
    # and the returned proposal is rescaled against every spatial and spline trust row.
    selected=set();start=0
    for (_,v),h in zip(groups,rhs,strict=True):
        count=min(len(v),op['initial_rows_per_block']);ids=np.argsort(-v,kind='stable')[:count]
        selected.update((start+ids).tolist());start+=len(h)
    offset=sum(a.shape[0] for a in arr[:6])
    pos=set(range(offset,trs.shape[0]));neg=pos.copy();hist=[];best=None
    pair_A=[];pair_b=[]
    for g in pairs:
        f,grad=g.values(np.zeros(n),True)
        if np.max(f)>1e-9:raise ArithmeticError('The incoming pair contacts exceed their finite budgets')
        pair_A.append(csr_matrix(grad));pair_b.extend(-f)
    for _ in range(op['exchange_rounds']):
        i=np.array(sorted(selected),int);p=np.array(sorted(pos),int);m=np.array(sorted(neg),int)
        cut=vstack(pair_A,format='csr')
        extra=hstack((cut,csr_matrix((cut.shape[0],len(keys)))),format='csr')
        M=vstack((base[i],tr[p],-tr[m],window,extra),format='csr')
        bs=np.r_[b[i],tl[p],tl[m],window_b,pair_b]
        res=linprog(objective,A_ub=M,b_ub=bs,bounds=bounds,method='highs',options={'time_limit':op['lp_seconds']})
        item=dict(status=int(res.status),message=res.message,rows=len(bs));hist.append(item)
        if res.x is None or res.status!=0:
            if checkpoint is not None:checkpoint(len(hist)-1,item,None)
            break
        x=res.x;d=x[:n];val=base@x-b;eg=trs@d
        ratio=float(np.max(abs(eg)/tl));alpha=1/max(1.,ratio)
        trust_alpha=alpha
        fits=[g.fit_fraction(alpha*d) for g in pairs]
        alpha*=min(fits)
        actual=alpha*(base[:,:n]@d)-b
        start=0;peaks=np.zeros(len(keys))
        for (tag,v) in groups:
            peaks[keys.index(tag)]=max(peaks[keys.index(tag)],float(actual[start:start+len(v)].max()));start+=len(v)
        score=float(weights@peaks);item.update(full_epigraph_excess=float(val.max()),full_trust_ratio=ratio,postscale=alpha,
            postscaled_full_peaks=peaks.tolist(),postscaled_score=score,
            predicted_max_hard_window_excess=float(np.max(window[:,:n]@(alpha*d)-window_b)))
        item['finite_pair_fractions_after_six_trust']=fits
        item['finite_pair_residuals_after_scaling']=[float(np.max(g.values(alpha*d))) for g in pairs]
        item['six_trust_scale_before_pair_constraints']=trust_alpha
        new_rows=0
        for g in pairs:
            trial=trust_alpha*d
            values,grads=g.values(trial,True)
            bad=np.flatnonzero(values>op['pair_cut_tolerance'])
            bad=bad[np.argsort(-values[bad],kind='stable')[:op['pair_cuts_per_exchange']]]
            if len(bad):
                G=grads[bad];pair_A.append(csr_matrix(G))
                pair_b.extend(G@trial-values[bad]);new_rows+=len(bad)
        item['additional_moving_pair_cuts']=new_rows
        if best is None or score<best[0]:best=score,alpha*d
        if checkpoint is not None:checkpoint(len(hist)-1,item,alpha*d)
        def add(store,viol):
            ids=np.flatnonzero(viol>op['exchange_tol'])
            if len(ids):store.update(ids[np.argsort(-viol[ids],kind='stable')[:op['exchange_add']]].tolist())
        add(selected,val);add(pos,eg/tl-1);add(neg,-eg/tl-1)
        if max(val.max(),ratio-1)<=op['exchange_tol'] and not new_rows:break
    report=dict(moving_pair_models=[dict(pairs=len(g.indices),indices=g.indices.tolist(),
                incoming_penetration=list(map(float,g.zero_penetrations)),admitted_penetration=list(map(float,g.tau))) for g in pairs],
                fixed_source_windows=summary,total_hard_radius_rows=len(window_b),working_sites=work.n,full_geometric_rows=len(b),full_absolute_trust_rows=len(tl),keys=list(keys),initial=old.tolist(),
        contacts=loc,history=hist,orbit_and_covariant_limits=limit,spline_derivative_limits=op['spline_derivative_trust'][stage])
    if best is None:return None,report
    d=best[1]*(1-2e-12);limits=list(map(Fraction.from_float,map(float,op['spline_derivative_trust'][stage])))
    for attempt in range(3):
        bounds=directed_controls(s,d)
        excess=max(Fraction(v)/t for side in bounds for v,t in zip(side,limits,strict=True))
        if excess<=1:break
        d=d*float(1/excess)*(1-2e-14)
    else:raise ArithmeticError('Could not enforce the six exact spline derivative bounds')
    report['final_all_pair_excess']=[float(np.max(g.values(d))) for g in pairs]
    report['final_all_pair_radial_trust_ratios']=[float(np.max(abs(g.vectors[:,:2]@d)/g.rlimits)) for g in pairs]
    if max(report['final_all_pair_excess'])>1e-9 or max(report['final_all_pair_radial_trust_ratios'])>1+1e-10:
        raise ArithmeticError('The retained finite proposal missed its own pair constraints')
    report['achieved_trust_ratio']=float(np.max(abs(trs@d)/tl));report['initial_score']=float(weights@old)
    report['exact_signed_spline_derivative_bounds']=bounds
    return d,report
