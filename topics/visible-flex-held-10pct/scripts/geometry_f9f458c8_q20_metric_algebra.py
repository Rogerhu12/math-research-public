#!/usr/bin/env python3
"""Continuous fixed-g metric of the actual q20 R11 Cartesian representation. See companion driver."""
from bisect import bisect_right
from fractions import Fraction as Q
import math

import numpy as np
from interval_prefix_metric import pderivative, pmul, prev, psub, padd, zero_pair
from interval_tail_metric import add, sub, scale, mul, rational_interval
from prefix_true_profile import sincos
from certify_background_sharp import Jet, absmax
from tensor_interval_center import CoreLiftIntervals, lower, upper
import mpmath as mp


def frac(x):
    return Q.from_float(float(x))


def add_poly(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def multiply(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            out[i + j] += v * w
    return out


def affine(poly, shift, length):
    out = [Q(0)]
    for v in reversed(poly):
        out = add_poly([v], multiply(out, [shift, length]))
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def clamped_cubics(x, y, terminal):
    """Second-derivative tridiagonal system in exact rationals, with initial slope 0."""
    n = len(x)
    widths = [b - a for a, b in zip(x, x[1:])]
    rates = [(b - a) / h for a, b, h in zip(y, y[1:], widths)]
    lower_d = [Q(0), *widths]
    diag = [2 * widths[0], *[2 * (a + b) for a, b in zip(widths, widths[1:])], 2 * widths[-1]]
    upper_d = [*widths, Q(0)]
    rhs = [6 * rates[0], *[6 * (b - a) for a, b in zip(rates, rates[1:])], 6 * (terminal - rates[-1])]
    for j in range(1, n):
        ratio = lower_d[j] / diag[j - 1]
        diag[j] -= ratio * upper_d[j - 1]
        rhs[j] -= ratio * rhs[j - 1]
    second = [Q(0)] * n
    second[-1] = rhs[-1] / diag[-1]
    for j in range(n - 2, -1, -1):
        second[j] = (rhs[j] - upper_d[j] * second[j + 1]) / diag[j]
    return [[y[j], rates[j] - h * (2 * second[j] + second[j+1]) / 6,
             second[j] / 2, (second[j+1] - second[j]) / (6 * h)] for j, h in enumerate(widths)]


class PhysicalAngle:
    """The original mathematical 65-knot clamped spline, multiplied by its original cutoff."""
    def __init__(self, chart, end, warp):
        self.end = end
        self.knots = list(map(frac, chart["knots"]))
        values = list(map(frac, chart["values"]))
        assert len(self.knots) == len(values) == 65 and self.knots[0] == 0 and self.knots[-1] == 1
        assert all(a < b for a, b in zip(self.knots, self.knots[1:]))
        self.pieces = clamped_cubics(self.knots, values, frac(chart["final_derivative"]))
        self.warp = warp
        self.breaks = sorted(set(end * x for x in self.knots) | {3 * end / 4})
        assert self.pieces[0][1] == 0
        for i, coeff in enumerate(self.pieces[:-1]):
            h = self.knots[i+1] - self.knots[i]
            shifted = affine(coeff, h, Q(1))
            assert (shifted + [Q(0)]*3)[:3] == self.pieces[i+1][:3]
        assert sum(j * self.pieces[-1][j] * (1-self.knots[-2])**(j-1) for j in range(1,4)) == frac(chart["final_derivative"])

    def phase(self, lo, hi):
        left = lo / self.end
        dx = (hi - lo) / self.end
        k = bisect_right(self.knots, (lo+hi)/(2*self.end)) - 1
        polynomial = affine(self.pieces[k], left-self.knots[k], dx)
        if left >= Q(3, 4):
            cutoff = affine([1, 0, 0, -10, 15, -6], 4*left-3, 4*dx)
            polynomial = multiply(polynomial, cutoff)
        return [self.warp * v for v in polynomial]


def iv_column(poly):
    from interval_prefix_metric import rational_float
    values = np.asarray([rational_float(v) for v in poly], dtype=float)
    return values[:, 0, None], values[:, 1, None]


def restrict_power(pair, left, width):
    if left == 0 and width == 1:
        return pair
    out = zero_pair(pair[0].shape)
    for j in range(len(pair[0])):
        for k in range(j, len(pair[0])):
            factor = math.comb(k,j) * left**(k-j) * width**j
            term = mul((pair[0][k],pair[1][k]), rational_interval(factor))
            out[0][j], out[1][j] = add((out[0][j],out[1][j]),term)
    return out


def numerators(c, phase, radius, h, odd, even):
    """X+iY=e^(i psi) P(e^(2i psi)); positive and negative odd frequencies are independent."""
    n_odd = len(odd)
    K = max((int(odd[-1])+1)//2, int(even[-1])//2)
    shape = (len(c[0]),2*K+1)
    planar = zero_pair(shape)
    z = zero_pair(shape)
    for j, frequency in enumerate(odd):
        x = (c[0][:,j],c[1][:,j])
        y = (c[0][:,n_odd+j],c[1][:,n_odd+j])
        for m, coefficient in ((int(frequency),add(x,y)),(-int(frequency),sub(x,y))):
            slot = (m-1)//2 + K
            planar[0][:,slot],planar[1][:,slot] = scale(coefficient,.5)
    iz = 2*n_odd
    z[0][:,K],z[1][:,K] = c[0][:,iz],c[1][:,iz]
    for j,k in enumerate(even):
        coefficient = scale((c[0][:,iz+j+1],c[1][:,iz+j+1]),.5)
        for sign in (-1,1):
            slot = K + sign*int(k)//2
            z[0][:,slot],z[1][:,slot] = coefficient
    freq = 2*np.arange(-K,K+1)
    b = scale(planar,1+freq[None,:])
    ztheta = scale(z,freq[None,:])
    rho = zero_pair((len(phase[0]),3))
    for j in (0,2):
        rho[0][:,j],rho[1][:,j] = scale((phase[0][:,0],phase[1][:,0]),-.5)
    rho[0][0,1] = rho[1][0,1] = 1.
    d = pderivative(phase,h) if len(phase[0]) > 1 else zero_pair((1,1))
    T = zero_pair((len(d[0]),3))
    for j,factor in ((0,-.25),(2,.25)):
        T[0][:,j],T[1][:,j] = scale((d[0][:,0],d[1][:,0]),factor)
    yp = padd(pmul(rho,pderivative(planar,h)),pmul(T,b))
    yz = padd(pmul(rho,pderivative(z,h)),pmul(T,ztheta))
    rho2 = pmul(rho,rho)
    A = psub(padd(pmul(yp,prev(yp)),pmul(yz,yz)),rho2)
    cross = pmul(yp,prev(b))
    B = padd(scale(psub(cross,prev(cross)),-.5),pmul(yz,ztheta))
    C = psub(psub(pmul(b,prev(b)),pmul(ztheta,ztheta)),pmul(pmul(radius,radius),rho2))
    return A,B,C,d


class CenterFirstJet(CoreLiftIntervals):
    """The actual R11 inverse map and three center jet discrepancies through angular order four."""
    def taylor(self,psi,phi):
        iv = self.iv
        order = 4
        angle = Jet.variable(psi,order)
        sine,cosine = sincos(angle*2)
        dtheta = 1 - cosine*iv.mpf(self.E0)
        coeff = [phi]+[iv.mpf(0)]*order
        for j in range(order):
            pj = Jet(coeff[:j+1])
            rho = Jet.constant(1,j)
            for v,k in zip(self.coeff,self.freq):
                rho = rho+sincos(pj*k)[1]*(iv.mpf(v)*(1-k*k))
            assert lower(rho.c[0])>0
            coeff[j+1] = (Jet(dtheta.c[:j+1])/rho).c[j]/(j+1)
        pp = Jet(coeff)
        sn,cs = sincos(pp)
        h = Jet.constant(1,order)
        hp = Jet.constant(0,order)
        for v,k in zip(self.coeff,self.freq):
            si,co = sincos(pp*k)
            h = h+co*iv.mpf(v)
            hp = hp-si*(k*iv.mpf(v))
        zero = Jet.constant(0,order)
        one = Jet.constant(1,order)
        b = sine*(-iv.mpf(self.Epp))/2
        target = [[h*cs-hp*sn,h*sn+hp*cs,zero],[zero,zero,one],[-b*sn,b*cs,zero]]
        trig = {k:sincos(angle*k) for k in set(self.odd+self.even)}
        rows = []
        for j,row in enumerate(self.jets):
            x = Jet.constant(0,order)
            y = Jet.constant(0,order)
            z = Jet.constant(iv.mpf(row[self.iz]),order)
            for i,k in enumerate(self.odd):
                x = x+trig[k][1]*iv.mpf(row[i])
                y = y+trig[k][0]*iv.mpf(row[len(self.odd)+i])
            for i,k in enumerate(self.even):
                z = z+trig[k][1]*iv.mpf(row[self.iz+1+i])
            rows.append([a-u for a,u in zip(target[j],[x,y,z])])
        return rows

    def certify(self):
        iv,N = self.iv,self.N
        maxima = [[[mp.mpf(0) for k in range(3)] for j in range(3)] for d in range(2)]
        prev = self.phi_point(iv.mpf(0))
        for i in range(N):
            left,right = iv.pi*i/(2*N),iv.pi*(i+1)/(2*N)
            center = iv.pi*(2*i+1)/(4*N)
            at_center,next_phi = self.phi_point(center),self.phi_point(right)
            point = self.taylor(center,at_center)
            whole = self.taylor(iv.mpf([lower(left),upper(right)]),iv.mpf([lower(prev),upper(next_phi)]))
            w = iv.mpf(upper((right-left)/2))
            for j in range(3):
                for k in range(3):
                    mid = point[j][k].c
                    rem = iv.mpf(absmax(whole[j][k].c[4]))
                    v = sum((iv.mpf(absmax(mid[n]))*w**n for n in range(4)),iv.mpf(0))+rem*w**4
                    d = sum((n*iv.mpf(absmax(mid[n]))*w**(n-1) for n in range(1,4)),iv.mpf(0))+4*rem*w**3
                    maxima[0][j][k] = max(maxima[0][j][k],upper(v))
                    maxima[1][j][k] = max(maxima[1][j][k],upper(d))
            prev = next_phi
        # Reflections in both Cartesian vertical coordinate planes are exact symmetries,
        # so the first quadrant also covers all Euclidean first-jet norms.
        norms = [[math.nextafter(float(upper(iv.sqrt(sum((iv.mpf(x)**2 for x in xyz),iv.mpf(0))))),math.inf)
                  for xyz in row] for row in maxima]
        return {"quarter_boxes":N,"validated_inverse_brackets":self.bracket_checks,"full_circle_norms":norms}


def exact_hermite(knots, jets, position):
    """Evaluate the source Y,D,Q Hermite definition directly; no Bernstein or Laurent algebra."""
    h = frac(knots[1])-frac(knots[0])
    t = (position-frac(knots[0]))/h
    values,derivatives=[],[]
    for j in range(jets.shape[1]):
        y,d,q = [frac(jets[m,j,0]) for m in range(3)]
        Y,D,Q2 = [frac(jets[m,j,1]) for m in range(3)]
        e0=Y-y-h*d-h*h*q/2
        e1=D-d-h*q
        e2=Q2-q
        c=[y,h*d,h*h*q/2,10*e0-4*h*e1+h*h*e2/2,-15*e0+7*h*e1-h*h*e2,6*e0-3*h*e1+h*h*e2/2]
        values.append(sum(coef*t**m for m,coef in enumerate(c)))
        derivatives.append(sum(m*c[m]*t**(m-1) for m in range(1,6))/h)
    return values,derivatives


def point_crosscheck(tensor, data, i, radiusjets, lo, hi, phase, nums):
    iv=mp.iv
    def iq(q):
        return iv.mpf(q.numerator)/q.denominator
    s=float((lo+hi)/2)
    sq=frac(s)
    assert lo<=sq<=hi and sq>frac(data["lift_width"])
    t=(sq-lo)/(hi-lo)
    e=sum(v*t**j for j,v in enumerate(phase))
    ep=sum(j*phase[j]*t**(j-1) for j in range(1,len(phase)))/(hi-lo)
    knots=data["knots"][i:i+2]
    y,d=exact_hermite(knots,data["jets"][:,:,i:i+2],sq)
    a5=exact_hermite(knots,radiusjets,sq)[0][0]
    angles=np.array([.173,.689,1.233])
    native=tensor.evaluate(np.array([s]),angles)
    rows=[]
    def laurent(coeff,psi,odd_imag):
        K=coeff[0].shape[1]//2
        total=iv.mpf(0)
        for col in range(2*K+1):
            value=iv.mpf(0)
            for deg in range(len(coeff[0])-1,-1,-1):
                endpoints=[float(coeff[0][deg,col]),float(coeff[1][deg,col])]
                value=value*iq(t)+iv.mpf(endpoints)
            mode=2*(col-K)
            total+=value*(-iv.sin(mode*psi) if odd_imag else iv.cos(mode*psi))
        return total
    for j,angle in enumerate(angles):
        u=iq(frac(angle))
        xs=[iv.mpf(0),iv.mpf(0),iq(d[2*len(data["odd"])])]
        xp=[iv.mpf(0),iv.mpf(0),iv.mpf(0)]
        for m,freq in enumerate(data["odd"]):
            f=int(freq); co=iv.cos(f*u); sn=iv.sin(f*u); n=len(data["odd"])
            xs[0]+=iq(d[m])*co;xs[1]+=iq(d[n+m])*sn
            xp[0]-=f*iq(y[m])*sn;xp[1]+=f*iq(y[n+m])*co
        for m,freq in enumerate(data["even"]):
            f=int(freq); k=2*len(data["odd"])+1+m
            xs[2]+=iq(d[k])*iv.cos(f*u);xp[2]-=f*iq(y[k])*iv.sin(f*u)
        rho=1-iq(e)*iv.cos(2*u);theta_s=-iq(ep)*iv.sin(2*u)/2
        Y=[rho*ds-theta_s*dp for ds,dp in zip(xs,xp)]
        direct=[sum(v*v for v in Y)-rho*rho,sum(v*w for v,w in zip(Y,xp)),
                sum(v*v for v in xp)-iq(a5)**2*rho*rho]
        polynomials=[laurent(v,u,order==1) for order,v in enumerate(nums)]
        # Also test the released CartesianTensor.evaluate binary64 implementation on
        # the archive's original arrays, away from the analytic center lift.
        rho64=1-float(e)*math.cos(2*angle); theta64=-float(ep)*math.sin(2*angle)/2
        dsn=native[1][0,j];dpn=native[3][0,j];yn=rho64*dsn-theta64*dpn
        float_values=[np.dot(yn,yn)-rho64**2,np.dot(yn,dpn),np.dot(dpn,dpn)-(float(a5)*rho64)**2]
        valid=[lower(a)<=lower(b) and upper(b)<=upper(a) for a,b in zip(polynomials,direct)]
        binary_contains=[lower(a)<=mp.mpf(float(z))<=upper(a) for a,z in zip(polynomials,float_values)]
        require=all(valid) and all(binary_contains)
        record=dict(span=i,s=s,psi=float(angle),direct_subset=valid,
            original_binary64_in_interval=binary_contains,original_binary64=list(map(float,float_values)),
            numerator_bounds=[[math.nextafter(float(lower(v)),-math.inf),math.nextafter(float(upper(v)),math.inf)] for v in polynomials])
        if not require:
            raise ValueError("Independent Cartesian first-jet check failed: "+str(record))
        rows.append(record)
    return rows
