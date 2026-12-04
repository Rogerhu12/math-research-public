"""Fit Cartesian first derivatives, covariant Hessians and integrated band areas on the same registered field."""
import numpy as np
from scipy.linalg import solve
import r938_pull_the_physical_wide_cartesian_variations_back_to_the_actual_harmonic_latitudes as angular
body=angular.body
fit=body.fit


def gauss_targets(raw,N,K,B,positive,levels):
    # Spectral projection candidates on det(S)=K. Actual line trials are
    # always read from the new Cartesian position.
    H=np.einsum('nqd,nd->nq',raw,N)
    A=fit.matrix(H[:,0],H[:,1],H[:,2]);w,v=np.linalg.eigh(A)
    if np.max(abs(K))>B*B:raise ValueError('Target Gauss curvature outside physical shape budget')
    best=np.full(len(K),np.inf);out=np.zeros((len(K),2))
    floor=abs(K)/B
    for alpha in np.linspace(0,1,levels):
        val=floor+alpha*(B-floor)
        for sign in (-1,1):
            k0=sign*val
            k1=np.divide(K,k0,out=np.zeros_like(K),where=k0!=0)
            a=np.minimum(k0,k1);b=np.maximum(k0,k1)
            gap=(w[:,0]-a)**2+(w[:,1]-b)**2
            ok=(K<=0)|(sign==positive);improve=ok&(gap<best)
            out[improve,0]=a[improve];out[improve,1]=b[improve];best[improve]=gap[improve]
    S=(v*out[:,None,:])@np.swapaxes(v,1,2)
    target=np.stack((S[:,0,0],S[:,0,1],S[:,1,1]),axis=1)
    return target[:,:,None]*N[:,None,:],float(np.max(abs(np.prod(out,axis=1)-K)))


def pull(W,A,Q,at,qt):
    root=np.sqrt(A*Q)
    tang=np.stack((W[1]/np.sqrt(A)[:,None],W[2]/np.sqrt(Q)[:,None]),axis=1)
    second=np.stack(((W[3]-at[:,None]/(2*A[:,None])*W[1])/A[:,None],
        (W[4]-qt[:,None]/(2*Q[:,None])*W[2])/root[:,None],
        (W[5]+qt[:,None]/(2*A[:,None])*W[1])/Q[:,None]),axis=1)
    return tang,second


def area_rows(g,x,u,metric,reg,options):
    ns,nu=len(x),len(u);full=g['X']
    ii=np.unique(np.linspace(0,ns-1,min(ns,options['project_radii']),dtype=int))
    jj=np.unique(np.linspace(0,nu-1,min(nu,options['project_angles']),dtype=int))
    ind=(ii[:,None]*nu+jj).ravel();X=full[:,ind];t=x[ind//nu]
    A,Q,at,qt=metric.read(t);K=g['targetK'][ind];N=g['N'][ind]
    tang,acc=pull(X,A,Q,at,qt)
    U,_,V=np.linalg.svd(tang,full_matrices=False);orth=U@V
    # Pick one measured orientation on each sampled connected positive
    # interval of the fixed target; this does not certify its unknown shape.
    sign=np.ones(len(K));K0=K[::len(jj)]
    H=(acc[:,0]+acc[:,2])*N;H=H.sum(axis=1).reshape(len(ii),len(jj)).sum(axis=1)
    for block in np.split(np.arange(len(ii)),np.flatnonzero((K0[1:]>0)!=(K0[:-1]>0))+1):
        if K0[block[0]]>0:
            row_sign=1 if H[block].sum()>=0 else -1
            sign.reshape(len(ii),len(jj))[block]=row_sign
    desired,error=gauss_targets(acc,N,K,options['curvature_budget'],sign,options['gauss_levels'])
    band=np.minimum((options['area_bands']*t).astype(int),options['area_bands']-1)
    def weights(z):
        z=np.asarray(z);return np.r_[np.diff(z)[0],z[2:]-z[:-2],np.diff(z)[-1]]/2
    q=(weights(x[ii])[:,None]*weights(u[jj])).ravel()*np.sqrt(A*Q)
    vel=np.cross(X[2],X[1]);area=np.linalg.norm(vel,axis=1);normal=vel/area[:,None]
    den=np.bincount(band,weights=q,minlength=options['area_bands']);bands=np.flatnonzero(den>0)
    def aggregate(f):return np.bincount(band,weights=q*f,minlength=len(den))[bands]/den[bands]
    basearea=aggregate(area/np.sqrt(A*Q)-1)
    et=(tang-orth).ravel();ea=((acc-desired)/options['curvature_budget']).ravel()
    rhs=np.r_[et,ea,basearea]
    kinds=np.r_[np.full(len(et),11),np.full(len(ea),12),np.full(len(basearea),13)].astype(int)
    cols=[]
    for dX in reg.columns(x,u,ind):
        dt,dd=pull(dX,A,Q,at,qt)
        dq=np.sum(normal*(np.cross(dX[2],X[1])+np.cross(X[2],dX[1])),axis=1)/np.sqrt(A*Q)
        cols.append(np.r_[dt.ravel(),(dd/options['curvature_budget']).ravel(),aggregate(dq)])
    C=np.array(cols).T
    return (C,rhs,kinds,np.empty((0,C.shape[1]))),dict(material_sites=len(ind),bands=bands.tolist(),
        relative_band_area=basearea.tolist(),positive_sheet_min=int(sign.min()),positive_sheet_max=int(sign.max()),
        maximum_projected_determinant_error=error,frame_rms=float(np.sqrt(np.mean(et**2))),
        normalized_covariant_acceleration_rms=float(np.sqrt(np.mean(ea**2))))


def choose(systems,o):
    # The first groups are actual derivative, contact and induced-metric
    # rows. Additional projection groups share exactly the same physical
    # controls. No extra zero trust rows are introduced by a projection.
    n=systems[0][0].shape[1];H=np.eye(n)*o['ridge'];f=np.zeros(n);trust=[];detail=[]
    for J,r,k,T in systems:
        if len(T):
            H+=o['trust_regularizer']*(T.T@T)/len(T);trust.append(T)
        for j,w in enumerate(o['family_weights']):
            ix=k==j
            if np.any(ix):
                scale=max(o['family_floors'][j],np.max(abs(r[ix])));A=J[ix]/scale;g=r[ix]/scale
                H+=(w/len(ix))*(A.T@A);f-=(w/len(ix))*(A.T@g)
        detail.append(np.bincount(k,minlength=len(o['family_weights'])).tolist())
    z=solve(H,f,assume_a='pos');mx=max(float(abs(T@z).max()) for T in trust)
    alpha=min(1.,1/max(mx,1e-14))
    return alpha*z,dict(controls=n,counts=detail,raw_trust=mx,trust_multiplier=alpha)
