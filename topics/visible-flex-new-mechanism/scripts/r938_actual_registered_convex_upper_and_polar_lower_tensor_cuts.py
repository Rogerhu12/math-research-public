"""Two-sided convex spectral constraints for direct Cartesian corrections on the actual material nodes."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r938_hard_end_cartesian_fields_with_one_positive_clock import limits
from r938_single_cartesian_clock_both_complete_bridge_columns import labels,true_material_time
from r938_postregistered_cartesian_fields_on_both_complete_bridges import M,SIZE,basis,radial_supports
from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN
from fractions import Fraction as Q


def dataset(port,z,grid,arm):
    from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
    s,_=labels(port.world,arm,grid);l,r=limits(arm)
    start,step=radial_supports(arm)
    knots=start[:,None]+step[:,None]*np.arange(5)
    inner=start[:,None]+step[:,None]*(np.arange(4)+(.50 if grid else .35))
    s=np.unique(np.clip(np.r_[s,knots.ravel(),inner.ravel()],l,r))
    p=2*np.pi*(np.arange((28,43)[grid])+(0.317 if grid else 0.))/(28,43)[grid]
    t=np.array([true_material_time(port,arm,x) for x in s]);q,a,b=unpack(z)
    if b!=1 or a!=.08:raise ValueError('postregistration requires the retained positive history')
    raw=port.meridians(t,p,a,port.split(q)[-1])['six']
    point=[]
    for ti in t:
        qi=Q.from_float(float(ti));m,d=port.world.law.law.bound(qi,qi)
        point.append(((m.lo+m.hi)/(2*DEN),(d.lo+d.hi)/(2*DEN)))
    m,D=np.array(point).T
    speed=np.array([port.clock.at(variable(float(ti),(1,0,0))).at(1,0) for ti in t],dtype=float)
    T=raw[1]/m[:,None,None];B=raw[2]/D[:,None,None]
    A=np.stack((T,B),axis=-1).reshape(-1,3,2)
    Zs=((speed/m)[:,None,None]*basis(s,p,arm,1,0)).reshape(-1,M)
    Zp=(basis(s,p,arm,0,1)/D[:,None,None]).reshape(-1,M)
    if not all(np.isfinite(w).all() for w in (A,Zs,Zp)):raise ArithmeticError('nonfinite registered tensor')
    return dict(A=A,Zs=Zs,Zp=Zp,t=t,p=p,s=s,arm=arm,grid=grid)


def changed(g,d):
    v=d.reshape(2,M,3)[g['arm']]
    return g['A']+np.stack((g['Zs']@v,g['Zp']@v),axis=-1)


def primal_measure(g,A):
    gram=np.einsum('nki,nkj->nij',A,A);ev=np.linalg.eigvalsh(gram)
    eta=np.maximum(1.-ev[:,0],ev[:,1]-1.);i=int(np.argmax(eta));u,v=divmod(i,len(g['p']))
    return dict(grid=g['grid'],arm=g['arm'],peak=float(eta[i]),rms=float(np.sqrt(np.mean(eta**2))),
                min_singular=float(np.sqrt(max(0.,ev[:,0].min()))),max_singular=float(np.sqrt(ev[:,1].max())),
                index=i,t=float(g['t'][u]),s=float(g['s'][u]),phi=float(g['p'][v]),frame=A[i].tolist(),
                signed_relative_Gram=(gram[i]-np.eye(2)).tolist())


def row_for(g,i,left,right):
    b=g['Zs'][i]*right[0]+g['Zp'][i]*right[1]
    return csr_matrix((b[:,None]*left[None,:]).reshape(1,-1))


def convex_direction(data,current,guards,trust,cfg):
    n=SIZE;zero=csr_matrix((1,n//2));rows=[];rhs=[]
    def put(row,b,d,floor_gain=0.,physical_gain=0.):
        rows.append(hstack((row,csr_matrix([[d,floor_gain,physical_gain]])),format='csr'));rhs.append(float(b))
    for name,row in guards:
        row=np.asarray(row,float);mag=np.linalg.norm(row)
        if not np.isfinite(mag):raise ArithmeticError('nonfinite physical support '+name)
        if mag>1.e-12:
            requested=cfg['physical_guard_trust_fraction']*trust if name in ('curvature at actual whole-shell extremum','reduce attained ordered normalized ball excess') else 0.
            put(csr_matrix((-row/mag).reshape(1,-1)),0.,0.,0.,requested)
    floors=[];goals=[];frames=[]
    for g in data:
        U,S,V=np.linalg.svd(g['A'],full_matrices=False);frames.append(U@V)
        minimum=float(S[:,1].min());floors.append(min(1.,minimum)*.98)
        goals.append(next((v for v in cfg['independent_floor_targets'] if v>minimum+1.e-8),1.))
    current=np.asarray(current,float).reshape(n)
    params=cfg['coefficient_box'];x=np.zeros(n);delta=0.;fraction=0.;best=x;reports=[]
    def metrics(x):
        vals=[primal_measure(g,changed(g,x)) for g in data]
        return max(z['peak'] for z in vals),sum(z['rms'] for z in vals),vals
    metrics_start=metrics(x)[:2];best_score=metrics_start;fallback=None;fallback_rank=None
    for it in range(cfg['cut_rounds']):
        worst_gap=-np.inf;ncut=0;worst=[]
        for idx,(g,ref,floor) in enumerate(zip(data,frames,floors,strict=True)):
            A=changed(g,x);U,S,V=np.linalg.svd(A,full_matrices=False)
            H=np.swapaxes(ref,1,2)@A;el,vr=np.linalg.eigh(.5*(H+np.swapaxes(H,1,2)))
            for mode,ex in (('upper',S[:,0]-1.-delta),
                            ('lower',1.-delta-el[:,0]),('floor',floor+fraction*(goals[idx]-floor)-el[:,0])):
                ranking=np.argsort(-ex,kind='stable');worst_gap=max(worst_gap,float(ex[ranking[0]]))
                worst.append([idx,mode,int(ranking[0]),float(ex[ranking[0]])])
                for i in ranking[:cfg['cuts_per_group']]:
                    if it and ex[i]<=cfg['cut_tolerance']:break
                    i=int(i)
                    if mode=='upper':left=U[i,:,0];right=V[i,0];upper=1.;slack=-1.
                    else:
                        right=vr[i,:,0];left=-(ref[i]@right)
                        upper=-1. if mode=='lower' else -floor;slack=-1. if mode=='lower' else 0.
                    small=row_for(g,i,left,right)
                    row=hstack((zero,small) if g['arm'] else (small,zero),format='csr')
                    val=float(left@g['A'][i]@right);put(row,upper-val,slack,goals[idx]-floor if mode=='floor' else 0.);ncut+=1
        reports.append(dict(round=it,cuts=ncut,actual_checked_gap=worst_gap,worst=worst))
        if it and not ncut:break
        mat=vstack(rows,format='csr')
        extra=csr_matrix((mat.shape[0],n));eq=eye(n,format='csr')
        extra_slack=csr_matrix((n,3))
        constraints=vstack((hstack((mat,extra)),hstack((eq,extra_slack,-eq)),hstack((-eq,extra_slack,-eq))),format='csr')
        cost=np.r_[np.zeros(n),1.,-cfg['floor_weight'],-cfg['physical_guard_weight'],np.full(n,cfg['l1_regularization'])]
        bounds=[(max(-trust,-params-y),min(trust,params-y)) for y in current]+[(0.,None),(0.,1.),(0.,1.)]+[(0.,trust)]*n
        sol=linprog(cost,A_ub=constraints,b_ub=np.r_[rhs,np.zeros(2*n)],bounds=bounds,method='highs')
        reports[-1].update(status=int(sol.status),message=sol.message)
        if not sol.success:break
        x=np.asarray(sol.x[:n]);delta=float(sol.x[n]);fraction=float(sol.x[n+1]);score=metrics(x)
        reports[-1].update(outer_delta=delta,independent_lower_completion=fraction,simultaneous_physical_progress=float(sol.x[n+2]),measured_min_singular=[v['min_singular'] for v in score[2]],measured_peak=score[0],measured_rms_sum=score[1])
        for fraction_trial in (1.,.5,.25,.125,.0625,.03125,.015625):
            scaled=x*fraction_trial;checked=score if fraction_trial==1. else metrics(scaled)
            safe=all(v['min_singular']>=f-1.e-10 for v,f in zip(checked[2],floors,strict=True))
            if safe and np.max(abs(scaled))>1.e-10:
                credit=min([float(np.dot(v,scaled)/np.linalg.norm(v)) for name,v in guards
                            if name=='curvature at actual whole-shell extremum' and np.linalg.norm(v)>1.e-12]+[1.])
                # Retain a simultaneous measured physical direction if the maximum strain mark is immovable.
                rank=(checked[0]>1.002*metrics_start[0],-credit,checked[0],checked[1])
                if fallback_rank is None or rank<fallback_rank:fallback_rank=rank;fallback=scaled.copy()
            if safe and checked[:2]<best_score:
                best_score=checked[:2];best=scaled.copy()

    # Accumulated support planes are lower estimates on the extremum. Use the true
    # tensors for any retained update even if the finite cutting budget was exhausted.
    mode='strict upper-strain improvement'
    if not np.any(best) and fallback is not None:
        best=fallback;best_score=metrics(best)[:2];mode='independent-curvature trial with separate spectral floor'
    return best,dict(selection=mode,rounds=reports,orientation_reference_floors=floors,independent_target_floors=goals,
                     selected_peak=best_score[0],selected_rms_sum=best_score[1],
                     last_proposed_delta=delta,accepted_by_full_scan=False)
