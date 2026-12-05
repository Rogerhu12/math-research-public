"""Read a recorded Volterra state and integrate its signed area on the original radius pieces."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss, legint, legval, legvander
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline, CubicSpline
from types import SimpleNamespace
from c9e73f4a_true_volterra import Body, box
from c9e73f4a_native_mixed_donor import basis as material_basis


HASHES = {
    'source': '2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d',
    'shape': '2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b',
    'field': '1c35704d2b1716241e0046c5b410c4f52c3b5e91420737151e6c02bdacad755c',
    'state': 'c9cfd21b7e98c5e3d84849a149c7e5f7bcf892dc4241a3b4bbba5a9fd49012e3',
    'original': '2fba167bca193b91c2fcd15bd702c46176a9bbb7738ae11a408a6681c2bccfa0',
    'ellipse': '3f0bfd8fbb40bfc3e405f6f515c9849d65e6542e2475fecf9f4806f6b1253ae7',
}


def clamped(interior, left=0, right=0):
    knots = np.r_[np.repeat(interior[0], 3), interior, np.repeat(interior[-1], 3)]
    ind = np.eye(len(knots) - 4)
    return BSpline(knots, ind[:, left:ind.shape[1] - right], 3)


def rates(H, B, P, r, rp, rpp, n):
    h = rp / r
    b = (n * P[:, 1:] + h[:, None] * B[:, 1:]) / (n*n - 1)
    shear = -np.pi * (1 + r*rpp - rp*rp) / r**2 * np.sum(b * B[:, 1:], axis=1)
    F = H[:, 0]*P[:, 0] + r*rpp + .5*np.sum(H[:, 1:]*P[:, 1:] - (B[:, 1:]/r[:, None])**2, axis=1)
    return shear, 2*np.pi*h*F


def area(P, B, h, n):
    t = h[:, None]*B[:, 1:]
    return np.pi*(P[:, 0]**2 + .25*np.sum((P[:, 1:]-t)**2/(1+n) + (P[:, 1:]+t)**2/(1-n), axis=1))


def run(args):
    for key, path in [(k, getattr(args, k)) for k in ('source', 'shape', 'field', 'state')] + [(args.arm,args.final)]:
        if hashlib.sha256(path.read_bytes()).hexdigest() != HASHES[key]:
            raise ValueError('unexpected ' + key)
    with np.load(args.final) as f:
        s, r, rpp, spec, k, x = [f[n] for n in ('radial_grid','radius','radial_second','source_field','frequency','metric_and_cap')]
    H, B, P = spec
    # Replay the radial portion of Body without constructing its angular inverse chart.
    # The endpoint radius and perimeter are present in the hashed field state.
    S = s[-1]
    body = SimpleNamespace(r0=r[0],rho=r[-1],S=S,radial_extra=None)
    u = np.linspace(0.,1.,1001)
    with np.load(args.state) as m:
        nr, nm, length = int(m['nr']),int(m['nm']),float(m['guide_L'])
        M = material_basis(u,nr)[0]
        nmodes = M.shape[1]
        hg = m['phase'][nmodes*nm:nmodes*(nm+1)]
        energy = CubicSpline(m['x'],np.log(m['E']),bc_type=((1,0.),(1,0.)))
        angular = CubicSpline(m['x'],np.log(m['G']),bc_type=((1,2*length/body.rho),(1,0.)))
    elapsed = CubicSpline(u,np.exp(energy(u)/2)).antiderivative()
    sv = elapsed(1)-elapsed(u)
    base = np.exp(angular(u)/2)/(1+M@hg)
    if args.arm=='ellipse':
        base += (body.r0-base[-1])*(1-box(sv/S))
    body.spline = CubicSpline(sv[::-1],base[::-1],bc_type=((1,0.),(1,-1.)))
    body.radial = lambda t, order=0: Body.radial(body,t,order)
    cut = np.linspace(.014, S-.014, 13)
    bend = clamped(cut, 3, 3)
    def extra(t, i):
        return (bend(np.clip(t,cut[0],cut[-1]), i) @ (.009*x[:9]))*((t>=cut[0])&(t<=cut[-1]))
    body.radial_extra = extra
    if max(abs(r-body.radial(s)).max(),abs(rpp-body.radial(s,2)).max())>1e-9:
        raise ValueError('radius replay differs')
    n = k[1:]
    rp = body.radial(s,1)
    gap = np.pi/2*np.sum(P[0,1:]**2/(n*n-1))
    w,m = rates(H,B,P,r,rp,rpp,n)
    cw,cm = [cumulative_simpson(a,x=s,initial=0.) for a in (w,m)]
    print(json.dumps(dict(arm=args.arm,source_stations=len(s),gap=gap,W=cw[::41].tolist(),mean=cm[::41].tolist(),
                          balance=gap-cw[-1]-cm[-1]),allow_nan=False))
    normalized = np.unique(np.round(np.r_[np.linspace(0,1,19),np.linspace(0,1,13)],14))
    basis = clamped(normalized)
    def shape(t):
        return np.column_stack((basis(t),t**3*(10-15*t+6*t*t)))
    coeff = np.linalg.lstsq(shape(s/S),H,rcond=1e-13)[0]
    fit = float(abs(shape(s/S)@coeff-H).max())
    if fit>1e-11:
        raise ValueError('field differs from recorded function space')
    edges = np.unique(np.r_[0,S,body.spline.x,S*normalized,cut,.02,.075,S-.055,S-.02,s])
    edges = edges[(edges>=0)&(edges<=S)]
    edges = edges[np.r_[True,np.diff(edges)>2e-14]]
    half = np.diff(edges)/2
    nodes,weights = leggauss(args.order)
    t = ((edges[1:]+edges[:-1])[:,None]/2+half[:,None]*nodes).ravel()
    card = np.linalg.inv(legvander(nodes,args.order-1))
    matrix = legval(nodes,legint(card,axis=0,lbnd=-1.)).T
    def integrate(y):
        trailing = y.shape[1:]
        u = y.reshape(len(half),args.order,-1)
        local = half[:,None,None]*np.einsum('ij,bjk->bik',matrix,u)
        steps = half[:,None]*np.einsum('j,bjk->bk',weights,u)
        ends = np.r_[np.zeros((1,steps.shape[1])),np.cumsum(steps,axis=0)]
        return (local+ends[:-1,None]).reshape((-1,)+trailing),ends.reshape((-1,)+trailing)
    R = body.radial(t)
    v = body.radial(t,1)
    pp = body.radial(t,2)
    h = v/R
    tube = clamped(np.linspace(0,S,13),1,1)(t)
    I,Ie = integrate(tube)
    _,Je = integrate(I/R[:,None]**2)
    _,Ke = integrate(h[:,None]*tube)
    HH = shape(t/S)@coeff
    def codazzi(a):
        bb,be = integrate(-a*k)
        pc,pe = integrate(h[:,None]*a + k*bb/R[:,None]**2)
        return bb,be,P[0]+pc,P[0]+pe
    bb,be,pc,pe = codazzi(HH)
    for corrected in (False, True):
        if corrected:
            corr = np.zeros((tube.shape[1],len(k)))
            for j,q in enumerate(k):
                L = np.array([-q*Ie[-1],Ke[-1]-q*q*Je[-1]])[int(q==0):]
                d = np.array([B[-1,j]-be[-1,j],P[-1,j]-pe[-1,j]])[int(q==0):]
                scale = np.linalg.norm(L,axis=1)
                corr[:,j] = np.linalg.lstsq(L/scale[:,None],d/scale,rcond=1e-13)[0]
            HH += tube@corr
            bb,be,pc,pe = codazzi(HH)
        w,m = rates(HH,bb,pc,R,v,pp,n)
        _,W = integrate(w)
        _,M = integrate(m)
        rv = body.radial(edges,1)
        A = area(pe,be,rv/body.radial(edges),n)
        qix = [np.argmin(abs(edges-i*S/4)) for i in range(5)]
        print(json.dumps(dict(arm=args.arm,order=args.order,panels=len(half),H_fit=fit,reprojected=corrected,
                         B_end_error=float(abs(be[-1]-B[-1]).max()),P_end_error=float(abs(pe[-1]-P[-1]).max()),
                         W=W[qix].tolist(),mean=M[qix].tolist(),Aend=float(A[-1]),
                         max_balance=float(abs(A+np.pi*rv**2-A[0]-W-M).max())),allow_nan=False))


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('arm',choices=['original','ellipse'])
    for name in ('source','shape','field','state','final'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--order',type=int,choices=(6,10,14),default=6)
    run(parser.parse_args())
