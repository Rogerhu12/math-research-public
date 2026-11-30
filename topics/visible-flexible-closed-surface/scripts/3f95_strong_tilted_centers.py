"""Generate a tilted circular-disk family with a moving center and a genuine fixed radial target."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.special import comb

PARAMETERS = dict(beta="17/50", center="13/20", frequency="17/20", target="1/2")


def polynomial_basis(n, m, nr, nu, shift):
    radial = (np.arange(nr) + shift) / (nr - 1 + 2*shift)
    angles = (np.arange(nu) + shift) * np.pi / (nu - 1 + 2*shift)
    r, u = np.meshgrid(radial, angles, indexing="ij")
    x, u = r.ravel()**2, u.ravel()
    j = np.arange(n+1)[None, :]
    bern = comb(n,j)*x[:,None]**j*(1-x[:,None])**(n-j)
    db = np.zeros_like(bern)
    for k in range(n+1):
        if k:
            db[:,k] += comb(n,k)*k*x**(k-1)*(1-x)**(n-k)
        if k != n:
            db[:,k] -= comb(n,k)*(n-k)*x**k*(1-x)**(n-k-1)
    factor = x*(1-x)**3
    prime = (1-x)**2*(1-4*x)
    dp = db*factor[:,None] + bern*prime[:,None]
    p = bern*factor[:,None]

    def expand(b, a):
        return np.einsum('nj,nk->njk', b, a).reshape(len(x),-1)

    k = np.arange(m+1)[None,:]
    c, s = np.cos(u[:,None]*k), np.sin(u[:,None]*k)
    a = [expand(p,c), expand(p+2*x[:,None]*dp,c), expand(p,-k*s)]
    h = [expand(p,s[:,1:]), expand(2*x[:,None]*dp,s[:,1:]), expand(p,(k*c)[:,1:])]
    return x, u, 1+(-3*x*(1-x)**2)**2/2, a, h


def evaluate(data, c, spec, jacobian=False):
    x, u, e, a, h = data
    beta, amp, freq = (float(Fraction(spec[k])) for k in ("beta","center","frequency"))
    split = a[0].shape[1]
    d, p, k = 1+a[0]@c[:split], 1+a[1]@c[:split], a[2]@c[:split]
    du, q, l = h[0]@c[split:], h[1]@c[split:], 1+h[2]@c[split:]
    y, v = x*d*d, u+du
    atom = np.cos(2*np.pi*freq*y)
    w, w0 = -6*beta*y*(1-y)**2, -3*y*(1-y)**2
    t = amp*w0*atom + w*np.cos(v)
    metric = 1+t*t
    residual = np.stack([(metric*p*p+d*d*q*q)/e-1,
                         (metric*p*k+d*d*q*l)/np.sqrt(e), metric*k*k+d*d*l*l-1])
    if not jacobian:
        return spectral(residual)
    wy = -6*beta*(1-y)*(1-3*y)
    ay = amp*(-3*(1-y)*(1-3*y)*atom-w0*2*np.pi*freq*np.sin(2*np.pi*freq*y))
    my, mu = 2*t*(ay+wy*np.cos(v)), -2*t*w*np.sin(v)
    zero, dy = np.zeros(len(x)), 2*x*d
    jrows = []
    factors = [
        ((my*dy*p*p+2*d*q*q)/e,2*metric*p/e,zero,mu*p*p/e,2*d*d*q/e,zero),
        ((my*dy*p*k+2*d*q*l)/np.sqrt(e),metric*k/np.sqrt(e),metric*p/np.sqrt(e),
         mu*p*k/np.sqrt(e),d*d*l/np.sqrt(e),d*d*q/np.sqrt(e)),
        (my*dy*k*k+2*d*l*l,zero,2*metric*k,mu*k*k,zero,2*d*d*l)]
    for aa,ab,ac,ha,hb,hc in factors:
        jrows.append(np.column_stack([aa[:,None]*a[0]+ab[:,None]*a[1]+ac[:,None]*a[2],
                                      ha[:,None]*h[0]+hb[:,None]*h[1]+hc[:,None]*h[2]]))
    return residual, np.array(jrows)


def spectral(q):
    return (abs(q[0]+q[2])+np.hypot(q[0]-q[2],2*q[1]))/2


def fit(n, m, spec, output):
    c = np.zeros((n+1)*(2*m+1))
    train = polynomial_basis(n,m,51,23,0.)
    guard = polynomial_basis(n,m,113,39,.32)
    def score(z):
        return max(evaluate(mesh,z,spec).max() for mesh in (train,guard))
    peak = score(c)
    for _ in range(12):
        q, j = evaluate(train,c,spec,True)
        site = spectral(q)
        best, take = peak, None
        for power in (1,5,12):
            weight = np.sqrt(.0005+(site/peak)**power)
            weighted = weight[None,:]*np.array([1.,np.sqrt(2.),1.])[:,None]
            matrix = (j*weighted[:,:,None]).reshape(-1,len(c))
            rhs = (q*weighted).ravel()
            step = cho_solve(cho_factor(matrix.T@matrix+2e-7*np.eye(len(c))),-matrix.T@rhs)
            for scale in (1,.5,.25,.1,.035):
                candidate = c+scale*step
                value = score(candidate)
                if value < best-1e-8:
                    best, take = value, candidate
        if take is None:
            break
        c, peak = take, best
    payload = dict(n=n,m=m,coefficients=c.tolist(),physical=spec)
    output.write_text(json.dumps(payload,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps(dict(field=hashlib.sha256(output.read_bytes()).hexdigest(),sampled=peak,physical=spec)))


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    parser.add_argument('--beta',default='17/50')
    parser.add_argument('--amplitude',default='13/20')
    parser.add_argument('--frequency',default='17/20')
    parser.add_argument('--degree',type=int,default=5)
    parser.add_argument('--modes',type=int,default=4)
    args=parser.parse_args()
    parameters=dict(beta=str(Fraction(args.beta)),center=str(Fraction(args.amplitude)),
                    frequency=str(Fraction(args.frequency)),target='1/2')
    fit(args.degree,args.modes,parameters,args.output)
