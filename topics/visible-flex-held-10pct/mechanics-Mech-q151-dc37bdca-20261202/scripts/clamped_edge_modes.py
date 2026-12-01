"""Compact C1 clamp-edge functions added to the existing smooth Cartesian space."""
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
import q151_ritz as ritz
from q151_ritz import DC, D, L
from ritz_reduced import ReducedGrid


def edge_knots(n):
    return np.linspace(0., .30, n+1)


def knot_sequence(edges):
    return np.r_[[edges[0]]*3, edges, [edges[-1]]*3]


def enrich(basis,g,edges):
    # Drop two left endpoint functions (value and slope prescribed), and
    # three right endpoint functions (compact C2 join to the global space).
    ts=knot_sequence(edges)
    n=len(ts)-4
    cardinal=BSpline(ts,np.eye(n),3,extrapolate=False)
    t=(g.d-.1*D)/D
    valid=(t>=0)&(t<=edges[-1])
    clipped=np.clip(t,0.,edges[-1])
    radial=[cardinal(clipped,nu=j)[:,2:-3] for j in range(3)]
    d=g.dq/D
    radial=[radial[0],radial[1]*d[:,None],radial[2]*d[:,None]**2+radial[1]*(g.dqq/D)[:,None]]
    for j,prof in enumerate(radial):
        prof[~valid]=0.
        pair=np.stack((prof,prof*g.side[:,None]),axis=-1).reshape(len(t),-1)
        added=np.broadcast_to(pair[:,None,:],(len(t),len(basis.m),pair.shape[1]))
        basis.B[j]=np.concatenate((basis.B[j],added),axis=2)
    basis.shape=(basis.shape[0],basis.B[0].shape[2],3)
    basis.size=int(np.prod(basis.shape))
    return basis


def shell_for(cache,level,full=False,natural='revolution',quadrant=True):
    k,m,nr,nt,nedge=level
    edges=edge_knots(nedge)
    run=cache/f'edge-grid-{nedge}'
    run.mkdir(exist_ok=True)
    for folder in ('15391484434','15391678210','joined'):
        link=run/folder
        if not link.exists():link.symlink_to((cache/folder).resolve(),target_is_directory=True)
    # Use original four-point Gauss rule on every local spline element,
    # in addition to the global shell elements and original clamp endpoints.
    old=ritz.partitions
    def partitions(a,b,n,extra):
        knots=DC+L-.1*D-D*edges if b==L else []
        return old(a,b,n,list(extra)+list(knots))
    ritz.partitions=partitions
    try:
        g=ritz.Grid(run,nr,nt,.05) if full else ReducedGrid.from_cache(run,nr,nt,.05,2,quadrant=quadrant)
    finally:
        ritz.partitions=old
    s=ritz.Ritz(g,k,m,'both',natural,cache)
    enrich(s.basis,g,edges)
    s.size=2+s.basis.size
    s.xrest=np.zeros(s.size)
    if natural=='revolution':s.xrest[1]=-1
    return s


def transfer(path,s,k,edges):
    with np.load(path) as data:
        prior=data['coeff']
        kg=int(data['globalK']) if 'globalK' in data else prior.shape[1]
        old_edges=data['edgeKnotsD'] if 'edgeKnotsD' in data else None
        x=np.zeros(s.size)
        x[:2]=data['x'][:2]
    coeff=x[2:].reshape(s.basis.shape)
    nh=prior.shape[0]
    coeff[:nh,:kg]=prior[:,:kg]
    if old_edges is not None:
        nold=len(old_edges)+2
        vals=np.zeros((nold,nh,2,3))
        vals[2:-3]=prior[:,kg:].reshape(nh,nold-5,2,3).transpose(1,0,2,3)
        spl=BSpline(knot_sequence(old_edges),vals,3)
        for v in edges:
            if np.min(np.abs(old_edges-v))>1.e-12:spl=spl.insert_knot(v)
        if np.max(np.abs(spl.t-knot_sequence(edges)))>1.e-12:raise ValueError('Non-nested local knots')
        new=spl.c[2:-3].transpose(1,0,2,3).reshape(nh,-1,3)
        coeff[:nh,k:]=new
    return x
