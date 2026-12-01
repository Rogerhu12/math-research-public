"""First-angle test at previously found simultaneous residues. Public Actions only."""
from argparse import ArgumentParser

CASES = {71: (17, 940), 179: (44, 24030), 191: (19, 7086), 227: (57, 32064)}


def multiply(a, b, n, mod):
    """Kronecker substitution with a strict bound on every unreduced digit."""
    a = a[:n+1]
    b = b[:n+1]
    stride = max(1, ((min(len(a), len(b))*(mod-1)**2).bit_length()+7)//8)
    def pack(v):
        return int.from_bytes(b"".join((x % mod).to_bytes(stride, "little") for x in v), "little")
    size = (n+1)*stride
    product = (pack(a)*pack(b)) & ((1 << (8*size))-1)
    raw = product.to_bytes(size, "little")
    return [int.from_bytes(raw[j:j+stride], "little") % mod for j in range(0, size, stride)]


def invert(a, n, mod):
    assert a[0] == 1
    v = [1]
    while len(v) < n+1:
        end = min(n+1, 2*len(v))-1
        error = multiply(a, v, end, mod)
        error = [((2 if i == 0 else 0)-x) % mod for i, x in enumerate(error)]
        v = multiply(v, error, end, mod)
    return v


def power(a, d, n, mod):
    v = [1]
    while d:
        if d & 1:
            v = multiply(v, a, n, mod)
        d //= 2
        if d:
            a = multiply(a, a, n, mod)
    return v


def dot_to_degree(a, d, x, mod):
    value = 0
    for i in range(d+1):
        value = (value*x + (a[i] if i < len(a) else 0)) % mod
    return value


def evaluated(a, x, mod):
    value = 0
    for y in reversed(a):
        value = (value*x+y) % mod
    return value


def hasse(n, p):
    """h_i=[x^i](1-3x+3x^2)^(-1/2), exact 4^i h_i numerator."""
    mod = p**3
    q4 = pow(4, -1, mod)
    scale, prev, bi = 1, 0, 1
    out = []
    for i in range(n+1):
        out.append((bi % mod)*scale % mod)
        a = 6*(2*i+1)*bi-48*i*prev
        assert a % (i+1) == 0
        prev, bi = bi, a//(i+1)
        scale = scale*q4 % mod
    return out


def integer_div(num, d, p, mod):
    while d % p == 0:
        assert num % p == 0
        num //= p
        d //= p
    return num*pow(d, -1, mod) % mod


class FirstAngle:
    def __init__(self, p, raw):
        q, m = p*p, (p-1)//2
        self.p, self.q, self.m = p, q, m
        self.d = (q-1)//2
        self.dn = (q+p-2)//2
        hs = hasse(self.dn, p)
        f = []
        for i, hv in enumerate(hs):
            n = 2*i+1
            if n == q:
                # X_q=z_q-c_1, with c_1=-1/p to this precision.
                f.append(integer_div((hv+p) % p**3, n, p, p))
            else:
                f.append(integer_div(hv, n, p, p*p))
        self.f = f
        self.hs = hs
        self.gshort = invert(f, m, p)
        # In x=Y^2, N=q+p-1, d_N<q: (1/f)^N=f(x)*(1/f)(x^p) mod p.
        self.high = [sum(self.gshort[j]*f[i-p*j] for j in range(i//p+1)) % p
                     for i in range(self.dn+1)]
        self.low = power(invert(f, m, p*p), p, m, p**3)
        # Dwork log in x through (q-3)/2.  No coefficient with physical degree q.
        cut = self.d-1
        fp = power(f[:cut+1], p, cut, p*p)
        gt = invert(f, cut//p, p*p)
        self.ell = []
        for i in range(cut+1):
            value = (sum(gt[j]*fp[i-p*j] for j in range(i//p+1))-(i == 0)) % (p*p)
            assert value % p == 0
            self.ell.append(value//p)
        # Independent Lagrange q numerator. Raising to q requires f inverse only mod p.
        self.rawq = power(invert(f, self.d, p), q, self.d, p**3) if raw else None
        # Prepare R1803.2/.7/.8 by genuine elliptic coefficients.
        kap = [0]*(2*p)
        hs2 = hasse((p*(2*p-1)-1)//2, p)
        for i in range(1, 2*p):
            if i % 2:
                hv = hs2[(p*i-1)//2]
                kap[i] = integer_div((hv+p) % p**3, q, p, p) if i == p else integer_div(hv, p*i, p, p)
        self.kap = kap
        pm = power([3, 0, -3, 0, 1], m, 2*(p-1), p)
        assert pm[p-1] == 0
        self.prim = [0]+[v*pow(i+1,-1,p)%p if (i+1)%p else 0 for i,v in enumerate(pm)]
        assert (sum(kap)-sum(self.prim)) % p == 0
        self.hg = multiply(hs[:m+1], self.gshort, m, p)

    def terminal(self, b):
        p = self.p
        rho = dot_to_degree(self.hg, self.m, b*b, p)
        # J=C [Y^p] G(Y) psi(Y)/(1-CY). psi_0=0; G is even.
        jvalue = b * sum(
            self.kap[i]*self.gshort[k]*pow(b, p-i-2*k, p)
            for i in range(1, p+1) if self.kap[i]
            for k in range((p-i)//2+1)
        ) % p
        V = (jvalue-evaluated(self.prim, b, p)*rho) % p
        K = sum(self.kap[i]*pow(b, 2*p-i, p) for i in range(1, 2*p)) % p
        return rho, V, K

    @staticmethod
    def numerator(coeffs, degree, c, mod):
        return -c*(dot_to_degree(coeffs,degree,c*c,mod)-dot_to_degree(coeffs,degree,1,mod)) % mod

    def read(self, c):
        p, q = self.p, self.q
        mod, N = p**3, q+p-1
        b = c % p
        assert b
        teich = pow(b, p, q)
        assert (pow(teich, p, q)-teich) % q == 0
        digit = ((c-teich) % q)//p
        rho, V, K = self.terminal(b)
        V1 = self.terminal(1)[1]
        x = pow(b, -2, p)
        tsum = 0
        for i in range(self.m+1, len(self.ell)):
            tsum += self.ell[i]*(pow(x,i,p)-1)
        teich_value = (V-b*V1-b*tsum) % p
        answer = (teich_value+digit*(1-rho)) % p
        # Independent N coefficient of the calibrated LT logarithm.
        VN = self.numerator(self.high, self.dn, b, p)*pow(N,-1,p) % p
        assert VN == (V-b*V1) % p
        if self.rawq is not None:
            Uq = self.numerator(self.rawq,self.d,c,mod)
            Up = self.numerator(self.low,self.m,c,mod)
            lifted = (q*VN-Uq+(1+p)*Up) % mod
            assert lifted % q == 0
            assert lifted//q == answer
        rad = (b**4-3*b*b+3) % p
        sign = pow(rad, self.m, p)
        xi = (K-evaluated(self.prim,b,p)*sign) % p
        return answer, rho, teich_value, digit, xi


def main():
    parser = ArgumentParser()
    parser.add_argument("--primes", type=int, nargs="+", default=list(CASES))
    parser.add_argument("--raw-primes", type=int, nargs="*", default=[71,179])
    args = parser.parse_args()
    for p in args.primes:
        c0, c = CASES[p]
        assert c % p == c0
        xx = FirstAngle(p, p in args.raw_primes)
        a = xx.read(c)
        neg = xx.read((-c) % (p*p))
        assert (a[0]+neg[0]) % p == 0 and a[1] == neg[1]
        assert xx.read(1)[0] == xx.read(-1)[0] == 0
        print("p",p,"residue",c0,"previous_odd35_lift",c,
              "O1",a[0],"rho",a[1],"Teich_O1",a[2],"physical_digit",a[3],
              "Xi",a[4],"negative_O1",neg[0],"direct_R1797",p in args.raw_primes)


if __name__ == "__main__":
    main()
