"""Five smooth radial returns on a sphere. Only the two saddle returns reverse.
Every parameter sample defines two complete physical endpoint maps with identical
registered metric. Reject nongeneric tangencies/overlaps by physical tests.
The finite searches and the endpoint tests do not construct a time continuation.
"""
import json
import math
from itertools import combinations

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.stats import qmc

K0 = .995
DELTA = .018
QL = math.pi / (2 * K0) + DELTA
SIGMA = np.array([1., -1., 1., -1., 1.])


def ramp_primitive(x):
    return 2.5 * x**4 - 3 * x**5 + x**6


def theta(s):
    if s < DELTA:
        return K0 * DELTA * ramp_primitive(s / DELTA)
    if s <= QL - DELTA:
        return K0 * (s - DELTA / 2)
    return math.pi / 2 - theta(QL - s)


def integrated(s, trigonometry):
    return quad(lambda a: trigonometry(theta(a)), 0., s, epsabs=3e-14,
                points=[v for v in (DELTA, QL - DELTA) if 0 < v < s])[0]


V = integrated(QL, math.cos)


def parameters(sample, sign):
    low = 1.001 + (5 - 2 * V - 1.001) * sample[:, :2]
    lo_right = np.column_stack([low[:, 0], low.max(axis=1), low[:, 1]]) + 2 * V
    right = lo_right + (5 - lo_right) * sample[:, 2:5]
    radius = np.column_stack([right[:, 0], low[:, 0], right[:, 1], low[:, 1], right[:, 2]])
    mouth = radius - SIGMA * V
    # True constant-curvature middle of each U can include a vertical straight.
    heights = 2 * V + 5.0 * sample[:, 5:]**1.45
    h = heights * sign
    old = np.column_stack([np.zeros(len(h)), np.cumsum(h, axis=1)])
    new = np.column_stack([np.zeros(len(h)), np.cumsum(h * SIGMA, axis=1)])
    return mouth, h, old, new


def necessary(mouth, old, new):
    # Six horizontal strips; each exists including both endpoints.
    zero = np.zeros(len(mouth))
    a = np.column_stack([zero, mouth])
    b = np.column_stack([mouth, zero])
    lo, hi = np.minimum(a, b), np.maximum(a, b)
    diameter = 2 * np.max(hi, axis=1)
    worst_ball = np.zeros(len(a))
    for i, j in combinations(range(6), 2):
        dz = old[:, i] - old[:, j]
        diameter = np.maximum(diameter, np.hypot(hi[:, i] + hi[:, j], dz))
        gap = np.maximum(0, np.maximum(lo[:, i] - hi[:, j], lo[:, j] - hi[:, i]))
        for z in (old, new):
            dy = abs(z[:, i] - z[:, j])
            worst_ball = np.maximum(worst_ball, np.maximum(0, 1 - np.hypot(gap, dy - 1)))
    # All vertical extreme-radius stations (midpoint of the inserted rail).
    r = mouth + V * SIGMA
    z = (old[:, 1:] + old[:, :-1]) / 2
    for i in range(5):
        for j in range(i, 5):
            diameter = np.maximum(diameter, np.hypot(r[:, i] + r[:, j], z[:, i] - z[:, j]))
        for j in range(6):
            diameter = np.maximum(diameter, np.hypot(r[:, i] + hi[:, j], z[:, i] - old[:, j]))
    impossible_order = np.maximum(0, old[:, -1]) + np.maximum(0, new[:, -1])
    macro_upper = .5 * np.minimum(np.ptp(old - new, axis=1), np.ptp(old + new, axis=1))
    cost = np.maximum.reduce([diameter / 10 - 1, worst_ball,
                              (.3 * diameter - macro_upper) / 3, impossible_order / 10])
    return cost, diameter, worst_ball, macro_upper


def fullprofile(mouth, h, count):
    # Same station list for both signs. Height trajectory remains in the same world gauge.
    s = np.linspace(0, QL, count)
    q = np.array([integrated(l, math.cos) for l in s])
    d = np.array([integrated(l, math.sin) for l in s])
    angle = np.array([theta(l) for l in s])
    cs, sn = np.cos(angle), np.sin(angle)
    out = []
    def add(x, z, tx, tz):
        for point in zip(x, z, np.broadcast_to(tx, np.shape(x)), np.broadcast_to(tz, np.shape(x))):
            if not out or np.linalg.norm(np.array(point[:2]) - out[-1][:2]) > 1e-10:
                out.append(np.array(point))
    rr = 0.
    z = 0.
    for j, (a, hh, sg) in enumerate(zip(mouth, h, SIGMA)):
        sign = np.sign(hh)
        height = abs(hh)
        x = np.linspace(rr, a, count)
        add(x, np.full(len(x), z), sg, 0.)
        add(a + sg*q, z + sign*d, sg*cs, sign*sn)
        rod = np.linspace(V, height - V, count)
        add(np.full(len(rod), a + sg*V), z + sign*rod, 0., sign)
        add(a + sg*q[::-1], z + sign*(height - d[::-1]), -sg*cs[::-1], sign*sn[::-1])
        z += hh
        rr = a
    x = np.linspace(rr, 0., count)
    add(x, np.full(len(x), z), -1., 0.)
    return np.array(out)


def physical(P):
    # Analytical azimuth exhaustion for both directions of every source normal.
    r, z, tx, tz = P.T
    d2max = np.max((r[:,None]+r)**2 + (z[:,None]-z)**2)
    best = math.inf
    witness = None
    for sign in (-1, 1):
        dx = sign*r[None,:] - r[:,None]
        dz = z[None,:] - z[:,None]
        dd = dx*dx + dz*dz
        proj = abs(-tz[:,None]*dx + tx[:,None]*dz)
        ratio = np.divide(dd, 2*proj, out=np.full_like(dd,np.inf), where=(proj>2e-12)&(dd>1e-12))
        k=np.unravel_index(np.argmin(ratio), ratio.shape)
        if ratio[k] < best:
            best=float(ratio[k])
            witness=[sign,*map(int,k)]
    # Check all non-neighbor cross intersections of segments: signed area orientation.
    a=P[:-1,:2]; b=P[1:,:2]; v=b-a
    def det(u,v): return u[...,0]*v[...,1]-u[...,1]*v[...,0]
    c=a[None,:,:]-a[:,None,:]
    d=b[None,:,:]-a[:,None,:]
    cross=(det(v[:,None,:],c)*det(v[:,None,:],d) < -1e-15)
    actual_cross=int(np.count_nonzero(np.triu(cross & cross.T,2)))
    return float(np.sqrt(d2max)), best, witness, actual_cross


def mark_price(z0,z1):
    # The two possible signs of the axial rigid motion give the exact RMS cost.
    # Six horizontal stations suffice to witness both signs.
    y=np.stack([z1-z0,z1+z0])
    def constraints(v):
        w=v[:-1]; return (y*y)@w-(y@w)**2-v[-1]
    n=len(z0)
    sol=minimize(lambda v:-v[-1],np.r_[np.full(n,1/n),0.],method='SLSQP',
                 constraints=[{'type':'eq','fun':lambda v:v[:-1].sum()-1},
                              {'type':'ineq','fun':constraints}],
                 bounds=[(0,1)]*n+[(0,None)],options={'maxiter':120,'ftol':1e-12})
    w=np.maximum(sol.x[:-1],0); w/=w.sum()
    return float(np.sqrt(max(0,min((y*y)@w-(y@w)**2)))),w.tolist()


def main():
    # Top pole normal +ez, so it must lie above the bottom pole at both ends.
    # Up to mirror, three distributions of fixed right-hand bend signs and
    # two opposing assignments to the left waists exhaust the five-turn pattern.
    signs=[]
    for pos in (0,2,4):
        for left in (-1,1):
            sign=-np.ones(5)
            sign[pos]=1; sign[1]=left; sign[3]=-left
            signs.append(sign)
    points=qmc.Sobol(10,scramble=True,seed=271828).random_base2(16)
    survivors=[]; bestfirst=[]; totals=[0,0,0,0]
    for sign in signs:
        mouth,h,z0,z1=parameters(points,sign)
        cost,D,ball,mu=necessary(mouth,z0,z1)
        poles=(z0[:,-1]<0)&(z1[:,-1]<0)
        totals[0]+=len(D); totals[1]+=int(np.sum(poles&(D<=10)))
        totals[2]+=int(np.sum(poles&(D<=10)&(mu>=.3*D)))
        totals[3]+=int(np.sum(poles&(D<=10)&(mu>=.3*D)&(ball<1e-10)))
        for i in np.argsort(cost)[:16]:
            bestfirst.append([float(cost[i]),mouth[i].tolist(),h[i].tolist()])
    measures=[]
    for _,mouth,hs in bestfirst:
        mouth=np.array(mouth); hs=np.array(hs)
        P0=fullprofile(mouth,hs,6); P1=fullprofile(mouth,hs*SIGMA,6)
        D0,R0,_,cross0=physical(P0); D1,R1,_,cross1=physical(P1)
        z0=np.r_[0,np.cumsum(hs)]; z1=np.r_[0,np.cumsum(hs*SIGMA)]
        mu,weight=mark_price(z0,z1)
        score=max(1-10*min(R0,R1)/D0,1-mu/(.3*D0),float(bool(cross0+cross1)))
        measures.append((score,mouth.tolist(),hs.tolist(),mu,weight))
    best=sorted(measures,key=lambda a:a[0])[:8]
    summary={'candidates_and_survival_counts':totals,'quarter_run_rise':V,'best':[]}
    save={}
    for idx,(score,mouth,h,mu,w) in enumerate(best):
        m=np.array(mouth); h=np.array(h)
        P0=fullprofile(m,h,22); P1=fullprofile(m,h*SIGMA,22)
        assert P0.shape==P1.shape
        assert np.max(abs(P0[:,0]-P1[:,0]))<2e-10
        metric_error=max(float(np.max(abs(np.sum(P[:,2:]**2,axis=1)-1))) for P in (P0,P1))
        summary['best'].append(dict(mouth=mouth,signed_rise=h.tolist(),
            fixed_metric_roundoff=metric_error,RMS=mu,weights=w,
            initial=physical(P0),terminal=physical(P1),coarse_score=score))
        save[f'old_{idx}']=P0;save[f'new_{idx}']=P1
    print(json.dumps(summary,indent=2))
    np.savez_compressed('actual-opposite-saddle-waist-meridians.npz',**save)
    with open('actual-opposite-saddle-waist-summary.json','w') as f: json.dump(summary,f,indent=2)


if __name__=='__main__': main()
