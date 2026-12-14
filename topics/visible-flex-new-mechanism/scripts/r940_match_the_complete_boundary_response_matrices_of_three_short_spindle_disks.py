"""Fit screened Dirichlet response matrices of three physical return disks.

Reported prices use each triangulated metric. The massless Stokes test uses
only the trace pairing and primal energies. It does not identify interior
vertices between different poses.
"""
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, svdvals
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

from r940_balance_the_harmonic_disk_clocks_and_area_measures_of_three_short_physical_receivers import (
    Domain, local, stiffness, scatter, radial, material, transition, boundary, build
)

MASS=(np.eye(3)+1.)/12.
MU=(0.,.6,4.)
WEIGHTS=(1.,.65,.55)


def harmonic_traces(count,modes):
    a=np.arange(count)*2*np.pi/count
    k=np.arange(1,modes+1)
    scale=np.sqrt(np.pi*k)
    return np.column_stack((np.full(count,1/np.sqrt(2*np.pi)),
                            np.cos(a[:,None]*k)/scale,np.sin(a[:,None]*k)/scale))


def whiten(m):
    lam,O=eigh((m+m.T)/2)
    if lam[0]<=0: raise ArithmeticError(('nonpositive energy',lam[0]))
    return (O/np.sqrt(lam))@O.T


class Response:
    def __init__(self,domain):
        self.d=domain

    def evaluate(self,vector,modes,regularization,details=False):
        d=self.d
        n=len(d.V);T=d.T;bd=d.border;fi=d.free
        trace=harmonic_traces(len(bd),modes)
        cross=.5*(trace.T@np.roll(trace,-1,axis=0)-np.roll(trace,-1,axis=0).T@trace)
        I=np.broadcast_to(T[:,:,None],(len(T),3,3)).ravel()
        J=np.broadcast_to(T[:,None,:],(len(T),3,3)).ravel()
        states=[]
        coeffs=vector.reshape(3,-1)
        energy=[[] for _ in MU]
        cost=0.
        for j,(coeff,(X0,L0,mass0,amp)) in enumerate(zip(coeffs,d.shapes)):
            z=np.tanh(d.V@coeff)
            shift=amp*z
            prime=amp.copy()
            if j==0:
                inward=np.minimum(z,0.)
                shift=shift-.12*inward**4
                prime=prime-.48*inward**3
            X=X0*(1+shift[:,None])
            F,inv,A=local(X,T)
            L=stiffness(inv,A,T,n)
            M=coo_matrix(((A[:,None,None]*MASS).ravel(),(I,J)),shape=(n,n)).tocsr()
            fields=[]
            for k,mu in enumerate(MU):
                H=L+mu*M
                U=np.empty((n,trace.shape[1]))
                U[bd]=trace
                solve=splu(H[fi][:,fi].tocsc())
                U[fi]=solve.solve(-(H[fi][:,bd]@trace))
                E=trace.T@(H@U)[bd]
                E=(E+E.T)/2
                energy[k].append(E)
                fields.append(U)
            delta=X-X0
            lap=L0@delta
            bend=np.sum(lap**2/mass0[:,None])
            cost+=regularization*bend
            gx=2*regularization*(L0.T@(lap/mass0[:,None]))
            states.append((X0,X,z,prime,F,inv,A,fields,bend,gx))
        C=[];matrix_prices=[];matrix_rms=[]
        for k,E in enumerate(energy):
            mats=np.array(E);mean=mats.mean(axis=0)
            # Fixed diagonal preconditioner across poses: the Euclidean-area
            # squared trace normalization is built into the boundary signals.
            wt=np.ones(trace.shape[1])
            wt[0]=0. if MU[k]==0 else 1/np.sqrt(MU[k])
            mask=wt[:,None]*wt[None,:]
            residual=(mats-mean)*mask
            dim=2*modes+int(MU[k]>0)
            cost+=WEIGHTS[k]*np.sum(residual**2)/dim
            C.append(2*WEIGHTS[k]*residual*mask/dim)
            if details:
                block=slice(1,None) if MU[k]==0 else slice(None)
                prices=[]
                for i,j in [(0,1),(0,2),(1,2)]:
                    vals=eigh(mats[i][block,block],mats[j][block,block],eigvals_only=True)
                    ratio=max(vals[-1],1/vals[0])
                    prices.append(float((ratio-1)/(ratio+1)))
                matrix_prices.append(prices)
                matrix_rms.append(float(np.sqrt(np.sum(residual**2)/(3*dim))))
        shape_grad=[];area=[];bends=[];radius=[]
        for j,(X0,X,z,prime,F,inv,A,fields,bend,gx) in enumerate(states):
            if details:
                area.append(float(A.sum()));bends.append(float(bend))
                radius.append(float(np.linalg.norm(X,axis=1).max()))
                continue
            added=np.zeros_like(F)
            for k,(mu,U) in enumerate(zip(MU,fields)):
                D=U[T[:,1:]]-U[T[:,0,None]]
                DCD=(D@C[k][j])@D.transpose(0,2,1)
                tr=np.einsum('nij,nji->n',inv,DCD)
                if mu:
                    corners=U[T]
                    mass_value=np.einsum('nij,ji->n',(corners@C[k][j])@corners.transpose(0,2,1),MASS)
                    tr+=mu*mass_value
                added+=A[:,None,None]*(F@(tr[:,None,None]*inv-2*(inv@DCD@inv)))
            dx=added.transpose(0,2,1)
            gx+=scatter(T,np.concatenate((-dx.sum(axis=1,keepdims=True),dx),axis=1),n)
            shape_grad.append(d.V.T@(prime*(1-z*z)*np.sum(gx*X0,axis=1)))
        if not details:
            return float(cost),np.concatenate(shape_grad)
        wh=[whiten(E[1:,1:]) for E in energy[0]]
        stokes=[]
        for i,j in [(0,1),(0,2),(1,2)]:
            v=svdvals(wh[i]@cross[1:,1:]@wh[j])[0]**2
            stokes.append(float(max(0.,(v-1)/(v+1))))
        return dict(cost=float(cost),modes=modes,rms=matrix_rms,discrete_response=matrix_prices,
                    stokes=stokes,area=area,bending=bends,max_radius=radius)


def main():
    radial.radius=boundary
    material.twist=transition
    rings=int(os.environ.get('RINGS','24'))
    targets=build(int(os.environ.get('CENTERS','24000')))
    train=Response(Domain(targets,rings))
    hold=Response(Domain(targets,rings+13))
    x=np.zeros(3*train.d.ncoef)
    rng=np.random.default_rng(20261214)
    probe=rng.normal(size=len(x))*.05
    direction=rng.normal(size=len(x));direction/=np.linalg.norm(direction)
    h=1.e-6
    fd=(train.evaluate(probe+h*direction,4,.002)[0]-train.evaluate(probe-h*direction,4,.002)[0])/(2*h)
    grad=train.evaluate(probe,4,.002)[1]@direction
    print('SCHUR_SHAPE_DERIVATIVE',fd,grad,flush=True)
    assert abs(fd-grad)<2e-5*(1+abs(fd))
    rows=[]
    for stage,(m,bend) in enumerate([(4,.002),(4,.002),(7,.003),(10,.005)]):
        if stage:
            opt=minimize(lambda z:train.evaluate(z,m,bend),x,jac=True,method='L-BFGS-B',
                         bounds=[(-.75,.75)]*len(x),options=dict(maxiter=45,ftol=3e-9,maxls=18))
            x=opt.x
        row=dict(stage=stage,rings=rings,training=train.evaluate(x,m,bend,True),
                 independent=hold.evaluate(x,14,bend,True))
        rows.append(row)
        print('SHORT_SCHUR_RESPONSE',json.dumps(row),flush=True)
        Path('short-schur-response.json').write_text(json.dumps(rows,indent=2))
        np.savez_compressed('short-schur-response.npz',x=x)

if __name__=='__main__':
    main()
