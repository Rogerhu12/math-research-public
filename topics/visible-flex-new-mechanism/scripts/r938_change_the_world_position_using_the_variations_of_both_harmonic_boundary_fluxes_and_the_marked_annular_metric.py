"""Fit real three-dimensional bends using both hard boundary fluxes and the implicit harmonic re-registration."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq
import r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations as hodge

def basis_values(x,u,cuts,modes,paired=False):
    if not paired:x,u=np.meshgrid(x,u,indexing='ij')
    x,u=np.broadcast_arrays(x,u)
    kn=np.r_[np.zeros(4),cuts,np.ones(4)];nr=len(kn)-4
    B=BSpline(kn,np.eye(nr),3)
    k=np.arange(1,modes+1)
    ang=u[...,None]*k
    cos=np.cos(ang);sin=np.sin(ang);one=np.ones_like(x)[...,None]
    F=[np.concatenate((one,cos,sin),axis=-1),np.concatenate((one*0,-sin*k,cos*k),axis=-1),
        np.concatenate((one*0,-cos*k*k,-sin*k*k),axis=-1)]
    out=[]
    for dx,dv in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        out.append((B(x,dx)[...,4:-4,None]*F[dv][...,None,:]).reshape(x.shape+(-1,)))
    return np.array(out)

def move(W,b,coeff,L):
    delta=np.einsum('k...j,ja->k...a',b,coeff,optimize=True)
    delta[[1,4]]/=L;delta[3]/=L*L
    return W+delta

def frame(P,f,radial,L):
    J=np.transpose(f[1:3],(1,2,0))
    Ji=np.linalg.inv(J)
    x=radial.inverse(f[0,:,0])
    v=np.stack((radial.map(x,1)/L,1/radial.p(x)),axis=1)
    D=np.swapaxes(Ji,1,2)@P
    U=D*v[:,:,None]
    H=U@np.swapaxes(U,1,2);E=H[:,0,0];F=H[:,0,1];G=H[:,1,1]
    values=np.array([.5*np.log(E),.5*np.log(G),F/np.sqrt(E*G)])
    return Ji,x,D,U,v,values

def delta_frame(state,P,dP,df,radial):
    Ji,x,D,U,v,vals=state
    dJ=np.transpose(df[1:3],(1,2,0))
    dD=np.swapaxes(Ji,1,2)@(dP-np.swapaxes(dJ,1,2)@D)
    dx=df[0,:,0]/radial.map(x,1)
    dlogv=np.stack((radial.map(x,2)/radial.map(x,1),-radial.p(x,1)/radial.p(x)),axis=1)*dx[:,None]
    dU=dD*v[:,:,None]+U*dlogv[:,:,None]
    M=dU@np.swapaxes(U,1,2);dH=M+np.swapaxes(M,1,2)
    E=np.exp(2*vals[0]);G=np.exp(2*vals[1])
    z0=.5*dH[:,0,0]/E;z1=.5*dH[:,1,1]/G
    return np.stack((z0,z1,dH[:,0,1]/np.sqrt(E*G)-vals[2]*(z0+z1)))

def curvature(W):
    C=W.reshape(6,-1,3);X,T,U,A,M,D=C
    N=np.cross(U,T);N/=np.linalg.norm(N,axis=1)[:,None]
    P=np.stack((T,U),axis=1);I=P@np.swapaxes(P,1,2)
    b=np.empty_like(I);b[:,0,0]=hodge.dot(N,A);b[:,0,1]=b[:,1,0]=hodge.dot(N,M);b[:,1,1]=hodge.dot(N,D)
    Q=np.linalg.inv(np.linalg.cholesky(I))
    vals,vec=np.linalg.eigh(Q@b@np.swapaxes(Q,1,2))
    return C,N,P,vals,np.swapaxes(Q,1,2)@vec

def dcurv(data,dW):
    C,N,P,k,V=data
    dX,dT,dU,dA,dM,dC=dW.reshape(6,-1,3)
    T,U=C[1:3];raw=np.cross(dU,T)+np.cross(U,dT)
    dn=(raw-hodge.dot(N,raw)[:,None]*N)/np.linalg.norm(np.cross(U,T),axis=1)[:,None]
    out=[]
    for j in range(2):
        a=V[:,0,j];b=V[:,1,j]
        h=a[:,None]**2*C[3]+2*(a*b)[:,None]*C[4]+b[:,None]**2*C[5]
        dh=a[:,None]**2*dA+2*(a*b)[:,None]*dM+b[:,None]**2*dC
        v=a[:,None]*T+b[:,None]*U;dv=a[:,None]*dT+b[:,None]*dU
        out.append(hodge.dot(dn,h)+hodge.dot(N,dh)-2*k[:,j]*hodge.dot(v,dv))
    return np.array(out).T

def make_direction(W,L,basis,radial,spatial,family):
    free=hodge.Harmonic(W,L,basis,radial)
    locked=hodge.Harmonic(W,L,basis,radial,True)
    scale,ratio=locked.safe_scale()
    coords=hodge.coordinates(basis,radial,scale*locked.coeff)
    P,I,inv,A=locked.info
    fr=frame(P,coords,radial,L)
    freecoords=hodge.coordinates(basis,radial,free.coeff)
    current=(A@free.grad[:,:,0,None])[:,:,0]
    rim=np.r_[np.arange(len(basis.v)),np.arange(basis.n-len(basis.v),basis.n)]
    flux=free.T*current[rim,0]-1.
    fv=freecoords[2,rim,1]-1.
    bend=curvature(W);k=bend[3];nk=min(len(k),40)
    ks=np.argpartition(abs(k).max(axis=1),-nk)[-nk:]
    target=family['bend']
    krows=(abs(k[ks])>target*.9)
    usek=np.sign(k[ks])[krows]
    def rows(v,fl,av,kr):
        return np.r_[v.ravel()/np.sqrt(v.size),family['flux']*fl/np.sqrt(len(fl)),
            family['angle']*av/np.sqrt(len(av)),family['curve']*kr/np.sqrt(max(1,kr.size))]
    residual=rows(fr[-1],flux,fv,np.maximum(abs(k[ks])[krows]/target-1.,0.))
    cols=[];ns=spatial.shape[-1];eye=np.eye(3)
    for j in range(ns):
        for axis in eye:
            delta=spatial[...,j,None]*axis
            dP=np.stack((delta[1],delta[2]),axis=-2).reshape(-1,2,3)
            _,dA=hodge.tensor_variation(P,inv,A,dP)
            dc,_=locked.response(dA);du,dT=free.response(dA)
            df=np.stack([M@(scale*dc) for M in basis.mats])
            dg=np.stack([M@du for M in basis.mats[1:3]],axis=1)
            dflux=(dA@free.grad[:,:,0,None]+A@dg[:,:,0,None])[:,0,0]
            dval=delta_frame(fr,P,dP,df,radial)
            delta=delta.copy();delta[[1,4]]/=L;delta[3]/=L*L
            dk=dcurv(bend,delta)
            cols.append(rows(dval,dT*current[rim,0]+free.T*dflux[rim],dg[rim,1,1],usek*dk[ks][krows]/target))
    M=np.array(cols).T
    reg=family['ridge']*(.25+np.linalg.norm(M,axis=0))
    step=lstsq(np.vstack((M,np.diag(reg))),np.r_[-residual,np.zeros(M.shape[1])],lapack_driver='gelsy')[0].reshape(ns,3)
    variation=move(W*0,spatial,step,L)
    peaks=np.linalg.norm(variation.reshape(6,-1,3),axis=2).max(axis=1)
    fac=min(1.,float(np.min(np.asarray(family['trust'])/np.maximum(peaks,1e-14))))
    return step*fac,dict(columns=int(len(cols)),trust_scale=fac,linear_rows=len(residual),locked_scale=scale,
        base_curvature=float(abs(k).max()),residual_rms=float(np.linalg.norm(residual)),unit_jet_peaks=peaks.tolist())
