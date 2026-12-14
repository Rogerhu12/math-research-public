"""Sample a complete B cap and test an arclength-preserving map to a round hemisphere."""
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline, BPoly
from scipy.integrate import simpson

import coupled as source


def positions(side, grid, angular_count, mats, layers):
    k = source.yk if side else source.xk
    coeffs = (source.V0 if side else source.U0)[0, 0].copy()
    if not side:
        b, c = source.seam
        tail = source.V0[0, 0, -1].copy()
        coeffs[-1, 0] = tail[0]
        coeffs[-1, 1] = b * tail[1]
        coeffs[-1, 2] = c * tail[1] + b*b * tail[2]
    native = BPoly.from_derivatives(k, coeffs)
    maxmode = 210
    raw = np.zeros((2, len(grid), maxmode, 3))
    for degree in (0, 1):
        raw[degree, :, :26] = native(grid, nu=degree)

    for (h, m), f in source.spectral_position(side, 0., mats).items():
        d = f.derivative()
        for i, x in enumerate(grid):
            q = source.q(x)
            raw[0, i, m, h] += float(f(q))
            raw[1, i, m, h] += float(d(q))

    for entry in layers:
        knots, L, val = source.shape(side, *entry)
        knots = [float(x) for x in knots]
        spline = BSpline([knots[0]]*5 + knots + [knots[-1]]*5,
                         np.array(val, dtype=float), 5)
        for degree in [0, 1]:
            field = spline(grid, nu=degree)
            for h in range(3):
                m = 2*np.arange(L)+(h != 2)
                raw[degree, :, :, h][:, m] += field[:, h*L:(h+1)*L]

    m = np.arange(maxmode)
    q = np.linspace(0., np.pi/2, angular_count)
    cos, sin = np.cos(m[:, None]*q), np.sin(m[:, None]*q)
    velocity, angular, position = [], [], []
    for h in range(3):
        table = sin if h == 1 else cos
        deriv = cos if h == 1 else -sin
        velocity.append(raw[1,:,:,h] @ table)
        angular.append(raw[0,:,:,h] @ (m[:,None]*deriv))
        position.append(raw[0,:,:,h] @ table)
    dr,dq,p = map(lambda x: np.stack(x,axis=2), (velocity, angular, position))
    return p, dr, dq


def experiment(nr, nq):
    mats = source.load_inputs()
    layers = source.raw_layers()[0]
    g0 = np.linspace(0., source.xk[-1], nr+1)
    g1 = np.linspace(source.yk[-1], 0., nr+1)
    p, d, a = positions(0, g0, nq, mats, layers)
    P, D, A = positions(1, g1, nq, mats, layers)
    seam_position_error = np.max(np.abs(p[-1]-P[0]))
    assert seam_position_error < 1e-7
    tangent = np.linalg.norm(a[0], axis=1)
    ell = simpson(tangent, dx=np.pi/(2*(nq-1)))
    radius = 2*ell/np.pi

    def ode(dr,dq,length):
        E=np.einsum('ij,ij->i',dr,dr)
        F=np.einsum('ij,ij->i',dr,dq)
        G=np.einsum('ij,ij->i',dq,dq)
        gap=G-(np.cos(length/radius)*tangent)**2
        if gap.min() < -1e-10:
            return None
        sq=E-F*F/np.maximum(gap,1e-16)
        if sq.min() < -1e-9:
            return None
        return np.sqrt(np.maximum(0,sq)).min()

    lengths=[]
    for fraction in [1.,.999,.995,.99,.98,.95,.90,.80]:
        # Scale the sphere radius and its boundary circumference together.
        tangent_actual=tangent.copy()
        radius_actual=radius
        tangent=tangent_actual*fraction
        radius=radius_actual*fraction
        depth=0.
        trace=[]
        for side,(gr,dr,dq) in enumerate([(g0,d,a),(g1,-D,A)]):
            for i in range(len(gr)-1):
                step=abs(gr[i+1]-gr[i])
                slope=ode(dr[i],dq[i],depth)
                if slope is None: break
                mid=depth+step*slope/2
                slope2=ode((dr[i]+dr[i+1])/2,(dq[i]+dq[i+1])/2,mid)
                if slope2 is None:break
                depth+=step*.99999*slope2
                if i%40==0:trace.append([side,i,float(depth)])
                if depth>=fraction*ell:break
            if depth>=fraction*ell or i<len(gr)-2:break
        lengths.append(dict(factor=fraction, depth=depth,target=fraction*ell,
                            side=side,index=i,trace=trace))
        tangent=tangent_actual
        radius=radius_actual
    data=dict(nr=nr,nq=nq,ell=ell,xmax=g0[-1],rmax=g1[0],
              seam=seam_position_error,warp=lengths,
              axes=[float(p[0,0,0]),float(p[0,-1,1])],
              meridians=[float(2*(simpson(np.linalg.norm(d[:,j],axis=1),x=g0)+
                                  simpson(np.linalg.norm(D[:,j],axis=1),x=-g1))) for j in [0,-1]])
    print('HEMISPHERE',json.dumps({**data,'warp':[{k:v for k,v in row.items() if k!='trace'} for row in lengths]}),flush=True)
    return data


if __name__=='__main__':
    Path('disk-map-screen.json').write_text(json.dumps(experiment(560,161),indent=2))
