"""Analytic initial ten-wave torus and the complete three-stage comparison movie.

The returned frames are periodic orthonormal frames. Only the initial
ten-wave frame and the unmixed circular phases use the parallel-frame identity.
All arrays of derivatives describe the same defining real position. The
floating inverse of planar arclength is a bracketed evaluation of that definition.
"""
import math
import numpy as np

EPS = 1 / 200
RHO = 2 / 5
SHORT = 73 / 100
N = 1024
TAU = 2 * np.pi
# The ratios give stable values for the exact factorial/binomial coefficients.
CM = math.prod((2*j-1)/(2*j) for j in range(1, N+1))
K = 1 / ((2*N+1)*CM)
RSTAR = (SHORT-K)/(1-K)
J = np.arange(1, N+1, dtype=float)
RAT = np.cumprod((N-J+1)/(N+J))


def smooth(x):
    z = np.clip(x, 0., 1.)
    return z**3*(10+z*(-15+6*z))


def clocks(t):
    return smooth(4*t), np.pi/2*smooth(4*t-1), np.pi/2*smooth(2*t-1)


def normal_angle(q, a):
    if a == 0:
        return q.copy()
    scale = a*(1-RSTAR)
    lo = np.zeros_like(q)
    hi = np.full_like(q, TAU)
    th = q.copy()
    for _ in range(64):
        residual = th+scale*(np.sin(2*th[:, None]*J)@(RAT/J))-q
        rad = 1-scale+scale*(np.cos(th)**(2*N)/CM)
        lo = np.where(residual < 0, th, lo)
        hi = np.where(residual > 0, th, hi)
        step = th-residual/rad
        step = np.where((lo < step) & (step < hi), step, (lo+hi)/2)
        th = np.where(residual == 0., th, step)
    # The exact identities at the four reflection stations remove endpoint drift.
    for ref in np.arange(4)*np.pi/2:
        th = np.where(q == ref, ref, th)
    return th


def trig_vector(x, y, z):
    return np.stack(np.broadcast_arrays(x, y, z), axis=-1)


def jet_product(c, v):
    return (c[0][:, None]*v[0],
            c[1][:, None]*v[0]+c[0][:, None]*v[1],
            c[2][:, None]*v[0]+2*c[1][:, None]*v[1]+c[0][:, None]*v[2])


def sine_cosine(p, d, dd):
    cp, sp = np.cos(p), np.sin(p)
    return ((cp, -sp*d, -cp*d*d-sp*dd),
            (sp, cp*d, -sp*d*d+cp*dd))


def data_at(q, t):
    q = np.remainder(np.asarray(q, dtype=float).reshape(-1), TAU)
    mix, phase, alpha = clocks(t)
    a = 1-np.cos(alpha)
    th = normal_angle(q, a)
    scale = a*(1-RSTAR)
    c, s = np.cos(th), np.sin(th)
    rad = 1-scale+scale*c**(2*N)/CM
    rad_th = -scale*(2*N/CM)*c**(2*N-1)*s
    th1, th2 = 1/rad, -rad_th/rad**3
    er, et = trig_vector(c,s,0.), trig_vector(-s,c,0.)
    if a == 0.:
        xy = er[:, :2]
    else:
        kp, km = 2*J+1, 2*J-1
        ap, am = th[:,None]*kp, th[:,None]*km
        # sin(theta)cos(2j theta)=(sin((2j+1)theta)-sin((2j-1)theta))/2.
        x = 1-a+a*SHORT + c-1 + scale*(((np.cos(ap)-1)/kp-(np.cos(am)-1)/km)@RAT)
        y = s + scale*((np.sin(ap)/kp+np.sin(am)/km)@RAT)
        xy = np.column_stack((x,y))
    if t <= .25:
        terms = [(10,1-mix,0.),(2,mix,0.)]
    else:
        terms = [(2,1.,phase)]
    z,h,hp,hpp = [sum(w*EPS*(n**k)*np.sin(n*q+sh+k*np.pi/2)
                        for n,w,sh in terms) for k in range(4)]
    pp = [np.zeros_like(q) for _ in range(3)]
    for n,w,sh in terms:
        u = n*q+sh
        h1 = n*EPS*np.cos(u)
        h1p = -n*n*EPS*np.sin(u)
        d1 = np.sqrt(1+h1*h1)
        den = np.sqrt(1+(n*EPS)**2)
        pp[0] += w/n*(np.arcsin(n*EPS*np.sin(u)/den)-np.arcsin(n*EPS*np.sin(sh)/den))
        pp[1] += w*h1/d1
        pp[2] += w*h1p/d1**3
    ez = np.broadcast_to([0.,0.,1.], er.shape)
    u = et+h[:,None]*ez
    up = -th1[:,None]*er+hp[:,None]*ez
    upp = -th2[:,None]*er-(th1**2)[:,None]*et+hpp[:,None]*ez
    world = (np.column_stack((xy,z)),u,up)
    speed = np.sqrt(1+h*h)
    wp = h*hp/speed
    wpp = (hp*hp+h*hpp-wp*wp)/speed
    T = jet_product((1/speed,-wp/speed**2,2*wp**2/speed**3-wpp/speed**2),(u,up,upp))
    E = (-er,-th1[:,None]*et,-th2[:,None]*et+(th1**2)[:,None]*er)
    D = (np.cross(T[0],E[0]),
         np.cross(T[1],E[0])+np.cross(T[0],E[1]),
         np.cross(T[2],E[0])+2*np.cross(T[1],E[1])+np.cross(T[0],E[2]))
    # O e1 = E cos(P-alpha) - D sin(P-alpha).
    co,si = sine_cosine(pp[0]-alpha,pp[1],pp[2])
    a0,a1,b0,b1 = jet_product(co,E),jet_product(si,D),jet_product(si,E),jet_product(co,D)
    frame = [np.stack((a0[i]-a1[i],b0[i]+b1[i],T[i]),axis=-1) for i in range(3)]
    return world, frame


def baseline(q, v, t):
    C,O = data_at(q,t)
    v = np.asarray(v).reshape(-1)
    rv = RHO*trig_vector(np.cos(v), np.sin(v),0.)
    r1 = RHO*trig_vector(-np.sin(v),np.cos(v),0.)
    cv = lambda H,r: np.einsum("qij,vj->qvi",H,r)
    return [C[0][:,None]+cv(O[0],rv), C[1][:,None]+cv(O[1],rv), cv(O[0],r1),
            C[2][:,None]+cv(O[2],rv), cv(O[1],r1), -cv(O[0],rv)]
