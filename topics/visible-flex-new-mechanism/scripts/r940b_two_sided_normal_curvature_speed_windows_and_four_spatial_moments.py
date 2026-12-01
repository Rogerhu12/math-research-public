"""Finite upper and lower meridian-speed boxes, all four endpoint moments and one increasing inverse material clock."""
import numpy as np
from scipy.optimize import least_squares
from scipy.special import expit
from r940b_moment_preserving_speed_changes_and_transverse_material_strains import primitive,solve_curve


def moments(T,weights,lo,hi,goal,D):
    # Dimensionless four-moment coordinates. Work only in the resolved range, and test the discarded residual separately.
    M=np.column_stack((np.ones(len(T)),T))
    if np.any(hi<lo) or np.any(lo<=0.):return None,dict(status='empty_or_nonpositive_speed_box')
    mass=weights*(hi-lo);b=(goal-M.T@(weights*lo))/D;A=(mass[:,None]*M).T/D
    U,s,_=np.linalg.svd(A,full_matrices=False)
    span=U[:,s>2.e-12*max(1.,s[0])]
    outside=float(np.linalg.norm(b-span@(span.T@b)))
    if outside>2.e-8:return None,dict(status='unmatched_moment_outside_resolved_span',residual=outside)
    if not span.shape[1]:return (lo.copy(),dict(status='fixed_box')) if np.linalg.norm(b)<2.e-10 else (None,dict(status='fixed_box_misses_target'))
    G=M@span
    def calc(x):return expit(G@x)
    def fun(x):return span.T@(A@calc(x)-b)
    def jac(x):
        p=calc(x)
        return (span.T@A)@((p*(1.-p))[:,None]*G)
    opt=least_squares(fun,np.zeros(span.shape[1]),jac=jac,max_nfev=55,ftol=1.e-13,xtol=1.e-13,gtol=1.e-13)
    prob=calc(opt.x);rho=lo+(hi-lo)*prob
    residual=M.T@(weights*rho)-goal
    if np.linalg.norm(residual)>1.e-7*D:
        # The residual creates a trial separating direction. Rebuild its support with both signs on this finite quadrature.
        u=-residual/max(1.e-20,np.linalg.norm(residual));values=M@u
        lower=weights@(np.where(values>=0.,lo,hi)*values);upper=weights@(np.where(values>=0.,hi,lo)*values)
        value=float(goal@u)
        return None,dict(status='finite_logistic_moments_unresolved',raw_residual=residual,separation_direction=u,
            finite_nondirected_excess=max(0.,value-upper,lower-value),iterations=int(opt.nfev))
    return rho,dict(status='resolved_four_box_moments',largest_moment_error=float(np.max(abs(residual))),
            singular_values=s.tolist(),numerical_rank=span.shape[1],minimum_saturation_margin=float(np.min(np.minimum(prob,1.-prob))))


def boxed_start(k,guide,rad):
    s=k.s;a,c,b,ap,A,bs=k.target
    T,Tu,Tp=k.directions_at(np.zeros(k.n*(4 if k.allow_tangent else 1)),k.ss)
    turn=np.linalg.norm(Tu,axis=-1);kg=abs(A)/a
    # Material meeting labels are a design choice. Each box changes the interior clock of that segment only.
    ix=np.unique(np.r_[0,[int(np.argmin(abs(s-u))) for u in (.13,.34,.63,.86)],len(s)-1])
    Y=guide.copy();ds=a[...,None]*T;clock=k.ss.copy();trace=[];completed=0
    for il,ir in zip(ix[:-1],ix[1:],strict=True):
        if ir-il<4:continue
        ids=np.arange(il,ir+1);u=s[ids]
        w=np.diff(np.r_[u[0],.5*(u[1:]+u[:-1]),u[-1]])
        pad=np.sin(np.pi*(u-u[0])/(u[-1]-u[0]))**4;pad[[0,-1]]=0.
        for j in range(len(k.p)):
            target_a=a[ids,j];first=guide[il,j];last=guide[ir,j];D=max(.01,float(w@target_a))
            amin=float(kg[ids,j].min());amax=float(kg[ids,j].max());v=turn[ids,j]
            lo=np.maximum(.025*target_a,v/np.hypot(amin,1./rad))
            # A zero intrinsic upper curvature imposes no upper speed bound. Four times the current speed is a proposal bound only.
            hi=4.*target_a if amax<1.e-11 else np.minimum(4.*target_a,v/amax)
            # Use the returned material speed near the joining positions. Its local rate budget is read separately.
            lo=(1.-pad)*target_a+pad*lo;hi=(1.-pad)*target_a+pad*hi
            goal=np.r_[w@target_a,last-first];rho,r=moments(T[ids,j],w,lo,hi,goal,D)
            r.update(radial_nodes=(int(il),int(ir)),bearing=int(j),sampled_geodesic_curvature_range=(amin,amax))
            if rho is not None:
                yy,rr=solve_curve(u,target_a,rho,T[ids,j],first);Y[ids,j]=yy;ds[ids,j]=rr
                cum=primitive(u,rho);targetl=primitive(u,target_a)
                clock[ids,j]=np.interp(targetl,cum,u);completed+=1
                r['source_turn_rate_at_fixed_join_labels_excess']=float(np.max(np.maximum(0.,v/target_a-np.hypot(kg[ids,j],1./rad))[pad==0.]))
            trace.append(r)
    return clock,Y,ds,dict(resolved_segment_bearings=completed,attempted=len(trace),rows=trace,
            quadrature_and_finite_speed_proposal=True,strict_exclusion_of_prescribed_continuous_path=False)
