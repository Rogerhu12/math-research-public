"""Entire-angle C2 bounds on both physical normal face coefficients at the lock."""
import argparse
import json
from math import factorial
from pathlib import Path
import numpy as np

from r508_material_scalar import Ball, Scalar, EPS, dot_matrix, root_table
from root_density_derivatives import derivs, polynomial, traced
from turn_wave_coefficient import q160, decimal_box, cube_power_negative

TDEG = 2
ADEG = 4


class Series:
    """Rectangular Taylor jet in material tau and theta with interval coefficients."""
    def __init__(self, base=0.):
        self.c = [[Ball(0.) for _ in range(ADEG + 1)] for _ in range(TDEG + 1)]
        self.c[0][0] = base if isinstance(base, Ball) else Ball(base)

    def __add__(self, rhs):
        if not isinstance(rhs, Series):
            rhs = Series(rhs)
        out = Series()
        for i in range(TDEG+1):
            for j in range(ADEG+1):
                out.c[i][j] = self.c[i][j] + rhs.c[i][j]
        return out
    __radd__ = __add__

    def __neg__(self):
        out = Series()
        out.c = [[-value for value in row] for row in self.c]
        return out

    def __sub__(self, rhs): return self + (-rhs)
    def __rsub__(self, lhs): return (-self) + lhs

    def __mul__(self, rhs):
        out = Series()
        if not isinstance(rhs, Series):
            out.c = [[value * rhs for value in row] for row in self.c]
            return out
        for i in range(TDEG+1):
            for j in range(ADEG+1):
                out.c[i][j] = sum(self.c[k][l]*rhs.c[i-k][j-l]
                                  for k in range(i+1) for l in range(j+1))
        return out
    __rmul__ = __mul__

    def reciprocal(self):
        out = Series()
        inv = self.c[0][0].recip()
        out.c[0][0] = inv
        for i in range(TDEG+1):
            for j in range(ADEG+1):
                if i+j:
                    out.c[i][j] = -inv*sum(self.c[k][l]*out.c[i-k][j-l]
                        for k in range(i+1) for l in range(j+1) if k+l)
        return out

    def __truediv__(self, rhs):
        if isinstance(rhs, Series):
            return self * rhs.reciprocal()
        return self * (rhs if isinstance(rhs, Ball) else Ball(rhs)).recip()

    def diff(self, axis):
        out = Series()
        for i in range(TDEG + int(axis != 0)):
            for j in range(ADEG + int(axis != 1)):
                out.c[i][j] = (self.c[i+1][j]*(i+1) if axis == 0
                               else self.c[i][j+1]*(j+1))
        return out


def angular_jet(row, tau, theta):
    out = Series()
    for i in range(TDEG+1):
        for j in range(ADEG+1):
            out.c[i][j] = row[tau+i][theta+j]/(factorial(i)*factorial(j))
    return out


def physical_side(Z, turn, means, side, cosines, sines, n_cells):
    root = q160([turn['lowerQ160'],turn['upperQ160']])
    k1,k2,k3 = [q160(p) for p in turn['kTaylor1Through6Q160'][:3]]
    eps = 1 - 2*side
    kap = -eps*k1
    lk = -k2/kap
    llk = -2*eps*k3/kap-lk*lk
    u = q160(turn['uIntervalQ160'])
    w = decimal_box(means['physicalW'])
    q0 = q160(means['q0Integer'])*decimal_box((1-4e-8,1+4e-8))
    if side:
        hl,hu,h2,h3 = .88092939,1.10505216,.324526,164.11543
    else:
        hl,hu,h2,h3 = .65643044,1.22927531,2.097284,333.93424
    hp = decimal_box((hl,hu))
    hr = decimal_box((-h2,h2))/hp
    hs = decimal_box((-h3,h3))/hp
    # (2/3)^(2/3) (sqrt(kappa) h'/q0)^(-4/3)
    # Write the irrational power without binary64 pow, using 4/9 times the old optical scale.
    warp = cube_power_negative(2*kap.sqrt()*hp/(3*q0))*Ball(4.)/9
    V,P = traced(Z,root,side)
    idx = int(np.searchsorted(Z.times,root.c))-1
    _,_,dt,coeff = Z.data(idx)
    frac = (root-Z.times[idx])/dt
    Q = polynomial(coeff,frac)
    Qp = polynomial([j*z for j,z in enumerate(coeff) if j],frac)/dt
    fields = [derivs(z,k) for z,k in ((V,6),(P,6),(Q,6),(Qp,5))]
    # v(theta,theta) needs tau^2 theta^6, and the mixed entry tau^3 theta^5.
    uj,wj = Series(u),Series(w)
    uj.c[2][0] = -k1/2
    wj.c[1][0],wj.c[2][0] = u*w,u*u*w/2
    w2 = wj*wj
    result = {}
    for start in range(0,n_cells,128):
        cells = np.arange(start,min(n_cells,start+128))
        rows = []
        for vector in fields:
            values = []
            for derivative,field in enumerate(vector):
                orders = np.arange(len(field.c))
                indices = (orders[:,None]*cells)%n_cells
                table = sines if derivative%2 else cosines
                point = dot_matrix(field,Ball(table.c[indices],table.r[indices]))
                remainder = (Ball(field.mag())*Ball(orders)).sum()*(3.141592653589794/n_cells)
                values.append(Ball(point.c,(point.r+remainder.mag())*(1+EPS)))
            rows.append(values)
        v = angular_jet(rows,0,0) + Series(Ball(0.,8.95940e-11))
        vt = angular_jet(rows,1,0)
        va = angular_jet(rows,0,1)
        vaa = angular_jet(rows,0,2)
        vta = angular_jet(rows,1,1)
        W = 2*v-(vt*vt+va*va)/w2
        C = (vaa+uj*vt)/w2-1
        mix = (vta-uj*va)/w2
        c = -mix/C
        def flow(z):
            return z.diff(0)+c*z.diff(1)
        cw,cc = flow(W)/W,flow(C)/C
        ca = c.diff(1)
        logM = (cc-1.5*cw+ca)*eps
        logMM = flow(cc-1.5*cw+ca)
        logb = Series(lk/2) - (uj+cc-cw/2+ca)*eps
        logbb = Series(llk/2)-flow(uj+cc-cw/2+ca)
        # Only the t^0 coefficients of raw F through theta^2 are required.
        acc = Series()
        for j in range(3):
            acc.c[0][j] = rows[2][j]/factorial(j)
        ss = (acc-uj*vt)/w2-1
        raw = ss*C-mix*mix
        raw.c[0][0] = Ball(0.,1.88501e-9)
        source = -3*w2*raw/(C*W)
        price = source-logMM/2-logM*logM/4-logbb*3/7+logb*logb*6/35
        y0,y1,y2 = price.c[0][0],price.c[0][1],price.c[0][2]*2
        q = -w*C.c[0][0]/W.c[0][0].sqrt()
        qlog = (C.diff(1)/C-W.diff(1)/W/2).c[0][0]
        theta_phi = q0/(3*q)
        f1 = y1*theta_phi
        f2 = (y2-qlog*y1)*theta_phi*theta_phi
        for name,val in (
            ('rootNumerator',y0),('materialFirst',y1),('materialSecond',y2),
            ('curvatureFirst',f1),('curvatureSecond',f2),
            ('opticalLeading',warp*y0),
            ('opticalFirst',warp/hp*(f1-4*hr*y0/3)),
            ('opticalSecond',warp/(hp*hp)*(f2-11*hr*f1/3+(40*hr*hr/9-4*hs/3)*y0))):
            low,high=val.hull()
            bounds = result.setdefault(name,[float('inf'),-float('inf')])
            bounds[0] = min(bounds[0],float(np.nextafter(min(low),-np.inf)))
            bounds[1] = max(bounds[1],float(np.nextafter(max(high),np.inf)))
    return result


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('directory',type=Path)
    parser.add_argument('turns',type=Path)
    parser.add_argument('means',type=Path)
    parser.add_argument('--cells',type=int,default=8192)
    args=parser.parse_args()
    turns=json.loads(args.turns.read_text())['roots']
    means=json.loads(args.means.read_text())['result']['bounds']
    Z=Scalar(args.directory/'meta.json',args.directory/'jets.bin')
    cs,sn=root_table(args.cells)
    print(json.dumps({'state':'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
                      'cells':args.cells,'angle':'normalized optical angle 3z',
                      'bounds':[physical_side(Z,turns[i],means[i],i,cs,sn,args.cells) for i in range(2)]},indent=2))
