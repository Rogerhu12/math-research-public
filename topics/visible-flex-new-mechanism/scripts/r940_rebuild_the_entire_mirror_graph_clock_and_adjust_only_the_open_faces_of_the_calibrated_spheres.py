"""Extend the three true mirror clocks to the whole material sphere and adjust their open complement."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog

import r940_price_and_change_two_global_positive_material_maps_on_the_five_genuine_fixed_middle_disks as clock

HALF = np.pi / 2
EDGES = ((0, 1, 2), (0, 2, 1), (1, 2, 0))


def edge_rates(surface, knots, edge, angles):
    a = np.asarray(angles)
    flat = a.ravel()
    i, j, other = EDGES[edge]
    if edge == 0:
        q = np.column_stack((np.zeros_like(flat), flat))
        jet = clock.jets(surface, knots, q)
        return tuple(v.reshape(a.shape) for v in (
            np.linalg.norm(jet[:, 2], axis=1), np.linalg.norm(jet[:, 1], axis=1) / HALF))
    pole = flat == HALF
    v = np.minimum(flat / HALF, np.nextafter(1., 0.))
    axis = 0. if i == 0 else HALF
    jet = clock.jets(surface, knots, np.column_stack((v, np.full_like(v, axis))))
    tangential = np.linalg.norm(jet[:, 1], axis=1) / HALF
    transverse = np.linalg.norm(jet[:, 2], axis=1) / np.cos(flat)
    if pole.any():
        side = 0 if i == 0 else -1
        endpoint = 5 * (surface[-1, side, -1] - surface[-1, side, -2]) / (knots[-1] - knots[-2])
        tangential[pole] = np.linalg.norm(endpoint[:, 0]) / HALF
        transverse[pole] = np.linalg.norm(endpoint[:, 1]) / HALF
    return tangential.reshape(a.shape), transverse.reshape(a.shape)


def cumulative(surface, knots, edge, a, order):
    t, w = np.polynomial.legendre.leggauss(order)
    step = np.diff(a)
    sites = (a[:-1] + a[1:])[:, None] / 2 + step[:, None] * t / 2
    speed = edge_rates(surface, knots, edge, sites)[0]
    return np.r_[0., np.cumsum(step * (speed @ w) / 2)]


def trace_clock(center, surface, knots, edge, nodes):
    a = np.linspace(0., HALF, nodes + 1)
    with np.errstate(divide='ignore', invalid='ignore'):
        target = cumulative(center, knots, edge, a, 16)
        old = cumulative(surface, knots, edge, a, 16)
        start, transverse0 = edge_rates(center, knots, edge, a)
        original, _ = edge_rates(surface, knots, edge, a)
    # The physical fit is numerical. Pin both endpoints, and record the resulting uniform speed ratio.
    residual = target[-1] / old[-1] - 1
    need = target * (old[-1] / target[-1]) - old
    delta = need / original
    t, w = np.polynomial.legendre.leggauss(5)
    for _ in range(2):
        sample = a[:, None] + delta[:, None] * (1 + t) / 2
        sample = np.clip(sample, 0., HALF)
        now = delta * (edge_rates(surface, knots, edge, sample)[0] @ w) / 2
        speed = edge_rates(surface, knots, edge, np.clip(a + delta, 0., HALF))[0]
        delta -= (now - need) / speed
        delta[[0, -1]] = 0.
    f = np.clip(a + delta, 0., HALF)
    speed, trans = edge_rates(surface, knots, edge, f)
    slope = (start / speed) * (old[-1] / target[-1])
    i, j, other = EDGES[edge]
    logs = np.empty((len(a), 3))
    logs[:-1, i] = np.log1p(-2*np.sin(delta[:-1]/2)**2 - np.tan(a[:-1])*np.sin(delta[:-1]))
    logs[-1, i] = np.log(slope[-1])
    logs[1:, j] = np.log1p(-2*np.sin(delta[1:]/2)**2 + np.sin(delta[1:])/np.tan(a[1:]))
    logs[0, j] = np.log(slope[0])
    logs[:, other] = np.log(transverse0 / trans)
    return a, logs, float(residual)


def make_graph(center, surface, knots, nodes):
    arcs = [trace_clock(center, surface, knots, edge, nodes) for edge in range(3)]
    vertices = [[] for _ in range(3)]
    for (i, j, _), (_, logs, _) in zip(EDGES, arcs):
        vertices[i].append(logs[0])
        vertices[j].append(logs[-1])
    V = np.array([np.mean(values, axis=0) for values in vertices])
    discrepancy = max(np.max(np.abs(values[0] - values[1])) for values in vertices)
    curves = []
    grad = 2 * np.linalg.norm(V, axis=0)
    for (i, j, _), (a, values, _) in zip(EDGES, arcs):
        values = values.copy()
        values[[0, -1]] = V[[i, j]]
        spl = CubicSpline(a, values, bc_type=((1, np.zeros(3)), (1, np.zeros(3))))
        # The polynomial coefficients give uniform bounds on each closed span.
        h = np.diff(a)[:, None]
        c3, c2, c1, c0 = np.abs(spl.c)
        val = np.max(c0 + h * (c1 + h * (c2 + h*c3)), axis=0)
        derivative = np.max(c1 + h * (2*c2 + h*3*c3), axis=0)
        endpoints = np.maximum(np.abs(V[i]), np.abs(V[j]))
        grad += 6 * (val + endpoints) + derivative + np.abs(V[j] - V[i])
        curves.append(spl)
    return V, curves, dict(vertex_log_discrepancy=float(discrepancy),
                            scale_fit_residual=[x[2] for x in arcs],
                            spherical_log_lipschitz=float(np.linalg.norm(grad)))


def extend_graph(q, graph):
    V, curves, _ = graph
    v, a = q.T
    theta = HALF * (1-v)
    c, s = np.cos(a), np.sin(a)
    h, z = np.sin(theta), np.cos(theta)
    n = np.column_stack((h*c, h*s, z))
    dn = np.stack((HALF*np.column_stack((-z*c, -z*s, h)), np.column_stack((-h*s, h*c, np.zeros_like(h)))), axis=2)
    w, dw = n*n, 2*n[:, :, None]*dn
    ell = w @ V
    dell = np.einsum('nij,ik->nkj', dw, V)
    for (i, j, _), spl in zip(EDGES, curves):
        A = w[:, i] + w[:, j]
        dA = dw[:, i] + dw[:, j]
        b = np.arctan2(n[:, j], n[:, i])
        den = np.where(A > 0, A, 1.)
        db = (n[:, i, None]*dn[:, j] - n[:, j, None]*dn[:, i]) / den[:, None]
        cs, sn = np.cos(b), np.sin(b)
        e = spl(b) - cs[:, None]**2 * V[i] - sn[:, None]**2 * V[j]
        ep = spl(b, 1) + (2*cs*sn)[:, None]*(V[i]-V[j])
        ell += A[:, None]**3 * e
        dell += (3*A*A)[:, None, None]*e[:, :, None]*dA[:, None, :] + A[:, None, None]**3*ep[:, :, None]*db[:, None, :]
    factors = np.exp(ell)
    P = n*factors
    dP = factors[:, :, None]*(dn+n[:, :, None]*dell)
    horizontal = np.hypot(P[:, 0], P[:, 1])
    if np.any(horizontal == 0):
        raise ValueError('the centered polar chart uses its two one-sided limits')
    dh = (P[:, 0, None]*dP[:, 0]+P[:, 1, None]*dP[:, 1])/horizontal[:, None]
    material = np.column_stack((1-np.arctan2(horizontal,P[:,2])/HALF, np.arctan2(P[:,1],P[:,0])))
    dv = (horizontal[:,None]*dP[:,2]-P[:,2,None]*dh)/(HALF*np.sum(P*P,axis=1)[:,None])
    da = (P[:,0,None]*dP[:,1]-P[:,1,None]*dP[:,0]) / horizontal[:,None]**2
    return material, np.stack((dv,da),axis=1)


def interior_basis(q, n, m):
    # Only controls with support strictly inside all three mirrors and away from the coordinate pole.
    # A five-knot cubic support fits strictly inside when its centered index ranges from 3 to n-3.
    from scipy.interpolate import BSpline
    def component(x, count, length):
        t = np.arange(-3, count+4)*length/count
        spl = BSpline(t, np.eye(count+3), 3)
        keep = np.arange(3, count-2)+1
        return [sparse.csr_matrix(spl(x, d)[:,keep]) for d in (0,1)]
    radial = component(q[:,0], n, 1.)
    angle = component(q[:,1], m, HALF)
    return [clock.point_rows(radial[i],angle[j]) for i,j in ((0,0),(1,0),(0,1))]


def state(surface, knots, q, material, J, B, coeff, ref):
    z = coeff.reshape(2,-1)
    at = material + 1e-6*np.column_stack([B[0]@c for c in z])
    jac = J.copy()
    for i in range(2):
        for j in range(2):
            jac[:,i,j] += 1e-6*(B[j+1]@z[i])
    jets = clock.jets(surface, knots, at)
    X = jets[:,1:3]
    g = X @ X.transpose(0,2,1)
    final = jac.transpose(0,2,1) @ g @ jac
    e, vec = clock.spectrum(final,*ref)
    dg = []
    for axis in range(2):
        temp = jets[:,[3+axis,4+axis]] @ X.transpose(0,2,1)
        dg.append(temp + temp.transpose(0,2,1))
    return e,vec,np.stack(dg,axis=1),g,jac


def peaks(e):
    return np.array([-e[:,0].min(), e[:,1].max()])


def fit(surface, knots, blocks, control, iteration_limit):
    train, check = blocks[:2]
    def evaluate(group,c):return state(surface,knots,*group[:-1],c,group[-1])
    coeff = np.zeros(2*train[3][0].shape[1])
    old, old_guard = [peaks(evaluate(k,coeff)[0]) for k in (train,check)]
    historical = [set(),set()]
    steps = []
    for iteration in range(iteration_limit):
        e, vec, dg, g, jac = evaluate(train, coeff)
        rows = []
        for j, sign in enumerate((-1,1)):
            historical[j].update(map(int,np.argsort(-sign*e[:,j])[:control['contacts']]))
            rows.extend((i,j,sign) for i in sorted(historical[j]))
        ix,j,sign = np.array(rows).T
        vec = vec[ix,:,j]
        w = (jac[ix] @ vec[:,:,None])[:,:,0]
        gw = (g[ix] @ w[:,:,None])[:,:,0]
        sparse_rows = []
        for k in (0,1):
            linear = np.einsum('ni,nij,nj->n',w,dg[ix,k],w)
            A = sparse.diags(sign*linear)@train[3][0][ix]
            for l in (0,1):
                A += sparse.diags(2*sign*gw[:,k]*vec[:,l])@train[3][1+l][ix]
            sparse_rows.append(A)
        current = peaks(e)
        cscale = np.maximum(current,.05)
        A = sparse.diags(1/cscale[j])@sparse.hstack(sparse_rows)
        A = sparse.hstack((A,-np.ones((len(ix),1))),format='csr')
        bounds=[(max(-control['limit']-x,-control['trust']),min(control['limit']-x,control['trust'])) for x in coeff]
        trial=linprog(np.r_[np.zeros(len(coeff)),1.],A_ub=A,b_ub=-sign*e[ix,j]/cscale[j],
                      bounds=bounds+[(0,None)],method='highs')
        if not trial.success:break
        accepted=False
        for frac in (1.,.5,.25,.125,.0625,.03125):
            c=coeff+frac*trial.x[:-1]
            train_peak=peaks(evaluate(train,c)[0])
            if np.max(train_peak/cscale) >= .99995:continue
            guard_peak=peaks(evaluate(check,c)[0])
            if np.max(guard_peak/np.maximum(old_guard,.05)) >= .99998:continue
            coeff=c;old_guard=guard_peak;accepted=True
            steps.append([float(frac),train_peak.tolist(),guard_peak.tolist()])
            break
        if not accepted:break
    return coeff,old,steps


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=Path(sys.argv[2]),Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    definition=json.loads((root/'actual-fixed-nine-ppm-input.json').read_text())
    model=clock.near.coefficients(root,definition)
    center,knots=clock.near.tabulate(model,2,cfg['physical_panels'])
    sites=[clock.sites(*size,shift) for size,shift in zip(cfg['graph_grids'],(.379,.641,.837))]
    M=cfg['trace_panels']
    uniforms=np.linspace(0.,1.,2*M+2,endpoint=False)[1:]
    edge_points=np.vstack([np.column_stack((np.zeros_like(uniforms),HALF*uniforms)),
                           *(np.column_stack((uniforms,np.full_like(uniforms,side))) for side in (0.,HALF))])
    refs=[clock.freeze(center,knots,q) for q in sites+[edge_points]]
    basis=[interior_basis(q,*cfg['interior_counts']) for q in sites]
    tables=[]
    for pose,scales in enumerate(cfg['active_scales']):
        tab,other=clock.near.tabulate(model,pose,cfg['physical_panels'])
        if not np.array_equal(knots,other):raise ValueError('different radial knot set')
        tab*=np.exp(scales)[None,None,None,:,None]
        graph=make_graph(center,tab,knots,M)
        if graph[2]['spherical_log_lipschitz']>=.03:raise ValueError('the extended spherical material map needs a finer derivative audit')
        mat,jac=extend_graph(edge_points,graph)
        xt=clock.jets(tab,knots,mat)[:,1:3]
        X=np.einsum('nai,nam->nim',jac,xt)
        edge=peaks(clock.spectrum(X@X.transpose(0,2,1),*refs[-1])[0])
        groups=[(q,*extend_graph(q,graph),b,ref) for q,b,ref in zip(sites,basis,refs)]
        coeff,original,steps=fit(tab,knots,groups,cfg,cfg['iterations'])
        def hold(c):
            return peaks(state(tab,knots,*groups[-1][:-1],c,groups[-1][-1])[0]).tolist()
        row=dict(pose=(0,9)[pose],graph=graph[2],edge_ppm=edge.tolist(),pre_fit=original.tolist(),
                 steps=steps,independent_before=hold(np.zeros_like(coeff)),independent_after=hold(coeff),
                 coefficient_maximum=float(np.max(np.abs(coeff))))
        tables.append(row)
        print('THREE WHOLE MIRROR CLOCKS AND THE EIGHT OPEN FACES',json.dumps(row),flush=True)
        np.savez_compressed(out/f'actual-material-graph-and-interior-pose-{pose}.npz',vertices=graph[0],
            edge_cubics=np.stack([spl.c for spl in graph[1]]),arc_knots=graph[1][0].x,interior=coeff,
            report=json.dumps(row))
        (out/'whole-mirror-clock-and-open-face-rates.json').write_text(json.dumps(tables,indent=2)+'\n')
if __name__=='__main__':main()
