"""Check every angular channel, interruption, and restart on the physical three-row operator."""
import importlib.util
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np
from scipy.sparse import csr_matrix

HERE=Path(__file__).resolve().parent


def module(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def data():
    rng=np.random.default_rng(426)
    nb,N,nr=12,64,36
    positive=np.array([1,2,4,8,13,19,25])
    planar=np.r_[positive,-positive]
    vertical=np.r_[0,positive]
    modes=np.r_[planar,vertical]
    basis=SimpleNamespace(nb=nb,na=len(modes),pm=planar,zm=vertical,modes=modes)
    B0=np.zeros((nr,nb))
    B1=np.zeros_like(B0)
    for row in range(nr):
        left=min(row*(nb-5)//nr,nb-6)
        B0[row,left:left+6]=rng.uniform(.05,.6,6)
        B1[row,left:left+6]=rng.uniform(-1,1,6)
    factors={int(k):(np.ones((6,nb)),None) for k in np.unique(abs(modes))}
    return SimpleNamespace(sig='fixture-full-x-y-z-with-angular-aliases',basis=basis,N=N,
        nodes=np.linspace(.01,.99,nr),bandwidth=5,shape=(nr*N*3,nb*len(modes)),
        factors=factors,B0=csr_matrix(B0),B1=csr_matrix(B1),
        Xs=rng.normal(size=(nr,N,3)),Xt=rng.normal(size=(nr,N,3)),
        bb=rng.uniform(.8,1.3,(nr,N)),weight=rng.uniform(.02,.05,(nr,N)))


def direct(linear):
    b=linear.basis
    v=np.zeros((linear.N,b.na,3))
    vu=np.zeros_like(v)
    u=np.arange(linear.N)*2*np.pi/linear.N
    for j,m in enumerate(b.pm):
        c,s=np.cos(m*u),np.sin(m*u)
        v[:,j,0],v[:,j,1]=c,s
        vu[:,j,0],vu[:,j,1]=-m*s,m*c
    for j,m in enumerate(b.zm,start=len(b.pm)):
        v[:,j,2]=np.cos(m*u)
        vu[:,j,2]=-m*np.sin(m*u)
    n=b.nb*b.na
    norm=np.zeros((n,n))
    for i in range(len(linear.nodes)):
        dr=(linear.B1[i].toarray().ravel()[None,:,None,None]*v[:,None,:,:]).reshape(linear.N,n,3)
        dt=(linear.B0[i].toarray().ravel()[None,:,None,None]*vu[:,None,:,:]).reshape(linear.N,n,3)
        s,t=linear.Xs[i,:,None,:],linear.Xt[i,:,None,:]
        bb,w=linear.bb[i,:,None],linear.weight[i,:,None]
        x=2*w*np.sum(s*dr,axis=-1)
        xy=np.sqrt(2)*w*np.sum(t*dr+s*dt,axis=-1)/bb
        y=2*w*np.sum(t*dt,axis=-1)/bb**2
        jac=np.vstack((x,xy,y))
        norm+=jac.T@jac
    return norm


def main():
    front=module(HERE/'3f95_r262_frontal_lm.py')
    native=module(HERE/'2ecf-m12-complete-gram-assembly-only.py')
    helper=HERE/'6a65-cartesian-complete-radial-normal.py'
    hook=module(HERE/'3f95_r262_partial_normal.py')
    linear=data()
    n=linear.shape[1]
    band0=front.PhysicalStrips(linear,native,helper,2).packed(0,n)
    norm=direct(linear)
    row,col=np.tril_indices(n)
    keep=row-col<band0.shape[0]
    if np.max(abs(norm[row[~keep],col[~keep]]))!=0:
        raise AssertionError('Missing physical coefficients outside the quintic bandwidth')
    R,C=row[keep],col[keep]
    scale=max(1.,np.max(abs(norm)))
    d0=float(np.max(abs(norm[R,C]-band0[R-C,C]))/scale)
    if d0>8e-13:
        raise AssertionError(('original independent dense Gram',d0))
    hook.install(front)
    with tempfile.TemporaryDirectory() as folder:
        top=Path(folder)
        os.environ['R262_FRONTAL_WORK']=str(top/'fresh')
        slicer=front.PhysicalStrips(linear,native,helper,2)
        fresh=slicer.packed(0,n)
        diff=float(np.max(abs(fresh-band0))/scale)
        if diff>8e-14:
            raise AssertionError(('tiled physical normal',diff))
        os.environ['R262_FRONTAL_WORK']=str(top/'restart')
        original=hook.PartialBand.checkpoint
        class Interrupted(Exception):
            pass
        def interrupt(self,arr,next_row,done=False):
            original(self,arr,next_row,done)
            if self.pointer.exists() and not done:
                raise Interrupted
        hook.PartialBand.checkpoint=interrupt
        try:
            try:
                slicer.packed(0,n)
            except Interrupted:
                pass
            else:
                raise AssertionError('No interruption')
        finally:
            hook.PartialBand.checkpoint=original
        pointer=top/'restart'/'active-physical-band'/'active.json'
        position=json.loads(pointer.read_text())['next']
        if not 0<position<len(linear.nodes):
            raise AssertionError('Invalid test restart position')
        resumed=slicer.packed(0,n)
        if fresh.tobytes(order='F')!=resumed.tobytes(order='F'):
            raise AssertionError('Interrupted solve did not recover the uninterrupted band')
        # A second physical column strip must ignore the prior complete band.
        part=slicer.packed(2*linear.basis.na,n)
        if part.tobytes(order='F')!=fresh[:,2*linear.basis.na:].tobytes(order='F'):
            raise AssertionError('A distinct physical strip inherited incompatible rows')
        state=json.loads(pointer.read_text())
        file=pointer.parent/state['file']
        with file.open('r+b') as bad:
            bad.seek(-1,2)
            value=bad.read(1)
            bad.seek(-1,2)
            bad.write(bytes([value[0]^1]))
        try:
            slicer.packed(2*linear.basis.na,n)
        except ValueError as err:
            if 'changed previous partial band' not in str(err):
                raise
        else:
            raise AssertionError('Corrupt raw band was accepted')
    print(json.dumps(dict(full_channels=linear.basis.na,nodes=len(linear.nodes),
        original_direct_relative=d0,tiled_original_relative=diff,resumed_after=position,
        recovered_exact_bytes=True,changed_binding_checked=True,corruption_rejected=True)))


if __name__=='__main__':
    main()
