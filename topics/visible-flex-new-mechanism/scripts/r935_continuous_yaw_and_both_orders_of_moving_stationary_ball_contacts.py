"""Eliminate continuous yaw from both normal-ball orders for finite moving and stationary material samples."""
import numpy as np
from scipy.spatial import cKDTree


def cylindrical(X):
    X=np.asarray(X,float)
    return np.column_stack((np.linalg.norm(X[:,:2],axis=1),X[:,2])),np.mod(np.arctan2(X[:,1],X[:,0]),2*np.pi)


def rotation(X,beta):
    X=np.asarray(X);c=np.cos(beta);s=np.sin(beta)
    if X.ndim==3:c=c[:,None];s=s[:,None]
    return np.stack((c*X[...,0]+s*X[...,1],-s*X[...,0]+c*X[...,1],X[...,2]),axis=-1)


def nearest_over_half_turn(active,target):
    """Minimize distance from each clockwise rotating point to all fixed targets and all real yaw angles in [0,pi]."""
    x=np.asarray(active,float);v=np.asarray(target,float)
    if x.ndim!=2 or v.ndim!=2 or x.shape[1]!=3 or v.shape[1]!=3 or not len(v) or not len(x):
        raise ValueError('expected two arrays of three-dimensional points')
    if not np.isfinite(x).all() or not np.isfinite(v).all():raise ValueError('nonfinite physical contact')
    polar,a=cylindrical(x);rv,b=cylindrical(v)
    fixed=cKDTree(v);d0,j0=fixed.query(x,workers=1)
    end=x.copy();end[:,:2]*=-1
    dh,jh=fixed.query(end,workers=1);use=dh<d0
    ds=np.where(use,dh,d0);picked=np.where(use,jh,j0);beta=np.where(use,np.pi,0.)
    order=np.argsort(b,kind='stable');angles=b[order];m=len(order);size=1<<(int(m)-1).bit_length()
    nodes={}
    def node(j):
        if j not in nodes:
            level=int(j).bit_length()-1;width=size>>level;start=(int(j)-(1<<level))*width
            ids=order[start:min(m,start+width)]
            if not len(ids):raise ArithmeticError('empty angle-tree node')
            nodes[j]=(cKDTree(rv[ids]),ids)
        return nodes[j]
    def update(ids,js):
        if not len(ids):return
        for j in np.unique(js):
            slots=ids[js==j];tree,indices=node(int(j))
            d,local=tree.query(polar[slots],workers=1);better=d<ds[slots]
            slots=slots[better];local=indices[local[better]]
            if len(slots):
                ds[slots]=d[better];picked[slots]=local
                beta[slots]=np.clip(np.mod(a[slots]-b[local],2*np.pi),0.,np.pi)
    def interval(ids,low,high):
        if not len(ids):return
        l=size+np.searchsorted(angles,low,side='left')
        r=size+np.searchsorted(angles,high,side='right')
        while np.any(l<r):
            take=(l<r)&((l%2)==1);update(ids[take],l[take]);l[take]+=1
            take=(l<r)&((r%2)==1);r[take]-=1;update(ids[take],r[take])
            l//=2;r//=2
    # For a target forward through at most pi, its azimuth lies in [a-pi,a], with periodic wrap.
    ids=np.arange(len(x));low=a-np.pi;wrap=low<0
    interval(ids,np.maximum(0.,low),a)
    interval(ids[wrap],low[wrap]+2*np.pi,np.full(np.count_nonzero(wrap),2*np.pi))
    # Points on the rotation axis have the same distances at either endpoint.
    delta=rotation(x,beta)-v[picked]
    actual=np.linalg.norm(delta,axis=1)
    if np.max(abs(actual-ds))>1e-10*max(1.,np.max(actual)):
        raise ArithmeticError('phase-interval minimizer disagrees with the actual rotated points')
    return actual,picked,beta,delta


def cross_ball_rows(cloud,D,dD,gradient,active_per_group=10):
    """The actual continuous phase minimizer for every moving–stationary sample pair, in both normal orders."""
    n=(2*cloud.nr-1)*cloud.np
    raw=np.arange(n);fixed=np.arange(n,len(cloud.Y));xa=cloud.Y[raw,0];xc=cloud.Y[fixed,0]
    na=cloud.normal[raw];nc=cloud.normal[fixed]
    ratio=.1;tau=ratio*D;rows=[];observations=[];span=float('inf')
    sep,other,ph,dd=nearest_over_half_turn(xa,xc)
    i=int(np.argmin(sep));closest=dict(phase=float(ph[i]),moving=cloud.labels(i),stationary=cloud.labels(int(fixed[other[i]])),
          distance=float(sep[i]),material_identity_not_checked=True,
          moving_label_rule='a phase-zero physical source at p0 has material label p0-beta at the reported phase')
    for active_source in (True,False):
        for sign in (-1,1):
            a=xa+sign*tau*na if active_source else xa
            b=xc if active_source else xc+sign*tau*nc
            ds,j,ph,delta=nearest_over_half_turn(a,b)
            loss=1.-(ds/tau)**2
            selected=np.argsort(-loss,kind='stable')[:active_per_group]
            first=selected[0];target=fixed[j[selected]];angle=ph[selected]
            margin=float(ds[first]**2-tau*tau);span=min(span,margin)
            observations.append(dict(moving_has_normal=active_source,sign=sign,worst=float(loss[first]),
                   squared_clearance=margin,beta=float(ph[first]),moving_raw=cloud.labels(int(first)),
                   static=cloud.labels(int(target[0])),tau=tau))
            if gradient:
                J=cloud.columns(selected);dxa=J[:,:,0]
                if active_source:
                    dn=cloud.normal_jac(selected,J)
                    dxa=dxa+sign*(tau*dn+ratio*dD[None,:,None]*na[selected,None])
                diff=rotation(dxa,angle)
                if not active_source:diff-=sign*ratio*dD[None,:,None]*cloud.normal[target,None,:]
                dsq=2*np.einsum('id,ikd->ik',delta[selected],diff)
                deriv=-dsq/tau**2+(2*ratio/tau**3)*(ds[selected]**2)[:,None]*dD[None]
                rows.extend(('ball',float(loss[k]),g) for k,g in zip(selected,deriv,strict=True))
    return dict(actual_phase_interval=[0.,np.pi],working_curvature_radius=tau,
                distinct_material_pairs=len(raw)*len(fixed),both_ordered_normal_signs=observations,
                smallest_cross_squared_ball_clearance=span,closest_cross_position=closest,
                spatial_parameter_cover_certified=False,roundoff_enclosed=False),rows
