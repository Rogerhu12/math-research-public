"""Periodic Gauss--Codazzi and actual Cartesian position on the monotone inner band."""
import argparse
import numpy as np
from scipy.integrate import solve_ivp
from monotone_closed import P, PARS, J, profile, true_waist, win


def derivative(x, order=1):
    """Native Cartesian components and scalars have period 2*pi/3."""
    n = len(x)
    freq = 3j*np.fft.rfftfreq(n, d=1/n)
    multiplier = freq**order
    if n % 2 == 0 and order % 2:
        multiplier[-1] = 0
    if x.ndim == 2:
        multiplier = multiplier[:, None]
    return np.fft.irfft(np.fft.rfft(x, axis=0)*multiplier, n=n, axis=0)


def world_du(x):
    return derivative(x)+J(x)


class Collar:
    def __init__(self, n, b, height, end):
        self.n = n
        self.u = 2*np.pi*np.arange(n)/(3*n)
        u = self.u
        f, df = win(u)
        state = np.zeros((n, 14))
        state[:, 0] = P*b*df
        state[:, 2:5] = true_waist(u, b)[0]
        state[:, 4] = height
        state[:, 7] = 1.
        state[:, 8:11] = np.c_[-np.sin(b*f), np.cos(b*f), np.zeros(n)]
        state[:, 11:14] = np.c_[-np.cos(b*f), -np.sin(b*f), np.zeros(n)]
        self.ini = state
        def tangent(y, unused):
            ph, ell, _ = profile(y, PARS)
            return ell*np.array([np.sin(ph), np.cos(ph)])
        self.meridian = solve_ivp(tangent, (0, end), [P,height], method='DOP853', atol=1e-14,
                                  rtol=4e-14, max_step=1/512, dense_output=True).sol

    def coeff(self, y, z):
        ph, ell, pp = profile(y, PARS)
        r, _ = self.meridian(y)
        dc, m = z[:, 0], z[:, 1]
        c0, l0 = r*np.cos(ph), -pp/ell
        c = c0+dc
        dl = (m*m-l0*dc)/c
        return ell, r, np.sin(ph), c, l0+dl, dl

    def rhs(self, y, z):
        ell, r, rs, c, l, dl = self.coeff(y, z)
        dc, m = z[:, 0], z[:, 1]
        dq = derivative(np.column_stack((m, dl)))
        es, eu, normal = z[:, 5:8], z[:, 8:11], z[:, 11:14]
        out = np.empty_like(z)
        out[:, 0] = ell*(dq[:, 0]+rs*(dc/r+r*dl))
        out[:, 1] = ell*(dq[:, 1]-rs*m/r)
        out[:, 2:5] = ell*es
        out[:, 5:8] = (ell*l)[:,None]*normal
        out[:, 8:11] = (ell*m/r)[:,None]*normal
        out[:, 11:14] = -(ell*l)[:,None]*es-(ell*m/r)[:,None]*eu
        return out

    def physical(self, y, z):
        ell, r, _, c, l, _ = self.coeff(y, z)
        es, eu, normal = z[:, 5:8], z[:, 8:11], z[:, 11:14]
        x = z[:, 2:5]
        xy, xu = ell*es, world_du(x)
        lp = (profile(y+1e-7, PARS)[1]-profile(y-1e-7, PARS)[1])/2e-7
        xyy = lp*es+(ell*ell*l)[:,None]*normal
        return x, xy, xu, xyy, ell*world_du(es), world_du(xu)

    def audit(self, y, z):
        ell, r, rs, c, l, _ = self.coeff(y, z)
        x, xy, xu, xyy, xyu, xuu = self.physical(y, z)
        dot = lambda a,b: np.sum(a*b, axis=1)
        normal = np.cross(xy,xu)
        normal /= np.linalg.norm(normal, axis=1)[:,None]
        E, F, G = dot(xy,xy), dot(xy,xu), dot(xu,xu)
        e, f, g = E/ell**2-1, F/(ell*r), G/r**2-1
        gram = (abs(e+g)+np.hypot(e-g,2*f))/2
        L,M,C = (dot(normal,v) for v in (xyy,xyu,xuu))
        det = E*G-F*F
        tr = (G*L+E*C-2*F*M)/det
        maxcur = (abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(L*C-M*M)/det)))/2
        acc = np.max(np.linalg.norm(xu-r*z[:,8:11], axis=1))
        a,zheight = self.meridian(y)
        diff = np.max(np.linalg.norm(x-np.array([a,0,zheight]), axis=1))
        return np.array([gram.max(),maxcur.max(),c.min(),acc,diff])


def trajectory(obj, steps, end, callback):
    z = obj.ini.copy()
    nstep = int(round(end*steps))
    h = end/nstep
    callback(0, 0., z)
    for i in range(nstep):
        y = i*h
        a = obj.rhs(y,z)
        b = obj.rhs(y+h/2,z+h*a/2)
        c = obj.rhs(y+h/2,z+h*b/2)
        d = obj.rhs(y+h,z+h*c)
        z += (h/6)*(a+2*b+2*c+d)
        if not np.isfinite(z).all():
            raise FloatingPointError((i,y))
        callback(i+1,(i+1)*h,z)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--angular', type=int, default=256)
    p.add_argument('--steps', type=int, default=4096)
    p.add_argument('--end', type=float, default=31/64)
    p.add_argument('--b', type=float, default=1e-5)
    a=p.parse_args()
    shell=Collar(a.angular,a.b,.18,a.end)
    flags=[0,.125,27/128,.25,.375,.4375,.46875,a.end]
    ids={int(round(y*a.steps)) for y in flags if y<=a.end}
    maxima=np.array([0.,0.,np.inf,0.,0.])
    def collect(i,y,z):
        if i%8 and i not in ids:
            return
        data=shell.audit(y,z)
        maxima[[0,1,3,4]]=np.maximum(maxima[[0,1,3,4]],data[[0,1,3,4]])
        maxima[2]=min(maxima[2],data[2])
        if i in ids:
            print('row y Gram |k| Cmin |Xu-aeu| |X-Xrev|',y,*data,flush=True)
    trajectory(shell,a.steps,a.end,collect)
    print('grid band sampled extrema',a.angular,a.steps,a.end,*maxima,flush=True)


if __name__ == '__main__':
    main()
