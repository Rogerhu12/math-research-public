"""Compress the actual disk boundary form and test arbitrary time-dependent interior registrations."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from r940_price_the_actual_outward_world_with_free_harmonic_disk_coordinates_and_differentiate_its_area_moments import actual, polar_mesh, inner_disk
from r940_eliminate_the_full_orbit_metric_on_the_actual_registered_high_excess_world import FastProfile


def pair_basis(z):
    return np.stack((z.real,z.imag),axis=-1).reshape(z.shape[:-1]+(2*z.shape[-1],))


def blocks(ref,cfg,raw,n,m,freq):
    mesh,count=polar_mesh(ref,n,m)
    r,theta,weight,vid,B,DB=mesh
    F=actual(ref,cfg,raw,r,theta)
    g=F@F.transpose(0,2,1)
    A=np.linalg.inv(g)*np.sqrt(np.linalg.det(g))[:,None,None]
    G=weight[:,None,None]*((DB@A)@DB.transpose(0,2,1))
    ii=np.broadcast_to(vid[:,:,None],G.shape).ravel()
    jj=np.broadcast_to(vid[:,None,:],G.shape).ravel()
    central=inner_disk(m)[0]
    ic,jc=np.indices((m,m))
    K=coo_matrix((np.r_[G.ravel(),central.ravel()],
                  (np.r_[ii,ic.ravel()],np.r_[jj,jc.ravel()])),shape=(count,count)).tocsc()
    H=np.zeros((count,2*freq))
    base=np.zeros((2*freq,2*freq))
    ks=np.arange(1,freq+1)
    for j in range(0,len(r),7000):
        sl=slice(j,j+7000)
        Y=(r[sl,None]*np.exp(1j*theta[sl,None]))**ks
        L=np.stack((pair_basis(Y*ks/r[sl,None]),pair_basis(1j*ks*Y)),axis=1)
        wAL=weight[sl,None,None]*(A[sl]@L)
        base+=np.einsum('nai,naj->ij',L,wAL)
        b=DB[sl]@wAL
        for k in range(4):
            np.add.at(H,vid[sl,k],b[:,k,:])
    h=2*np.pi/m
    Y0=np.exp(1j*np.arange(m)[:,None]*h*ks)
    load=h*ks*np.sinc(ks/m)**2 *Y0
    H[:m]+=pair_basis(.02**ks*load)
    base+=np.diag(np.repeat(np.pi*ks*.02**(2*ks),2))
    val=splu(K[:-m,:-m]).solve(-H[:-m])
    correction=np.vstack((val,np.zeros((m,2*freq))))
    upper=base+H.T@correction
    upper=(upper+upper.T)/2
    flux=np.zeros_like(H)
    flux[-m:]=pair_basis(-1j*load)
    stream=np.zeros_like(H)
    stream[1:]=splu(K[1:,1:]).solve(flux[1:])
    lower=flux.T@stream
    lower=(lower+lower.T)/2
    return lower,upper,correction,stream,count


def rotation(phi,k):
    ret=np.zeros((2*k,2*k))
    for a in range(k):
        c=np.cos((a+1)*phi);s=np.sin((a+1)*phi)
        ret[2*a:2*a+2,2*a:2*a+2]=[[c,-s],[s,c]]
    return ret


def solve(lo,up,phi):
    R=rotation(phi,len(lo)//2)
    value,vector=eigh(R.T@lo@R,up,subset_by_index=[len(lo)-1,len(lo)-1])
    return value[-1],vector[:,-1]


def main():
    cp,refp,wp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('world')
    ref=FastProfile(refp,cfg['reference_parameters'])
    raw=np.load(wp);freq=cfg['boundary_frequencies']
    for n,m in cfg['boundary_meshes']:
        lo,up,cor,flux,count=blocks(ref,cfg,raw,n,m,freq)
        phi=np.pi*np.arange(161)/160
        lam=np.array([solve(lo,up,v)[0] for v in phi])
        k=int(np.argmax(lam));angle=phi[k];value,vec=solve(lo,up,angle)
        R=rotation(angle,freq);rotated=R@vec
        tolerance=(value-1)/(value+1)
        singles=[]
        for z in range(freq):
            ix=slice(2*z,2*z+2)
            a=np.linalg.eigvalsh(lo[ix,ix])[-1]
            b=np.linalg.eigvalsh(up[ix,ix])[0]
            singles.append((a-b)/(a+b))
        print('ARBITRARY_INTERIOR_CLOCK_BOUNDARY_TEST',n,m,count,'first blocks',singles,
              'angle over pi',k,'/ 160','energy ratio',value,'relative tolerance',tolerance,
              'upper',vec@up@vec,'lower',rotated@lo@rotated,flush=True)
        path=out/('actual-trial-trace-and-two-stream-functions-'+str(n)+'-'+str(m)+'.npz')
        np.savez_compressed(path,trace=vec,phase_index=k,phase_denominator=160,frequencies=freq,
                            upper_correction=cor@vec,lower_stream=flux@rotated,
                            lower_form=lo,upper_form=up,world=cfg['world_sha'],n=n,m=m)
if __name__=='__main__':
    main()
