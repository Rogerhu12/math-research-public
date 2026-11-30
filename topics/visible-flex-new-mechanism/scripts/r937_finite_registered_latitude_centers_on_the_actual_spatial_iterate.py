"""Trace the current shape on fixed MATERIAL latitudes and fit their pointwise common SPD centers."""
from fractions import Fraction as Q

import numpy as np
from scipy.optimize import linprog

from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN


def extreme(h,G):
    root=np.linalg.inv(np.linalg.cholesky(G))
    norm=root@h@root.T
    return np.linalg.eigvalsh(norm)


def relative_stats(h,G):
    lam=extreme(h,G)
    return dict(lower=float(lam[:,0].min()),upper=float(lam[:,1].max()),eta=float(np.max(abs(lam-1))))


def ratio_pair(h):
    root=np.linalg.inv(np.linalg.cholesky(h))
    val=np.linalg.eigvalsh(root[:,None]@h[None,:]@root[:,None].swapaxes(-1,-2))[...,-1]
    i,j=np.unravel_index(int(np.argmax(val)),val.shape)
    ratio=float(val[i,j])
    return (ratio-1)/(ratio+1),[int(i),int(j)]


def coeff(v):
    return np.column_stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2))


def common_spd(h,reference):
    # Set Y=(1+eta)G, k=(1+eta)/(1-eta). Both inequalities h<=Y<=k h
    # are affine in the FOUR unknowns (Y11,Y12,Y22,k), including the objective k.
    root=np.linalg.cholesky(reference);inv=np.linalg.inv(root)
    z=inv@h@inv.T
    if np.min(np.linalg.eigvalsh(z))<=0:raise ValueError('singular actual tangent matrix')
    a=np.arange(24)*np.pi/24
    v=np.column_stack((np.cos(a),np.sin(a)))
    best=h.mean(axis=0)
    def scaled(center):
        spec=extreme(h,center)
        l=float(np.min(spec));u=float(np.max(spec))
        return center*((l+u)/2),(u-l)/(u+l)
    best,ub=scaled(best)
    lower,pair=ratio_pair(h)
    hist=[]
    for it in range(36):
        angles=np.einsum('vi,nij,vj->vn',v,z,v,optimize=True)
        low=angles.min(axis=1);high=angles.max(axis=1);rows=coeff(v)
        A=np.vstack((np.column_stack((-rows,np.zeros(len(v)))),np.column_stack((rows,-low))))
        result=linprog((0.,0.,0.,1.),A_ub=A,b_ub=np.r_[-high,np.zeros(len(v))],
                       bounds=[(None,None)]*3+[(1.,None)],method='highs')
        if not result.success:raise ArithmeticError(result.message)
        x,b,y,k=result.x;Y=np.array([[x,b],[b,y]])
        bot,axes0=np.linalg.eigh(Y-z);top,axes1=np.linalg.eigh(k*z-Y)
        j=int(np.argmin(bot[:,0]));s=int(np.argmin(top[:,0]))
        if np.linalg.eigvalsh(Y)[0]>0:
            G,err=scaled(root@Y@root.T)
            if err<ub:best,ub=G,err
        # If floating LP dual forces do not quite balance, bound the residual
        # by ||Y||op <= k trace(z[0]). Only finite sampled six-jets enter here.
        alpha,beta=np.maximum(0.,-result.ineqlin.marginals).reshape(2,-1)
        residual=np.einsum('v,vi,vj->ij',alpha-beta,v,v,optimize=True)
        denom=beta@low+np.trace(z[0])*np.abs(residual).sum()
        floor=float(alpha@high/denom) if denom>0 else 1.
        lower=max(lower,(floor-1)/(floor+1))
        hist.append([float(k),float(bot[j,0]),float(top[s,0]),lower,ub])
        if ub-lower<2.e-9:break
        v=np.vstack((v,axes0[j,:,0],axes1[s,:,0]))
    return dict(finite_center=best.tolist(),finite_best_bracket=[lower,ub],
                active_pair=pair,cut_history=hist,floating_spectrum=True)


def latitudes(surface,chart,M,radii,nangle,offset):
    inside=np.asarray(radii)
    # Labels here are the target's fixed material radii. Inversion precedes
    # every measurement, including the baseline and both independent angle rules.
    labels=np.tile((np.arange(nangle)+offset)*(2*np.pi/nangle),len(inside))
    t=np.repeat(inside,nangle);Gs,_=M.matrix(inside,actual=True)
    data=[]
    for i in range(0,len(t),128):
        where,angle=t[i:i+128],labels[i:i+128]
        u,p=chart.inverse(where,angle)
        xy,J=chart.field(u,p)
        if np.max(abs(xy-np.column_stack((where,angle))))>1.e-9:raise ArithmeticError('fixed material latitude inverse failed')
        jets=surface.field(u,p)
        tang=np.linalg.inv(J).swapaxes(1,2)@jets[:,1:3,:]
        data.append(tang@tang.swapaxes(1,2))
    H=np.concatenate(data).reshape(len(inside),nangle,2,2)
    if not np.isfinite(H).all():raise ArithmeticError('nonfinite physical latitude')
    result=[]
    for t,h,g in zip(inside,H,Gs,strict=True):
        mean=h.mean(axis=0);inv=np.linalg.inv(np.linalg.cholesky(g))
        delta=inv@(h-g)@inv.T;bias=delta.mean(axis=0)
        var=np.mean(np.sum((delta-bias)**2,axis=(1,2)))
        out=dict(t=float(t),count=nangle,offset=offset,target=g.tolist(),mean=mean.tolist(),
                 original=relative_stats(h,g),recentered=relative_stats(h,mean),
                 squared_rms_total=float(np.mean(np.sum(delta**2,axis=(1,2)))),
                 squared_rms_radial_bias=float(np.sum(bias**2)),squared_rms_angular_variance=float(var))
        out.update(common_spd(h,g));result.append(out)
    return result,H


def cuts(S,C,M,worst):
    from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import mesh
    base=[float(x) for x in mesh() if LEFT<=float(x)<=RIGHT]
    spots=[C.field(np.array([r]),np.array([p]))[0][0,0] for r,p in worst]
    knots=np.unique(np.clip(np.r_[base,LEFT+SPAN*np.r_[np.linspace(0.,1.,25),.003,.007,.012,.024,.044,.968,.989],spots],LEFT,RIGHT))
    grids=[];arrays={}
    for n,off in ((48,.17),(73,.41)):
        rows,H=latitudes(S,C,M,knots,n,off)
        grids.append(rows);arrays[str(n)]=H
    return dict(coordinates='frozen material radius and original angle after true chart inverse',
                labels=knots.tolist(),two_independent_rules=grids,
                finite_only=True,target_changed=False),arrays
