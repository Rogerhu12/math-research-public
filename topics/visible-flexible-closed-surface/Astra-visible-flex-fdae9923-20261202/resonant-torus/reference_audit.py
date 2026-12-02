"""Full curvature and common radial metric of the actual finite resonant torus.

This is an audit of the literal 256-span physical input.  Circumferential
arclength is applied with its full radial derivative, not just G normalization.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np


def rot(x):
    return np.stack((-x[..., 1], x[..., 0], 0*x[..., 2]), axis=-1)


def dot(x, y):
    return np.sum(x*y, axis=-1)


def primitive(a):
    n = a.shape[1]
    f = np.fft.rfft(a, axis=1)
    f[:, 0] = 0
    f[:, 1:] /= 1j*np.arange(1, f.shape[1])[None, :]
    if not n % 2:
        f[:, -1] = 0
    ans = np.fft.irfft(f, n=n, axis=1)
    return ans-ans[:, :1]


class Field:
    def __init__(self, source, q=.00045):
        sys.path.insert(0, str(source))
        import finite_twojet as F
        self.F = F
        self.sp = F.splines(256)
        self.q = q
        self.sha = hashlib.sha256(self.sp.c.astype('<f8').tobytes()).hexdigest()
        assert self.sha == 'bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'

    def jets(self, y, u):
        F = self.F
        r, z, ry, zy = F.meridian(y)
        angle = np.where(y < .5, 2*np.pi*y, np.pi*(2*y-1))
        c = np.where(y < .5, F.c, F.d)
        k = np.where(y < .5, F.k, 0.)
        s, t = np.sin(angle), np.cos(angle)
        phi = np.pi*y*y*(3-2*y)+c*s**3+k*s**3*t
        phi1 = 6*np.pi*y*(1-y)+6*np.pi*c*s*s*t+2*np.pi*k*(3*s*s*t*t-s**4)
        phi2 = 6*np.pi*(1-2*y)+12*np.pi**2*c*(2*s*t*t-s**3)+4*np.pi**2*k*(6*s*t**3-10*s**3*t)
        ell = 1+F.g*(np.hypot(phi1, .5)-4)
        ell1 = F.g*phi1*phi2/np.hypot(phi1, .5)
        ryy = ell1*np.sin(phi)+ell*phi1*np.cos(phi)
        zyy = ell1*np.cos(phi)-ell*phi1*np.sin(phi)
        base = [(r, z), (ry, zy), (ryy, zyy)]
        cf = [self.sp(y, nu=d) for d in range(3)]

        def j(d, a):
            out = np.zeros((len(y), len(u), 3))
            if a == 0:
                out[:, :, 0] = base[d][0][:, None]
                out[:, :, 2] = base[d][1][:, None]
            for h in range(2):
                m = 3*(h+1)
                phase = m*u+a*np.pi/2
                scale = self.q**(h+1)*m**a
                out[:, :, 0] += scale*cf[d][:, 3*h, None]*np.cos(phase)
                out[:, :, 1] += scale*cf[d][:, 3*h+1, None]*np.sin(phase)
                out[:, :, 2] += scale*cf[d][:, 3*h+2, None]*np.cos(phase)
            return out

        x, v, a = j(0, 0), j(1, 0), j(2, 0)
        w = j(0, 1)+rot(x)
        b = j(1, 1)+rot(v)
        c = j(0, 2)+2*rot(j(0, 1))+rot(rot(x))
        wyy = j(2, 1)+rot(a)
        return x, v, w, a, b, c, wyy


def radial_metric(jets, registered):
    x, v, w, a, b, c, wyy = jets
    E, F, G = dot(v, v), dot(v, w), dot(w, w)
    if registered:
        s = np.sqrt(G)
        sy = dot(w, b)/s
        syy = (dot(b, b)+dot(w, wyy)-sy*sy)/s
        av, av1, av2 = [v.mean(axis=1)[:, None] for v in (s, sy, syy)]
        Uu = s/av
        Uuy = sy/av-s*av1/av**2
        Uyy = primitive(syy/av-2*sy*av1/av**2-s*av2/av**2+2*s*av1**2/av**3)
        Uy = primitive(Uuy)
        t = Uy/Uu
        ty = Uyy/Uu-Uy*Uuy/Uu**2
        V = v-w*t[:, :, None]
        Vy = a-b*t[:, :, None]-w*ty[:, :, None]
        E1 = dot(V, V)
        F1 = (F-G*t)/Uu
        e = (E1*Uu).mean(axis=1)[:, None]
        e1 = (2*dot(V, Vy)*Uu+E1*Uuy).mean(axis=1)[:, None]
        g, g1, g2 = av**2, 2*av*av1, 2*(av1**2+av*av2)
        em = E1/e-1
        fm = F1/np.sqrt(e*g)
        gm = np.zeros_like(em)
    else:
        e = E.mean(axis=1)[:, None]
        e1 = (2*dot(v, a)).mean(axis=1)[:, None]
        g = G.mean(axis=1)[:, None]
        g1 = (2*dot(w, b)).mean(axis=1)[:, None]
        g2 = (2*(dot(b, b)+dot(w, wyy))).mean(axis=1)[:, None]
        em, fm, gm = E/e-1, F/np.sqrt(e*g), G/g-1
        Uu, Uy, t = np.ones_like(E), np.zeros_like(E), np.zeros_like(E)
    kg = -g2/(2*e*g)+g1*g1/(4*e*g*g)+e1*g1/(4*e*e*g)
    gram = abs(em+gm)/2+np.hypot((em-gm)/2, fm)
    return (e, g, e1, g1, g2, kg), (Uu, Uy, t), gram


def audit(field, ny, nu):
    y = np.unique(np.r_[(np.arange(ny)+.37)/ny, .5])
    u = 2*np.pi*np.arange(nu)/nu
    summaries = []
    for registered in (False, True):
        record = dict(registered=registered, gram=0., gauss=0., curvature=0., area=1e9,
                      positive_rings=0, mixed_positive_rings=0, e_lower=1e9, e_upper=0.,
                      g_lower=1e9, g_upper=0., wrong_examples=[])
        for yy in np.array_split(y, max(1, len(y)//13)):
            jets = field.jets(yy, u)
            x, v, w, a, b, c, wyy = jets
            metric, warp, err = radial_metric(jets, registered)
            e, g, _, _, _, kg = metric
            cr = np.cross(v, w)
            area = np.linalg.norm(cr, axis=-1)
            n = cr/area[:, :, None]
            E, F, G = dot(v, v), dot(v, w), dot(w, w)
            A, B, C = dot(n, a), dot(n, b), dot(n, c)
            K = (A*C-B*B)/area**2
            H = (A*G-2*B*F+C*E)/(2*area**2)
            curv = abs(H)+np.sqrt(np.maximum(0, H*H-K))
            t = warp[2]
            L = (A-2*t*B+t*t*C)/e
            pos = kg[:, 0] > 1e-8
            mixed = pos & (L.min(axis=1) < -1e-8) & (L.max(axis=1) > 1e-8)
            record['positive_rings'] += int(pos.sum())
            record['mixed_positive_rings'] += int(mixed.sum())
            for idx in np.nonzero(mixed)[0]:
                record['wrong_examples'].append([float(yy[idx]), float(kg[idx, 0]), float(L[idx].min()), float(L[idx].max())])
            for key, array in [('gram', err), ('gauss', abs(K-kg)), ('curvature', curv)]:
                loc = np.unravel_index(np.argmax(array), array.shape)
                if array[loc] > record[key]:
                    record[key] = float(array[loc])
                    record[key+'_where'] = [float(yy[loc[0]]), float(u[loc[1]])]
            record['area'] = min(record['area'], float(area.min()))
            record['e_lower'] = min(record['e_lower'], float(e.min()))
            record['e_upper'] = max(record['e_upper'], float(e.max()))
            record['g_lower'] = min(record['g_lower'], float(g.min()))
            record['g_upper'] = max(record['g_upper'], float(g.max()))
        record['wrong_examples'] = record['wrong_examples'][:12]
        summaries.append(record)
    return summaries


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--ny', type=int, default=401)
    parser.add_argument('--nu', type=int, default=384)
    args = parser.parse_args()
    field = Field(args.source)
    print(json.dumps(dict(coeff_sha=field.sha, ny=args.ny, nu=args.nu, audit=audit(field, args.ny, args.nu))), flush=True)
