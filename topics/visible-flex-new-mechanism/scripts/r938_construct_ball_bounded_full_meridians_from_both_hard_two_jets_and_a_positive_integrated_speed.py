"""Ball-valued clamped Bezier meridians with one positive, integrable radial speed."""

from fractions import Fraction
from math import comb

import numpy as np
from scipy.interpolate import BSpline


def bernstein(degree, t):
    t = np.asarray(t)[..., None]
    k = np.arange(degree + 1)
    return np.array([comb(degree, j) for j in k]) * t**k * (1 - t)**(degree - k)


def dot(a, b):
    return np.sum(a * b, axis=-1)


def unit(a):
    return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-13)


def fit_ring(u, samples, query, degree):
    k = np.arange(1, degree + 1)
    def matrix(v):
        phase = np.outer(v, k)
        return np.column_stack((np.ones(len(v)), np.cos(phase), np.sin(phase)))
    coeff, _, rank, _ = np.linalg.lstsq(matrix(u), samples, rcond=1e-11)
    if rank != 2 * degree + 1:
        raise ValueError('The hard angular layout does not resolve the chosen frequencies')
    return matrix(query) @ coeff


def inside(x, center, radius):
    d = x - center
    return center + d * np.minimum(1., (radius - 2e-5) /
                                   np.maximum(np.linalg.norm(d, axis=-1, keepdims=True), 1e-14))


def make_controls(W, u, length, reference_length, center, radius, opts, recipe):
    """One control net, constructed once from the archived material layout."""
    count = opts['angular_controls']
    phi = 2 * np.pi * np.arange(count) / count
    degree = min(opts['rim_modes'], (len(u) - 1) // 2)
    def read(slot, j):
        return fit_ring(u, W[slot, j], phi, degree)
    first, last = read(0, 0), read(0, -1)
    t0, t1 = read(1, 0) * length, read(1, -1) * length
    a0, a1 = read(3, 0) * length**2, read(3, -1) * length**2
    base = np.linspace(0., 1., 9)[None, :, None]
    net = first[:, None] * (1-base) + last[:, None] * base
    net[:, 1] = first + t0 / 8
    net[:, 2] = first + t0 / 4 + a0 / 56
    net[:, 7] = last - t1 / 8
    net[:, 6] = last - t1 / 4 + a1 / 56
    net = inside(net, center, radius)
    chord = unit(last-first)
    mid = (first+last)/2
    radial = np.column_stack((mid[:, 0]-center[0], mid[:, 1]-center[1], np.zeros(count)))
    options = [read(0, W.shape[1]//2)-mid, unit(t0)-unit(t1), radial]
    guide = options[recipe['guide']] + recipe['tangent_mix'] * (unit(t0)-unit(t1))
    guide -= dot(guide, chord)[:, None] * chord
    guide = unit(guide)
    offset = net[:, 3:6]-center
    projection = dot(offset, guide[:, None])
    room = radius - 4e-5
    step = -projection + np.sqrt(np.maximum(0., projection**2 + room**2-dot(offset,offset)))
    slope = np.zeros_like(net)
    slope[:, 3:6] = np.array([.74, 1., .74])[None, :, None] * np.maximum(step, 0.)[..., None] * guide[:, None]
    # Each raw bow coefficient is in [0,1]. The final exact node check also
    # covers guide regularization, Fourier reconstruction and roundoff.
    z, w = np.polynomial.legendre.leggauss(24)
    basis = bernstein(7, (z + 1)/2)
    speed0 = 8*np.einsum('pk,ukd->upd', basis, np.diff(net, axis=1))
    speed1 = 8*np.einsum('pk,ukd->upd', basis, np.diff(slope, axis=1))
    def length_derivative(v):
        speed = speed0+v[:, None, None]*speed1
        norm = np.maximum(1e-14, np.linalg.norm(speed, axis=-1))
        return norm @ (w/2), (dot(speed, speed1)/norm) @ (w/2)
    low = np.zeros(count)
    high = np.ones(count)
    for _ in range(32):
        q = (low+high)/2
        _, der = length_derivative(q)
        low, high = np.where(der <= 0, q, low), np.where(der > 0, q, high)
    minimum = (low+high)/2
    lmin = length_derivative(minimum)[0]
    lmax = length_derivative(np.ones(count))[0]
    desired = reference_length * recipe['length_factor']
    low, high = minimum.copy(), np.ones(count)
    for _ in range(35):
        q = (low+high)/2
        ell = length_derivative(q)[0]
        low, high = np.where(ell < desired, q, low), np.where(ell >= desired, q, high)
    root = (low+high)/2
    for _ in range(opts['root_filter_steps']):
        root = (np.roll(root, -1)+2*root+np.roll(root, 1))/4
    net = inside(net + root[:, None, None]*slope, center, radius)
    allowed = Fraction(float(radius))**2
    for x in net.reshape(-1,3):
        if sum((Fraction(float(q))-Fraction(float(c)))**2 for q,c in zip(x,center))>allowed:
            raise ValueError('A Cartesian control is outside the common ball')
    return net, dict(feasible_root_nodes=int(np.sum((desired >= lmin)&(desired <= lmax))),
                     nodes=count, reference=desired, lowest_length_range=[float(lmin.min()),float(lmin.max())],
                     highest_length_range=[float(lmax.min()),float(lmax.max())],
                     root_range=[float(root.min()),float(root.max())], controls_checked=int(net.shape[0]*net.shape[1]))


class Field:
    def __init__(self, net, clocks, floor):
        self.net = net
        self.floor = floor
        self.angular = BSpline.basis_element(np.arange(7.), extrapolate=False)
        nodes = np.linspace(0., 1., clocks+1)
        knots = np.r_[[0.]*4, nodes[1:-1], [1.]*4]
        n = len(knots)-4
        self.speed = BSpline(knots, np.eye(n), 3)
        self.primitive = self.speed.antiderivative()
        self.origin = self.primitive(0.)
        self.mass = self.primitive(1.)-self.origin
        self.greville = np.array([np.mean(knots[i+1:i+4]) for i in range(n)])
        self.speed_table = 8*bernstein(7, self.greville)

    def controls(self, u):
        width = len(self.net)/(2*np.pi)
        phase = u*width
        base = np.floor(phase).astype(int)
        cells = base[:,None]+np.arange(-2, 4)
        t = phase[:,None]-cells+3
        blocks = self.net[cells % len(self.net)]
        return [np.einsum('nk,nkpd->npd', self.angular(t,nu=i)*width**i, blocks)
                for i in (0,1,2)]

    def jets(self, s, u, length):
        form = np.shape(s)
        x=np.clip(np.ravel(s)/length,0.,1.)
        angles, inv = np.unique(np.ravel(u), return_inverse=True)
        ctrl=self.controls(angles)
        speeds=[np.einsum('tk,ukd->utd',self.speed_table,np.diff(b,axis=1)) for b in ctrl]
        f=np.sqrt(dot(speeds[0],speeds[0])+self.floor**2)
        fu=dot(speeds[0],speeds[1])/f
        fuu=(dot(speeds[1],speeds[1])+dot(speeds[0],speeds[2])-fu**2)/f
        total=[a@self.mass for a in (f,fu,fuu)]
        result=[]
        for start in range(0,len(x),768):
            end=min(len(x),start+768)
            xv=x[start:end];j=inv[start:end]
            v,v1,v2=f[j],fu[j],fuu[j]
            l,lu,luu=[t[j] for t in total]
            lo=np.zeros_like(xv);hi=np.ones_like(xv)
            for _ in range(45):
                t=(lo+hi)/2
                lhs=np.sum((self.primitive(t)-self.origin)*v,axis=1)
                lo,hi=np.where(lhs<xv*l,t,lo),np.where(lhs>=xv*l,t,hi)
            t=np.where(xv<=0,0.,np.where(xv>=1,1.,(lo+hi)/2))
            I=self.primitive(t)-self.origin
            B=self.speed(t)
            rate=np.sum(B*v,axis=1)
            rate_t=np.sum(self.speed(t,nu=1)*v,axis=1)
            rate_u=np.sum(B*v1,axis=1)
            tx=l/rate;tu=(xv*lu-np.sum(I*v1,axis=1))/rate
            txx=-rate_t*tx**2/rate
            txu=(lu-tx*(rate_u+rate_t*tu))/rate
            tuu=(xv*luu-np.sum(I*v2,axis=1)-2*rate_u*tu-rate_t*tu**2)/rate
            def field(nt,nu):
                c=np.diff(ctrl[nu][j],n=nt,axis=1) if nt else ctrl[nu][j]
                return (1,8,56)[nt]*np.einsum('nk,nkd->nd',bernstein(8-nt,t),c)
            p,pt,pu=field(0,0),field(1,0),field(0,1)
            ptt,ptu,puu=field(2,0),field(1,1),field(0,2)
            tx,tu,txx,txu,tuu=[y[:,None] for y in (tx,tu,txx,txu,tuu)]
            result.append(np.stack((p,pt*tx/length,pu+pt*tu,
                         (ptt*tx**2+pt*txx)/length**2,
                         ((ptt*tu+ptu)*tx+pt*txu)/length,
                         puu+2*ptu*tu+ptt*tu**2+pt*tuu)))
        return np.concatenate(result,axis=1).reshape((6,)+form+(3,))


def blend(W, Y, s, length, recipe):
    x=s/length
    edge=recipe['lock'];width=recipe['transition']
    def smooth(v, sign):
        y=np.clip(v,0.,1.)
        return (y**3*(10+y*(-15+6*y)),sign*30*y**2*(1-y)**2/(length*width),
                60*y*(1-y)*(1-2*y)/(length*width)**2)
    a,ap,app=smooth((x-edge)/width,1)
    b,bp,bpp=smooth((1-edge-x)/width,-1)
    m,mp,mpp=[(recipe['amplitude']*v)[...,None] for v in
              (a*b,ap*b+a*bp,app*b+2*ap*bp+a*bpp)]
    D=Y-W
    T=W+m[None]*D
    T[1]+=mp*D[0];T[3]+=2*mp*D[1]+mpp*D[0];T[4]+=mp*D[2]
    return T
