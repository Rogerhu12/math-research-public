"""Exact block tangent from the production Cartesian Koiter HVP and separable harmonic jets."""
from copy import copy
import numpy as np
from q151_ritz import ORD


def local_material_tangent(shell, x):
    """At each node form the 15x15 derivative of the five weighted Cartesian jet forces."""
    jets=shell.jets(x)
    nr,nt=jets.shape[1:3]
    unit=np.zeros_like(jets)
    class LocalBasis:
        def apply(self, column):
            unit.fill(0.)
            unit[1+column//3,:,:,column%3]=1.
            return unit

        def adj(self, forces):
            return forces.transpose(1,2,0,3).reshape(nr,nt,15)

    local=copy(shell)
    local.jets=lambda _:jets
    local.basis=LocalBasis()
    action=local.hessian_action(x)
    return np.stack([action(j) for j in range(15)],axis=-1)


def cartesian_tangent(shell,x):
    """Accumulate full physical H_ij before body-frame/fixed-C projection, retaining unsymmetrized entries."""
    tangent=local_material_tangent(shell,x)
    basis=shell.basis
    nr,nt=tangent.shape[:2]
    nm,K,nc=basis.shape
    deriv=ORD[1:]
    bulk=np.zeros((nm,nm,nc,nc,K,K))
    for i,(bi,hi) in enumerate(deriv):
        b_left=basis.B[bi].transpose(1,2,0)[:,None,None,None,:,:]
        h_left=basis.H[hi]
        for j,(bj,hj) in enumerate(deriv):
            hprod=(h_left[:,:,None]*basis.H[hj][:,None,:]).reshape(nt,nm*nm)
            # Exact equal-weight sum over the original azimuth nodes. Constitutive
            # tensor already includes radial and angular weights, including the Jacobian.
            gij=tangent[:,:,3*i:3*i+3,3*j:3*j+3].transpose(0,2,3,1).reshape(nr*9,nt)
            moment=(gij@hprod).reshape(nr,3,3,nm,nm).transpose(3,4,1,2,0)
            b_right=basis.B[bj].transpose(1,0,2)[None,:,None,None,:,:]
            bulk+=b_left@(moment[...,None]*b_right)
    n=basis.size
    H=np.empty((shell.size,shell.size))
    H[:n,:n]=bulk.transpose(0,4,2,1,5,3).reshape(n,n)
    if len(basis.extra):
        enrich=np.stack([f[1:].transpose(1,2,0,3).reshape(nr,nt,15) for f in basis.extra],axis=-1)
        le=tangent@enrich
        etl=tangent.swapaxes(-1,-2)@enrich
        for e in range(len(basis.extra)):
            H[:n,n+e]=basis.adj(le[:,:,:,e].reshape(nr,nt,5,3).transpose(2,0,1,3))[:n]
            H[n+e,:n]=basis.adj(etl[:,:,:,e].reshape(nr,nt,5,3).transpose(2,0,1,3))[:n]
        H[n:,n:]=enrich.reshape(-1,len(basis.extra)).T@le.reshape(-1,len(basis.extra))
    return H

