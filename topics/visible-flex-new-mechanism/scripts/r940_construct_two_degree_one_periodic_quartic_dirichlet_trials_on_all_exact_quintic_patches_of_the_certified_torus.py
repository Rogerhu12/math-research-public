"""Construct exact C0 quartic periodic period-one trials on the original rational patches."""
import math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from numpy.polynomial import Polynomial
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body


def lagrange():
    out=[]
    for i in range(5):
        coeff=[F(1)]
        for k in range(5):
            if k==i:continue
            a=F(-k,i-k);b=F(4,i-k)
            z=[F(0)]*(len(coeff)+1)
            for j,c in enumerate(coeff):z[j]+=a*c;z[j+1]+=b*c
            coeff=z
        out.append(coeff)
    return out


def bern(d,x):
    return np.array([[math.comb(d,i)*u**i*(1-u)**(d-i) for i in range(d+1)] for u in x])


def trial(J):
    n,m=J.shape[:2]
    return trial_controls(body.control(J).reshape(-1,6,6,3),n,m)


def trial_controls(controls,n,m):
    ncell=n*m;dim=4*n*4*m
    p=controls.astype(float)/body.D
    x,w=np.polynomial.legendre.leggauss(7);x=(1+x)/2;w=w/2
    z=lagrange();basis=[Polynomial([float(c) for c in poly]) for poly in z]
    v=np.array([u(x) for u in basis]).T;der=np.array([u.deriv()(x) for u in basis]).T
    v0=np.einsum('ij,kl->ikjl',der,v).reshape(49,25)
    v1=np.einsum('ij,kl->ikjl',v,der).reshape(49,25)
    unit=np.zeros((49,2,2));unit[:,0,0]=1/n;unit[:,1,1]=1/m
    d=np.stack((v0,v1),axis=1)
    i,j=np.indices((n,m));ii,jj=np.indices((5,5))
    ids=(((4*i.flatten()[:,None]+ii.flatten())%(4*n))*(4*m)
        +(4*j.flatten()[:,None]+jj.flatten())%(4*m))
    rows=np.repeat(ids,25,axis=1).ravel();cols=np.tile(ids,(1,25)).ravel()
    blocks=[];rhs=np.zeros((dim,2))
    b4,b5=bern(4,x),bern(5,x)
    for start in range(0,ncell,48):
        a=p[start:start+48]
        xu=np.einsum('ai,xijd,bj->xabd',b4,5*np.diff(a,axis=1),b5,optimize=True).reshape(-1,49,3)
        xv=np.einsum('ai,xijd,bj->xabd',b5,5*np.diff(a,axis=2),b4,optimize=True).reshape(-1,49,3)
        c=np.zeros((len(a),49,2,2));den=np.linalg.norm(np.cross(xu,xv),axis=-1)
        c[:,:,0,0]=np.sum(xv*xv,axis=-1)
        c[:,:,1,1]=np.sum(xu*xu,axis=-1)
        c[:,:,0,1]=c[:,:,1,0]=-np.sum(xu*xv,axis=-1)
        c*=((w[:,None]*w[None]).ravel()[None,:]/den)[:,:,None,None]
        blocks.append(np.einsum('nai,xnab,nbj->xij',d,c,d,optimize=True).ravel())
        rr=-np.einsum('nai,xnab,nbj->xij',d,c,unit,optimize=True)
        np.add.at(rhs,ids[start:start+len(a)].ravel(),rr.reshape(-1,2))
    stiff=sparse.coo_matrix((np.concatenate(blocks),(rows,cols)),shape=(dim,dim)).tocsc()
    sol=np.zeros((dim,2));sol[1:]=splu(stiff[1:,1:]).solve(rhs[1:])
    # Quartic nodal functions expressed exactly as degree-five Bernstein polynomials.
    t=[[sum(z[j][h]*F(math.comb(k,h),math.comb(5,h)) for h in range(min(4,k)+1))
        for j in range(5)] for k in range(6)]
    dt=math.lcm(*(v.denominator for row in t for v in row))
    ti=np.array([[int(v*dt) for v in row] for row in t],dtype=np.int64)
    unit_q=2**30;qn=np.rint(sol*unit_q).astype(np.int64)
    largest=int(abs(qn).max())*int(abs(ti).sum(axis=1).max())**2
    if max(largest,unit_q*dt*dt,int(abs(controls).max()),body.D)>=2**53:
        raise ArithmeticError('control-net exact conversion exceeds binary64')
    nets=[]
    for k in range(2):
        raw=qn[ids,k].reshape(ncell,5,5)
        nets.append(ti@raw@ti.T)
    chart=np.stack(nets,axis=-1)
    chart=chart.reshape(n,m,6,6,2)
    if (not np.array_equal(chart[:,:,5],np.roll(chart[:,:,0],-1,axis=0))
        or not np.array_equal(chart[:,:,:,5],np.roll(chart[:,:,:,0],-1,axis=1))):
        raise ArithmeticError('periodic material trial fails a complete edge trace')
    return controls,chart,dt*dt*unit_q,dict(dim=dim,stiffness_nnz=stiff.nnz,
        max_nodal_value=float(abs(qn).max()/unit_q),max_control_numerator=largest)


def write_inputs():
    raw=next(Path('saved-registered-inputs').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    with np.load(raw) as old:J=old['J']
    if J.shape!=(48,96,32,3,3,3):raise ValueError(J.shape)
    audit=[]
    for frame in (0,47):
        p,u,den,ret=trial(J[frame]);audit.append(ret)
        with open('dirichlet-input-'+str(frame)+'.bin','wb') as f:
            np.array([96,32,body.D,den],dtype='<i8').tofile(f)
            p.astype('<i8').tofile(f);u.astype('<i8').tofile(f)
        print('TRUE PERIOD TRIAL',frame,ret,flush=True)
    return audit
