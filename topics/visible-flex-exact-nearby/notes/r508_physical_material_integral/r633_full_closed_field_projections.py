"""Signed material-time projections and full-spectrum energy of the two closed fields."""
import argparse
import bisect
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_negative_wave_reference_residual import bernstein
from r623_native_reference_material_defects import MASS,WEIGHTS,gauss,ld,only
from r633_closed_material_flux_frames import frames

LEVEL=6
HEAD=513
D=np.longdouble
TINY=D('1e-85')
UP=D('1.000005')
DEG=2*np.arange(7)+1


def norm(a):
    return np.sqrt(np.sum(a*a,dtype=D))


def radii_of_projection(a,b,h):
    # The exact angular basis is 1,sqrt(2) cos (or sin). Both coefficient
    # arrays below use that orthonormal convention. Angular derivative of a
    # height in this representation multiplies by the exact physical integer.
    factor=np.sqrt(h/DEG)[:,None]
    mode=3*np.arange(HEAD)
    return np.array([norm(factor*a),norm(factor*b*mode),norm(factor*b)])


def save_one(e,mom,energy,head2,tail2,tax,dxmax,panels,h,out):
    if not 1<=panels<=8192:raise ValueError(('unpriced number of summands',e,panels))
    # In native float64 the shared upward field envelopes dominate the signed
    # Legendre, Bernstein and angular evaluations. The 16385-term nonnegative
    # square norm costs <4e-12 relative and the <=8192 panel sums <2e-12;
    # pay 5e-10 of the full common L1 amplitude on every slot. Projection
    # error has norm <=sqrt(sum_{l<=6}(2l+1)) times the physical error.
    radius=np.sqrt(h)*(tax+D('5e-10')*dxmax)*7*UP+TINY
    full=(np.sqrt(np.maximum(0,energy))+np.sqrt(h)*(tax+D('5e-10')*dxmax))*UP+TINY
    p=(mom[0]*DEG[:,None]/h).astype(np.float32)
    v=(mom[1]*DEG[:,None]/h).astype(np.float32)
    err=radii_of_projection(mom[0]*DEG[:,None]/h-p,mom[1]*DEG[:,None]/h-v,h)
    radius=(radius+err+D('2e-12')*full)*UP+TINY
    proj=radii_of_projection(p.astype(D),v.astype(D),h)
    lower=np.maximum(0,proj/UP-radius-TINY)
    if np.any(lower>full):raise ArithmeticError('Bessel inequality inconsistent with directed radii')
    comp=np.sqrt(np.maximum(0,full**2-lower**2)+D('1e-13')*full**2)*UP+TINY
    out['projection'][e]=np.stack((p,v))
    out['projectionRadius'][e]=radius
    out['complement'][e]=comp
    out['fullNorm'][e]=full
    common=np.sqrt(h)*(tax+D('5e-10')*dxmax)
    head_upper=(np.sqrt(np.maximum(0,head2))+common)*UP+TINY
    out['headTimeComplement'][e]=np.sqrt(np.maximum(0,head_upper**2-lower**2)
                                              +D('1e-13')*head_upper**2)*UP+TINY
    out['angularTail'][e]=(np.sqrt(np.maximum(0,tail2))+common)*UP+TINY
    out['panels'][e]=panels


def run(direction,root,out):
    if np.finfo(D).nmant<63:raise ArithmeticError('extended sums required')
    with np.load(only(root/'mesh','installed-weights.npz',WEIGHTS)) as q:nodes=q['nodes']
    mesh=list(map(Q,nodes))
    x,wx,_=gauss()
    arrays=dict(projection=np.zeros((4119,2,7,HEAD),dtype=np.float32),
                projectionRadius=np.zeros((4119,3)),complement=np.zeros((4119,3)),
                fullNorm=np.zeros((4119,3)),headTimeComplement=np.zeros((4119,3)),
                angularTail=np.zeros((4119,3)),panels=np.zeros(4119,dtype=np.int32))
    cur=None
    info={};max_modes=0
    for l,r,items in frames(root,direction,info,limit=None):
        # The complete spectrum is used for EVERY element. Only the stored
        # time projection truncates at 512. All other actual modes are in the
        # separately bounded orthogonal complement, including adaptive tails.
        nf=max(f.v.shape[1] for f in items);max_modes=max(nf,max_modes)
        if not 1<=nf<=16385:raise ValueError('unpriced transform size')
        edges=[l]+mesh[bisect.bisect_right(mesh,l):bisect.bisect_left(mesh,r)]+[r]
        chunks=list(zip(edges,edges[1:]))
        if direction=='ns':chunks.reverse()
        for a,b in chunks:
            e=bisect.bisect_right(mesh,a)-1
            if not 0<=e<4119 or not mesh[e]<=a<b<=mesh[e+1]:raise ValueError('wrong element')
            if e!=cur:
                if cur is not None:save_one(cur,mom,sq,head2,tail2,rad,mag,pan,h,arrays)
                cur=e;h=ld(mesh[e+1]-mesh[e])
                mom=np.zeros((2,7,HEAD),dtype=D);sq=np.zeros(3,dtype=D)
                head2=np.zeros(3,dtype=D);tail2=np.zeros(3,dtype=D)
                rad=np.zeros(3,dtype=D);mag=np.zeros(3,dtype=D);pan=0;covered=Q(0)
            wr=wx*ld(b-a)
            y=np.zeros((len(x),nf));p=np.zeros_like(y)
            for f in items:
                t=np.asarray(ld((a-f.a)/(f.b-f.a))+ld((b-a)/(f.b-f.a))*x,dtype=float)
                k=f.v.shape[1]
                y[:,:k]+=bernstein(7,t)@f.v
                p[:,:k]+=bernstein(6,t)@f.d
            # f.v/f.d synthesize ordinary physical cosines. Divide their
            # nonconstant coefficients by sqrt(2) to pass to the orthonormal
            # modes before both integration and storage.
            y[:,1:]*=np.sqrt(.5);p[:,1:]*=np.sqrt(.5)
            m=3*np.arange(nf);n=min(HEAD,nf)
            for start,stop,total in ((0,n,head2),(n,nf,tail2)):
                if start==stop:continue
                vj=y[:,start:stop];pj=p[:,start:stop];mj=m[start:stop]
                vv=np.einsum('qj,qj->q',vj,vj)
                pp=np.einsum('qj,qj->q',pj,pj)
                aa=np.einsum('qj,j,qj->q',vj,mj*mj,vj,optimize=True)
                total+=np.array([wr@pp,wr@aa,wr@vv],dtype=D)
            sq=head2+tail2
            t=ld((2*a-mesh[e]-mesh[e+1])/(mesh[e+1]-mesh[e]))+2*ld((b-a)/(mesh[e+1]-mesh[e]))*x
            P=np.polynomial.legendre.legvander(t,LEVEL)
            T=(wr[:,None]*P).T
            mom[0,:,:n]+=T@p[:,:n].astype(D)
            mom[1,:,:n]+=T@y[:,:n].astype(D)
            mag=np.maximum(mag,sum(f.sup for f in items));rad=np.maximum(rad,sum(f.error for f in items))
            pan+=1;covered+=b-a
            if (direction=='sn' and b==mesh[e+1]) or (direction=='ns' and a==mesh[e]):
                if covered!=mesh[e+1]-mesh[e]:raise ValueError('incomplete combined spectrum')
    if cur is None:raise ValueError('missing actual fields')
    save_one(cur,mom,sq,head2,tail2,rad,mag,pan,h,arrays)
    if np.any(arrays['panels']<=0) or not all(np.all(np.isfinite(v)) for v in arrays.values()):
        raise ValueError('incomplete signed moments')
    out.mkdir(exist_ok=True,parents=True)
    dest=out/(direction+'-full-signed-projections.npz')
    np.savez_compressed(dest,nodes=nodes,**arrays)
    rec=dict(direction=direction,sha=hashlib.sha256(dest.read_bytes()).hexdigest(),
             maximumModes=max_modes,panels=int(arrays['panels'].sum()),**info)
    dest.with_suffix('.json').write_text(json.dumps(rec,sort_keys=True)+'\n')
    print('FULL_SIGNED_PROJECTIONS',json.dumps(rec,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('direction',choices=('sn','ns'))
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.direction,a.root,a.out)
