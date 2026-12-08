"""Rectangular differential of all three independent components of each actual material tensor."""
import numpy as np
from scipy.ndimage import spline_filter
from density_jac import solves
from real_jac import tangent_variations
from normal_density import PARS
from tensor_load import normalized


def response(sample,dT,darea,dU,dK):
    Kinv=sample.Kinv;Tz=sample.registered_tangents;Q,det,S=normalized(sample)
    W=sample.Wraw@sample.L.T;H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    HU=sample.b.jets(sample.chart)[:,[3,4,4,5]].reshape(-1,2,2,2)
    dx=-np.einsum('pji,pih->pjh',Kinv,dU)
    raw=np.moveaxis(dT,2,-1)+np.einsum('pjki,pkh->pjih',H,dx)
    D=dK+np.einsum('pjkc,pkh->pcjh',HU,dx)
    dTz=sample.scale*np.einsum('pja,pjih->paih',Kinv,raw)-np.einsum('pja,pcjh,pci->paih',Kinv,D,Tz)
    dTz-=.5*Tz[:,:,:,None]*darea[None,None,None,:]
    dG=np.einsum('paih,pbi->pabh',dTz,Tz)+np.einsum('pai,pbih->pabh',Tz,dTz)
    dlog=.5*np.einsum('pab,pabh->ph',np.linalg.inv(sample.worldG),dG)
    ds=np.einsum('aj,pabh,bk->pjkh',Q,dG,Q)/det[:,None,None,None]-S[...,None]*dlog[:,None,None,:]
    return np.stack([dlog,(ds[:,0,0]-ds[:,1,1])/2,ds[:,0,1]],axis=1)


def columns(sample,chunk=6):
    st,o,sh=sample.phase,sample.o,sample.phase.sh
    nz=len(sample.x)
    J=np.empty((nz,3,PARS+2))
    shifts=np.broadcast_to(np.eye(2),(nz,2,2))
    J[:,:,-2:]=response(sample,np.zeros((nz,2,2,3)),np.zeros(2),shifts,np.zeros((nz,2,2,2)))
    base = st.ig.field(sample.h)[:, 1:3]
    T = o.T.reshape(-1, 2, 3)
    for k in range(0, PARS, chunk):
        ids = np.arange(k, min(PARS, k+chunk))
        dT = tangent_variations(st.ig, ids, st.n, sample.L, base, sample.dL)
        dG = np.einsum('aihq,ajq->aijh', dT, T) + np.einsum('aiq,ajhq->aijh', T, dT)
        dG = dG.reshape(*sh, 2, 2, len(ids))
        dl = .5*np.einsum('abij,abijh->abh', o.inverse, dG)
        dC = o.C[..., None]*dl[:, :, None, None, :] - o.density[:, :, None, None, None]*np.einsum(
            'abij,abjkh,abkl->abilh', o.inverse, dG, o.inverse)
        Cgrad = np.einsum('abijh,abjk->abikh', dC, o.D).reshape(*sh, 2, 2*len(ids))
        rhs = np.fft.ifft2(
            o.k[:, None, None]*np.fft.fft2(Cgrad[:, :, 0], axes=(0, 1)) +
            o.l[None, :, None]*np.fft.fft2(Cgrad[:, :, 1], axes=(0, 1)), axes=(0, 1)).real
        pot, _ = solves(o, rhs)
        filt = np.stack([spline_filter(pot[:, :, j], order=5, mode='grid-wrap')
                         for j in range(2*len(ids))], axis=-1).reshape(-1, 2*len(ids))
        dU = (sample.b.b[0] @ filt).reshape(-1, 2, len(ids))
        dK = np.stack([(sample.b.b[1+j] @ filt).reshape(-1, 2, len(ids))
                       for j in range(2)], axis=2)
        mark_dt = tangent_variations(sample.samples, ids, st.n, sample.L, sample.Wraw[:, 1:3], sample.dL)
        darea=np.mean(o.density[...,None]*dl,axis=(0,1))/o.density.mean()
        J[:,:,ids]=response(sample,mark_dt,darea,dU,dK)
    return J
