"""Return the full rectangular Jacobian of the canonical log density against its real physical normal controls."""
import numpy as np
from scipy.ndimage import spline_filter
import exact_periods as hp
from normal_density import PARS
from harmonic_world import wrapcoef

def solves(o,rhs):
    # Replicate the same scalar SPD periodic system over a small batch of right-hand sides.
    n,m=o.shape;rhs=rhs-rhs.mean(axis=(0,1),keepdims=True);K=o.k[:,None,None];L=o.l[None,:,None]
    def grad(a):
        z=np.fft.fft2(a,axes=(0,1))
        return np.stack([np.fft.ifft2(c*z,axes=(0,1)).real for c in (K,L)],axis=-2)
    def negdiv(a):
        z=-(K*np.fft.fft2(a[:,:,0],axes=(0,1))+L*np.fft.fft2(a[:,:,1],axes=(0,1)))
        return np.fft.ifft2(z,axes=(0,1)).real
    def op(a):return negdiv(np.einsum('...ij,...jk->...ik',o.C,grad(a)))+a.mean((0,1))
    def pre(a):return np.fft.ifft2(np.fft.fft2(a,axes=(0,1))/o.pre[:,:,None],axes=(0,1)).real
    x=np.zeros_like(rhs);r=rhs.copy();z=pre(r);d=z.copy()
    rz=(r*z).sum((0,1));nr=np.sqrt((rhs*rhs).sum((0,1)));live=nr>1e-13
    for k in range(400):
        if not np.any(live):break
        ad=op(d);den=(d*ad).sum((0,1));alpha=np.divide(rz,den,out=np.zeros_like(rz),where=live & (den>0))
        x+=d*alpha;r-=ad*alpha
        live=(r*r).sum((0,1))>(np.maximum(nr,1)*2.e-11)**2
        z=pre(r);rz2=(r*z).sum((0,1));beta=np.divide(rz2,rz,out=np.zeros_like(rz),where=live & (abs(rz)>1e-50))
        d=z+d*beta;d*=live;rz=rz2
    err=np.sqrt(((op(x)-rhs)**2).sum((0,1)))/np.maximum(1,nr)
    if err.max()>5e-9:raise ArithmeticError(('canonical density JVP batch residual',float(err.max())))
    return x,grad(x)
def columns(sample,chunk=8):
    st=sample.phase;o=sample.o;sh=st.sh
    J=np.empty((len(sample.x),PARS+2));invD=np.linalg.inv(o.D)
    gradz=np.linalg.solve(sample.DU.swapaxes(-1,-2),sample.gradx[...,None])[...,0]
    J[:,-2:]=-gradz
    h=st.ig.field(sample.h)[:,1:3];T=o.T.reshape(-1,2,3)
    for k in range(0,PARS,chunk):
        ids=np.arange(k,min(PARS,k+chunk));w=[]
        for j in (1,2):w.append(st.ig.basis.b[j][:,ids].toarray()[:,:,None]*st.n[ids])
        dT=np.stack(w,axis=1)@sample.L.T+np.einsum('aji,hki->ajhk',h,sample.dL[ids])
        dG=np.einsum('aihq,ajq->aijh',dT,T)+np.einsum('aiq,ajhq->aijh',T,dT)
        dG=dG.reshape(*sh,2,2,len(ids))
        dl=.5*np.einsum('abij,abijh->abh',o.inverse,dG)
        dC=o.C[...,None]*dl[:,:,None,None,:]-o.density[:,:,None,None,None]*np.einsum('abij,abjkh,abkl->abilh',o.inverse,dG,o.inverse)
        ref=np.einsum('abijh,abjk->abikh',dC,o.D).reshape(*sh,2,2*len(ids))
        RHS=np.fft.ifft2(o.k[:,None,None]*np.fft.fft2(ref[:,:,0],axes=(0,1))+o.l[None,:,None]*np.fft.fft2(ref[:,:,1],axes=(0,1)),axes=(0,1)).real
        pot,dpot=solves(o,RHS)
        dens=dl-np.mean(o.density[...,None]*dl,axis=(0,1))/o.density.mean()
        dD=dpot.reshape(*sh,2,2,len(ids));dens-=np.einsum('abji,abijh->abh',invD,dD)
        # Cardinal periodic interpolation uses exactly the same grid-wrapped quintic prefilter as the actual inverse atlas.
        raw=np.concatenate([dens,pot.reshape(*sh,2*len(ids))],axis=2)
        filt=np.stack([spline_filter(raw[:,:,j],order=5,mode='grid-wrap') for j in range(raw.shape[2])],axis=-1)
        val=sample.b.b[0]@filt.reshape(-1,3*len(ids))
        J[:,ids]=val[:,:len(ids)]-np.einsum('pi,pih->ph',gradz,val[:,len(ids):].reshape(-1,2,len(ids)))
    return J
