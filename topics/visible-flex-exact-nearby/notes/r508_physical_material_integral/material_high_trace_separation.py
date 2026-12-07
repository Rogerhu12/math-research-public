"""Separate the nine arrived heights from the full first sixteen material harmonics."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, ballstack, dot_matrix
from complete_material_turning_traces import rows


def physical_matrix():
    a = Fraction(43,100)
    c = [Fraction(1)] + [Fraction(0)]*15
    table = []
    for k in range(269):
        table.append([float(t) for t in c])
        following = [-a*c[0]]
        for i in range(1,16):
            following.append(a*following[-1]+c[i-1]-a*c[i])
        c = following
    x=np.array(table)
    radius=np.maximum(np.nextafter(x,np.inf)-x,x-np.nextafter(x,-np.inf))
    normal=Ball(np.r_[1.,np.ones(15)/np.sqrt(2)],2e-16)
    return Ball(x,radius)*normal


def lower_singular(H):
    eig,V=np.linalg.eigh(H.c)
    A=Ball(V);T=Ball(V.T)
    P=dot_matrix(T,dot_matrix(H,A))
    identity=dot_matrix(T,A)-Ball(np.eye(len(V)))
    err=float(np.max(Ball(identity.mag()).sum(axis=1).mag()))
    indices=np.diag_indices(len(V))
    diagonal=P.at(indices)
    off=P.mag().copy();off[indices]=0.
    bound=diagonal-Ball(off).sum(axis=1)
    lower=float(np.min(bound.hull()[0]))
    if lower<=0 or err>=1:raise ValueError('spectral separation not proved')
    return float(np.nextafter((Ball(lower)/(1+Ball(err))).sqrt().hull()[0],-np.inf))


def measure(directory, coordinates=None):
    matrix=physical_matrix()
    gtable=json.loads((Path(__file__).resolve().parent.parent/
        '2026-12-07-e68bc6c3-R558-fourteen-mode-physical-compression.json').read_text())['gram']
    out=[]
    for s in range(2):
        root=Ball([4.671418214845624,6.230920331077978][s],3e-15)
        source=1-s
        hs=ballstack([v.at(0) for v in rows(directory/f'old-{source}.npz',directory/f'new-{source}.npz',root)])
        c=dot_matrix(hs,matrix)
        # |d_a y|<=2/(1-a^2) on the real material circle; the encoded a and 43/100 differ by <2^-54.
        diff=Ball(hs.mag()*np.arange(269)).sum(axis=1)*2.46*2**-54
        c+=Ball(0.,np.broadcast_to(diff.mag()[:,None],c.c.shape))
        if coordinates is not None:
            scale=10**12
            below,above=c.hull()
            lower=np.floor(np.nextafter(below*scale,-np.inf)).astype(np.int64)
            upper=np.ceil(np.nextafter(above*scale,np.inf)).astype(np.int64)
            if max(np.max(abs(lower)),np.max(abs(upper)))>2**50:raise ValueError('coordinate scale')
            center=lower+(upper-lower)//2
            radius=int(np.max(np.maximum(center-lower,upper-center)))
            d=dict(arrival=s,scale=scale,center=center.tolist(),radius=radius)
            (coordinates/f'arrived-height-low-{s}.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
            out.append(dict(arrival=s,coordinateRadius=radius));continue
        G=np.zeros((17,17));g=gtable[s]
        if g['arrival']!=s or g['scale']!=10**10:raise ValueError('signed Gram input identity')
        ix=np.triu_indices(17);G[ix]=g['upperTriangle'];G[(ix[1],ix[0])]=g['upperTriangle']
        G=Ball(G)/Ball(float(g['scale']))+Ball(0.,np.nextafter(g['radiusPico']*1e-12,np.inf))
        high=G-dot_matrix(c,Ball(c.c.T,np.broadcast_to(c.r,c.c.shape).T))
        bounds={}
        for start in (16,20):
            k=np.arange(start-8,17)
            bounds[start]=lower_singular(high.at(np.ix_(k,k)))
        out.append(dict(arrival=s,lower=bounds,largestCoordinateError=float(np.max(np.broadcast_to(c.r,c.c.shape)))))
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path)
    p.add_argument('--coordinates',type=Path);args=p.parse_args()
    print(json.dumps(measure(args.directory,args.coordinates),separators=(',',':')))
