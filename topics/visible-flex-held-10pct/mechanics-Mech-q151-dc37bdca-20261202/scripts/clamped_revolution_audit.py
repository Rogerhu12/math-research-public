"""Independent two-hemisphere reintegration of a clamped natural-B equilibrium."""
from types import SimpleNamespace
import numpy as np
from q151_ritz import Basis, DC, D, E, HALF, L, NU, R, T, c2_mask, forms, mul_jets


def _quadrature(breaks, audit, order):
    breaks = np.unique(breaks)
    z, w = np.polynomial.legendre.leggauss(order)
    half = np.diff(breaks) / 2
    g = ((breaks[:-1] + half)[:, None] + half[:, None]*z).ravel()
    q = np.unique(np.r_[g, audit])
    weights = np.zeros_like(q)
    np.add.at(weights, np.searchsorted(q, g), (half[:, None]*w).ravel())
    return q, weights


def audit(geom, state, nt=256, order=4, face_callback=None):
    with np.load(state) as saved:
        x = saved['x']
        K = int(saved['globalK']) if 'globalK' in saved else saved['coeff'].shape[1]
        edges = saved['edgeKnotsD'] if 'edgeKnotsD' in saved else None
        M = (saved['coeff'].shape[0]-1)//2
    u = np.arange(nt)*2*np.pi/nt
    width = .05*D
    lo, hi = DC+L-.1*D-width, DC+L-.1*D
    native = np.asarray(geom.data['knots']).ravel()
    breaks = np.unique(np.r_[native, lo, hi, 0., L])
    collar = np.linspace(lo, hi, 321)
    if edges is not None:
        local_knots = hi-D*edges
        breaks = np.unique(np.r_[breaks,local_knots])
        # Distinct one-sided curvature traces beside the clamped patch.
        collar = np.unique(np.r_[collar,hi+np.array([-1e-8,-1e-10,1e-10,1e-8])*D,local_knots])
    shoulder = _quadrature(breaks, np.r_[breaks, (breaks[1:]+breaks[:-1])/2, collar], order)
    # The entire cap is clamped. Place explicit intervals at both original
    # microscopic flattening radii; q=0 is a removable polar singularity.
    capbreaks = np.unique(np.r_[0., 1e-9, 1e-5, np.linspace(0, R, 97)])
    cap = _quadrature(capbreaks, capbreaks[1:], order)
    energy = np.zeros(2)
    hits = {}
    edge_faces = {}
    area_min = np.inf
    scale = 150/geom.height
    for side in (1, -1):
        for chart, (nodes, weights) in [('shoulder', shoulder), ('cap', cap)]:
            for start in range(0, len(nodes), 64):
                q = nodes[start:start+64]
                qw = weights[start:start+64]
                y0 = np.array(geom.jets(chart, q, u, side=side))*scale
                yb = np.array(geom.jets(chart, q, u, side=side, reference='revolution'))*scale
                if chart == 'cap':
                    if not DC < .1*D:
                        raise ValueError('Cap would need displacement basis')
                    y = y0
                else:
                    d = DC+L-q
                    fac = side*np.pi/(2*HALF)
                    zeros = np.zeros_like(q)
                    mask = c2_mask(d, -np.ones_like(q), zeros, width)
                    g = SimpleNamespace(q=q, u=u, polar=np.pi/2+fac*(d-HALF),
                                        polq=np.full_like(q, -fac), polqq=zeros)
                    basis = Basis(g, mask, K, M)
                    if edges is not None:
                        from clamped_edge_modes import enrich
                        g.d,g.dq,g.dqq,g.side=d,-np.ones_like(q),zeros,np.full_like(q,side)
                        enrich(basis,g,edges)
                    ph = y0 if x[0] == 0. else np.array(geom.jets(chart,q,u,x[0],side=side))*scale
                    y = y0+mul_jets(ph-y0, mask)+x[1]*mul_jets(ph-yb, mask)+basis.apply(x[2:])
                ac, bc, _, jc = forms(y)
                a0, b0, _, jac = forms(yb)
                if np.min(jac) <= 0:
                    raise ValueError('Singular natural chart at a quadrature node')
                area_min = min(area_min, float(np.min(jc/jac)))
                inv = 1/jac**2
                ai = (a0[2]*inv, -a0[1]*inv, a0[0]*inv)
                eps = np.array([(v-w)/2 for v,w in zip(ac,a0)])
                db = np.array([v-w for v,w in zip(bc,b0)])
                dA = jac*(2*np.pi/nt)*qw[:,None]
                for i,(v,C) in enumerate([(eps,E*T/(2*(1-NU**2))), (db,E*T**3/(24*(1-NU**2)))]):
                    aa, ab, bb = v
                    tr = ai[0]*aa+2*ai[1]*ab+ai[2]*bb
                    energy[i] += np.sum(dA*C*(tr*tr-2*(1-NU)*inv*(aa*bb-ab*ab)))
                # On the shoulder cross(X_q,X_u) points inward for the top,
                # on the cap (q increases outward) it points outward there.
                sign_ext = side if chart == 'shoulder' else -side
                for face, h in [('exterior', sign_ext*T/2), ('interior', -sign_ext*T/2)]:
                    aa, ab, bb = eps+h*db
                    t = (ai[0]*aa+2*ai[1]*ab+ai[2]*bb)/2
                    disc = np.sqrt(np.maximum(0., t*t-inv*(aa*bb-ab*ab)))
                    l, r = t-disc, t+disc
                    s1 = E*(l+NU*r)/(1-NU**2)
                    s2 = E*(r+NU*l)/(1-NU**2)
                    vm = np.sqrt(np.maximum(0.,s1*s1+s2*s2-s1*s2))
                    if face_callback is not None:
                        face_callback(chart, side, face, q, u, l, r, vm)
                    if edges is not None and chart=='shoulder':
                        for key,delta in [('freeTrace',-1e-10*D),('fixedTrace',1e-10*D)]:
                            ids=np.flatnonzero(np.abs(q-(hi+delta))<1e-13)
                            for iq in ids:
                                edge_faces[f'{side}/{face}/{key}']=dict(minStrain=float(l[iq].min()),
                                           maxStrain=float(r[iq].max()),vmMPa=float(vm[iq].max()),q=float(q[iq]))
                    for key, arr, large in [('minStrain',l,False),('maxStrain',r,True),('vmMPa',vm,True)]:
                        ir,iu = np.unravel_index(np.argmax(arr) if large else np.argmin(arr),arr.shape)
                        val = float(arr[ir,iu])
                        if key not in hits or (val > hits[key]['value'] if large else val < hits[key]['value']):
                            hits[key] = dict(value=val, face=face, chart=chart, side=side,
                                             q=float(q[ir]), materialAngleDeg=float(u[iu]*180/np.pi))
    result = dict(UmNmm=float(energy[0]), UbNmm=float(energy[1]), UNmm=float(sum(energy)),
                hotspots=hits, minAreaRatio=area_min, angles=nt, gaussOrder=order,
                shoulderSpans=len(breaks)-1, shoulderRings=len(shoulder[0]), capRings=len(cap[0]),
                capFullyHeld=True)
    if edges is not None:
        result['oneSidedClampTraces']=edge_faces
    return result
