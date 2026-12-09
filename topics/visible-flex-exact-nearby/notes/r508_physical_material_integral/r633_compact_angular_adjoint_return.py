"""Certify the continuous weighted angular return on the original two compact material patches."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path

import numpy as np

from material_terminal_slab import Basis, PhysicalField
from r508_material_scalar import Ball, Scalar
from r633_c2_gauss_taylor import basis_coefficients, derivative, real_base, N, HALF
from r633_clock_weighted_adjoint_sources import member, GEOMETRY, GAUSS

SMOOTH = '7323d79f4ef01e686c8cb260d9d1640dd57f913dda0ab103defa5594c5ea3a3c'
META = 'ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b'
JETS = '55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5'
CLOCK = '279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a'
UP = 1.000001
TINY = 1.e-120


def material_multipliers(base, force):
    w2, iw2, u, x, m, c, k, p, vtheta, iwgt, j, _ = [Ball(v[0],v[1]) for v in base]
    s = -m/c
    g = x/c
    lam = (2*k + 3*Ball(0.,force)*iwgt)/c
    return -c*j, (2*s, g, lam*p+(g-1)*u, lam*vtheta-2*s*u)


def jet_polynomials(raw, width, cosine, sine):
    v = basis_coefficients(Ball(raw))
    t = derivative(v,width)
    frequency = 3*np.arange(355)
    center, radius, analytic = [], [], []
    for basis, factor, matrix in [(t,-frequency,sine), (v,-frequency**2,cosine),
                                  (t,1,cosine), (v,-frequency,sine)]:
        balls = [p*np.broadcast_to(np.asarray(factor),355)[:,None] for p in basis]
        c = np.stack([b.c.T for b in balls])
        e = np.stack([np.broadcast_to(b.r,b.c.shape).T for b in balls])
        center.append(c@matrix)
        radius.append(((abs(c)*2.e-12+e).sum(axis=-1)*UP+TINY)[:,:,None])
        analytic.append(((abs(c)+e)@np.exp(.015*np.arange(355)))*UP+TINY)
    return np.asarray(center),np.asarray(radius),np.asarray(analytic)


def bound_return(base, force, jets, cosine, projector, weights, g):
    a, mult = material_multipliers(base,force)
    q, qerr, strips = jets
    c = np.stack([np.broadcast_to(v.c,(HALF,)) for v in mult])[:,None,None,:]
    e = np.stack([np.broadcast_to(v.r,(HALF,)) for v in mult])[:,None,None,:]
    r = np.sum(c*q,axis=0)
    er = UP*np.sum(e*abs(q)+(abs(c)+e)*qerr+2e-12*abs(c*q),axis=0)+TINY
    modulus = 200*strips.sum(axis=0)*UP+TINY

    # Retained empirical center, evaluated with its exact chosen dyadic coefficients.
    phi = r@projector
    rres = r-phi@cosine
    direct = np.max(abs(rres),axis=-1)+1e-8*np.max(abs(r),axis=-1)+TINY
    # Fourier tail above 2300 and alias into the low 355 on N=8192 samples.
    tail = 1.41e-13*modulus
    low_alias = 4e-48*modulus
    ordinary = UP*np.sum(1.64*(direct+10*np.max(er,axis=-1)+low_alias+tail)+tail,axis=0)

    amin, amax = g['amin'],g['Amax']
    mid = .5*(amin+amax)
    delta = UP*max(1-amin/mid,amax/mid-1)+TINY
    if delta >= .404:raise ValueError('angular half-range')
    ac = a.c/mid
    for _ in range(5):
        phi += ((r-phi@cosine)*ac)@projector
    # No accuracy of this finite trial is assumed. Its residual and the whole
    # inverse correction below are enclosed for the true continuous a.
    umag = UP*np.sum(abs(phi),axis=-1)+TINY
    y = r-phi@cosine
    ey = UP*(er+2e-12*(umag[:,:,None]+abs(r)))+TINY
    ysup = 1.64*(np.max(abs(y)+ey,axis=-1)+tail)+tail
    bc = (y*ac)@projector
    bg = np.max(abs(bc@cosine),axis=-1)
    br = ((abs(a.c)+a.r)*ey+a.r*abs(y))/mid
    br = UP*(br+1e-8*(np.max(abs(y*ac),axis=-1)[:,:,None]+TINY))+TINY
    alias = 4e-48*26/mid*(modulus+205*umag)*UP+TINY
    mass = np.full(355,.5); mass[0]=1
    bn = UP*(np.sqrt((bc**2)@mass)+np.sqrt((br**2)@weights)+alias)+TINY
    leb = float(UP*((abs(2*cosine.sum(axis=0)-1)+1e-11)@weights))
    if leb>4.86: raise ValueError('sampled Dirichlet norm')
    bi = 1.010*(bg+leb*np.max(br,axis=-1)+alias)*UP+TINY
    rt = np.sqrt(709.)*UP
    back = np.minimum(bi,rt*bn)+delta*np.minimum(4.86*bi,rt*bn)
    back += rt*delta**2/(1-delta)*bn
    return np.stack([ordinary,UP*np.sum(ysup+back,axis=0)+TINY,
                     UP*np.sum(ysup,axis=0)+TINY,UP*np.sum(back,axis=0)+TINY])


def measure(root,cells):
    ge=json.loads(gzip.decompress(member(root/'geo.zip','full-material-coefficient-budgets.json.gz',GEOMETRY)))
    inp=np.load(io.BytesIO(member(root/'two-tests17.zip','smooth.npz',SMOOTH)))
    f=np.load(io.BytesIO(member(root/'negative.zip','negative-gauss-time-budgets.npz',GAUSS)))
    nodes=np.asarray(ge['nodes']);first=int(inp['first'])
    if not np.all(inp['mask']) or not np.array_equal(inp['nodes'],nodes[first:first+len(inp['nodes'])]):
        raise ValueError('incomplete two original signed fields')
    raw=inp['polynomials'][:,0].copy()
    for name,digest in [('meta.json',META),('jets.bin',JETS),('all-clock.ndjson',CLOCK)]:
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:raise ValueError(name)
    scalar=Scalar(root/'meta.json',root/'jets.bin')
    basis=Basis(N)
    idx=np.arange(355)[:,None]*np.arange(HALF)[None,:]%N
    cosine=basis.root.real[idx];sine=basis.root.imag[idx]
    weights=np.full(HALF,2./N);weights[[0,-1]]=1./N
    normalization=np.full(355,2.);normalization[0]=1
    projector=(normalization[:,None]*cosine*weights).T.copy()
    for prop in ('v','dy','dyy','J','JJ'):
        q=getattr(basis,prop)
        setattr(basis,prop,Ball(q.c[...,:HALF].copy(),np.broadcast_to(q.r,q.c.shape)[...,:HALF].copy()))
    af=PhysicalField(scalar,basis)
    clock=[json.loads(s) for s in (root/'all-clock.ndjson').read_text().splitlines()]
    ends=np.asarray([x['r'] for x in clock]);lo=f['left'];hi=f['right']
    if len(lo)!=12877 or f['width_X'][0]!=0 or not np.array_equal(lo[1:],hi[:-1]):
        raise ValueError('different real clock')
    knots=np.unique(np.r_[scalar.times,ends,lo,hi])
    for i in cells:
        if i not in (*range(3031,3040),*range(3076,3085)): raise ValueError('outside the compact patches')
        l,r=nodes[i:i+2];row=ge['rows'][i];g=row['G']
        if g['shell'] or not g['chi'] or g['w']>1.60 or g['iw']>1 or g['u']>.5 or g['K']>.1:
            raise ValueError('outside the analytic coefficient domain')
        q=jet_polynomials(raw[i-first],Ball(r)-Ball(l),cosine,sine)
        splits=np.r_[l,knots[(knots>l)&(knots<r)],r]
        maximum=np.zeros((4,2))
        for l0,r0 in zip(splits,splits[1:]):
            k=int(np.searchsorted(ends,l0,'right'));j=int(np.searchsorted(hi,l0,'right'))
            if not (clock[k]['l']<=l0<r0<=ends[k] and lo[j]<=l0<r0<=hi[j]):
                raise ValueError('radial cover')
            B=real_base(af,clock[k],l0,r0,row)
            price=bound_return(B,(f['upper'][0,j]+1.885e-9)*UP+TINY,q,cosine,projector,weights,g)
            maximum=np.maximum(maximum,price)
        print(json.dumps(dict(cell=i,pieces=len(splits)-1,unweighted=maximum[0].tolist(),
                              weighted=maximum[1].tolist(),trial=maximum[2].tolist(),
                              correction=maximum[3].tolist()),allow_nan=False),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('cells',nargs='*',type=int)
    args=parser.parse_args()
    measure(args.root,args.cells or [*range(3031,3040),*range(3076,3085)])

