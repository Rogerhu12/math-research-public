"""Evaluate the two finite expressions in R523 with multiprecision arithmetic.

The rational proof of analytic truncation is in amplitude-finite-cosecant-waves.mjs.
This arbitrary-precision implementation is for modal observations; mp arithmetic
by itself does not certify its floating-point rounding.
"""
from functools import lru_cache
from mpmath import mp


@lru_cache(maxsize=16)
def wave_constants(precision):
    with mp.workdps(precision):
        a, b, pot = mp.mpf(1)/6, mp.mpf(5)/6, mp.mpf(5)/36
        alpha_abs = (1114-3*mp.sqrt(3))/1693
        rc = 3*mp.power(2, -mp.mpf(2)/3)*mp.gamma(mp.mpf(2)/3)/mp.gamma(mp.mpf(1)/3)
        rows = [[mp.mpf(1)]]
        for _ in range(16):
            old = rows[-1]
            new = [mp.mpf(0)]*(len(old)+1)
            for k, coefficient in enumerate(old):
                if k > 1:
                    new[k-1] += k*coefficient
                new[k+1] += (k+pot/(k+1))*coefficient
            rows.append(new)
        return a, b, alpha_abs, rc, rows


def finite_left(j, X):
    """Return sqrt(n)*L and (d_X-a*cot(X))*sqrt(n)*L/mu for 0<X<pi."""
    if not isinstance(j, int) or j < 1 or not 0 < X < mp.pi:
        raise ValueError("a positive D3 mode and an interior time are required")
    a, b, alpha_abs, rc, polys = wave_constants(mp.dps)
    mu = j*alpha_abs
    cot = mp.cot(X)
    if j >= 32 and abs(cot) <= mu/20:
        x = mu/2
        amplitude = mp.exp((mp.log(x) + sum(mp.loggamma(x+d/2)-mp.loggamma(x+(1+d)/2)
                                              for d in (a,b)))/2)
        slope = 1 + sum((-1)**((k-1)//2)*polys[k][1]/(2**k*mu**(k+1))
                        for k in range(1,17,2))
        series = deriv = mp.mpc(0)
        for k, row in enumerate(polys):
            val, dc = mp.polyval(row[::-1], cot, derivative=True)
            series += val/(2j*mu)**k
            deriv -= dc*(1+cot**2)/(2j*mu)**k
        phase = mp.exp(1j*mu*(X-mp.pi/2))
        field = phase*series
        momentum = phase*(deriv + (1j*mu-a*cot)*series)/mu
        phi = mu*mp.pi/2+mp.pi/4
        def combine(z):
            return amplitude*mp.sin(phi)*z.real+mp.cos(phi)*z.imag/(amplitude*slope)
        return combine(field), combine(momentum)

    northern = X > mp.pi/2
    inward = mp.pi-X if northern else X
    z = mp.sin(inward/2)**2
    ratio = rc*mp.exp(mp.loggamma(mu+b)-mp.loggamma(mu+a))
    coeff = mp.sqrt(mp.sqrt(3)*mu/(4*ratio))
    slow, fast = mp.mpf(1), mp.mpf(1)
    if northern:
        angle = mp.pi*mu
        slow = 2*(mp.cos(angle)+mp.sin(mp.pi/6+angle))/mp.sqrt(3)
        fast = -2*(mp.sin(mp.pi/6-angle)+mp.cos(angle))/mp.sqrt(3)
    value = momentum = mp.mpf(0)
    for d, factor in ((a,slow), (b,fast*ratio)):
        terms = [mp.mpf(1)]
        for k in range(131):
            terms.append(terms[-1]*z*((k+d)**2-mu**2)/((k+d+mp.mpf(1)/2)*(k+1)))
        total = mp.fsum(terms)
        weighted = mp.fsum(k*v for k,v in enumerate(terms))
        scale = coeff*factor*mp.sin(inward)**d
        value += scale*total
        momentum += scale*((d-a)*mp.cot(inward)*total+mp.cot(inward/2)*weighted)/mu
    return value, -momentum if northern else momentum


def finite_pair(j, X):
    left, left_momentum = finite_left(j, X)
    right, reverse_momentum = finite_left(j, mp.pi-X)
    return left, left_momentum, right, -reverse_momentum
