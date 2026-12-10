"""Periodic high angular-mode system for actual radius .4 two-wave tubes.
First publication of this strong-input numerical budget. The equations and
the held-out residual use the true longitudinal arclength, including its
Jacobian. Finite singular vectors do not prove any infinite-system kernel.
"""
import json
import math
import os
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

RHO = .4

def geometry(q, epsilon):
    h = 2 * epsilon * np.cos(2*q)
    hq = -4 * epsilon * np.sin(2*q)
    jac = np.hypot(1, h)
    phase = .5 * np.arcsin(2 * epsilon * np.sin(2*q) / np.hypot(1, 2*epsilon))
    a, b = 1 / jac**2, hq / jac**3
    kx = a*np.cos(phase) - b*np.sin(phase)
    ky = a*np.sin(phase) + b*np.cos(phase)
    return jac, (kx-1j*ky)/2

def high_system(nmax, max_q, eps, halo):
    # Multiplying both exact equations by ds/dq gives a symmetric
    # first-order system in the material Fourier basis exp(2ilq).
    q = np.pi * np.arange(8192) / 8192
    jac, c = geometry(q, eps)
    table = [np.fft.fft(g)/len(q) for g in (jac, jac*c, jac*np.conj(c))]
    max_out_q = max_q + halo
    ni, no = nmax-1, nmax
    qi, qo = 2*max_q+1, 2*max_out_q+1
    def ind(uv, n, l): return (2*(n-2)+uv)*qi+l+max_q
    def out(uv, n, l): return (2*(n-2)+uv)*qo+l+max_out_q
    row, col, val = [], [], []
    def enter(r, k, x):
        row.append(r); col.append(k); val.append(x)
    for n in range(2, nmax+1):
        for l in range(-max_q, max_q+1):
            cu, cw = ind(0,n,l), ind(1,n,l)
            # M(U,W) = (J B U - i W_q, J A W - i U_q), where i*U_q=J A W.
            enter(out(0,n,l),cw,2*l); enter(out(1,n,l),cu,2*l)
            for p in range(-halo, halo+1):
                ell=l+p
                enter(out(0,n,ell),cu,n/RHO*table[0][p])
                # A_(n+1,n) = c sqrt((n-1)(n+2)) in the normalized modes.
                z=math.sqrt((n-1)*(n+2))*table[1][p]
                enter(out(0,n+1,ell),cu,-z); enter(out(1,n+1,ell),cw,z)
                if n>2:
                    z=math.sqrt((n-2)*(n+1))*table[2][p]
                    enter(out(0,n-1,ell),cu,-z); enter(out(1,n-1,ell),cw,z)
    mat=sparse.coo_matrix((val,(row,col)),shape=(2*no*qo,2*ni*qi)).tocsc()
    mat.eliminate_zeros()
    return mat

def measurements(nmax, max_q, eps, coeff, qcount):
    qs = np.pi*(np.arange(qcount)+.381)/qcount
    jac,c=geometry(qs,eps)
    ll=np.arange(-max_q,max_q+1)
    ex=np.exp(2j*np.outer(ll,qs))
    co=coeff.reshape(nmax-1,2,len(ll))
    u=co[:,0,:]@ex; w=co[:,1,:]@ex
    uq=(co[:,0,:]*(2j*ll))@ex; wq=(co[:,1,:]*(2j*ll))@ex
    def apply(arr):
        out=np.zeros((nmax,len(qs)),dtype=complex)
        for j,n in enumerate(range(2,nmax+1)):
            out[j+1]+=math.sqrt((n-1)*(n+2))*c*arr[j]
            if n>2:
                out[j-1]+=math.sqrt((n-2)*(n+1))*np.conj(c)*arr[j]
        return out
    aw,au = apply(w),apply(u)
    r0,r1=-au*jac,aw*jac
    modes=np.arange(2,nmax+1)[:,None]
    r0[:-1]+=jac*modes*u/RHO-1j*wq
    r1[:-1]+=-1j*uq
    all2=np.abs(r0)**2+np.abs(r1)**2
    density=np.abs(u)**2+np.abs(w)**2
    mass=np.mean(np.sum(density,axis=0))
    effective=np.sqrt(np.mean(np.sum(modes*density,axis=0))/np.mean(np.sum(density/modes,axis=0)))
    return dict(full_norm=float(np.sqrt(np.mean(np.sum(all2,axis=0))/mass)),
                top_missing_row=float(np.sqrt(np.mean(all2[-1])/mass)),
                max_station_norm=float(np.sqrt(np.max(np.sum(all2,axis=0))/mass)),
                effective_frequency=float(effective),
                input_top_quarter=float(np.mean(np.sum(density[modes[:,0]>.75*nmax],axis=0))/mass),
                input_first_four=float(np.mean(np.sum(density[:4],axis=0))/mass))

def run(nmax,max_q,eps):
    mat=high_system(nmax,max_q,eps,14)
    normal=(mat.conj().T@mat).tocsc()
    v0=np.cos(np.arange(normal.shape[0])*.517)+1j*np.sin(np.arange(normal.shape[0])*.231)
    eig,vec=eigsh(normal,k=3,sigma=-1e-8,which='LM',v0=v0,tol=1e-9,maxiter=3000)
    ix=np.argsort(eig);eig=eig[ix];vec=vec[:,ix]
    data=[]
    for j in range(3):
        v=vec[:,j]/np.linalg.norm(vec[:,j])
        d=measurements(nmax,max_q,eps,v,11*(2*max_q+1)+29)
        d['interior_normal_singular']=float(np.sqrt(max(0.,eig[j])))
        d['eigenpair_residual']=float(np.linalg.norm(normal@v-eig[j]*v))
        data.append(d)
    return dict(epsilon=eps,angular_max=nmax,longitudinal_max=max_q,
                q_halo=14,dimensions=list(mat.shape),records=data)

if __name__=='__main__':
    # The .005 rows are new unrestricted periodic-operator tests, not prior fitting runs.
    rows=[]
    for eps in (.005,.10,.20):
        for n,k in ((10,5),(18,9),(30,14),(46,20),(62,26)):
            record=run(n,k,eps)
            rows.append(record)
            print(json.dumps(record),flush=True)
            Path(os.environ.get('GLOBAL_RETURN','periodic-kernel-return.json')).write_text(
                json.dumps(rows,separators=(',',':'))+'\n')
