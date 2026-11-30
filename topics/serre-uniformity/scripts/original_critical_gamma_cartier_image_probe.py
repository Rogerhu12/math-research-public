#!/usr/bin/env python3
"""NEW R1425 Gamma intersect actual Cartier image, exact public Actions only.

Fixed 59,71,83. This is not the old R1233 paired-orbit or CM-jet probe.
Read the new f row by R1425 and independently by the actual Cartier blocks.
Read the image obstruction by R1244 with the full B -> B^p permutation.
No raw arrays or artifacts are written. All outcomes, including zero, are valid.
"""
from math import comb
import hashlib
import json
import signal
import sys
import time

PRIMES = (59, 71, 83)

def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]

def coef(a, j):
    return a[j] if 0 <= j < len(a) else 0

def add(a, b, p):
    return trim([(coef(a,j)+coef(b,j)) % p for j in range(max(len(a),len(b)))])

def scale(a, c, p):
    return trim([x*c % p for x in a])

def mul(a, b, p):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] = (out[i+j]+x*y) % p
    return trim(out)

def power(a, n, p):
    out = [1]
    while n:
        if n & 1:
            out = mul(out,a,p)
        n >>= 1
        if n:
            a = mul(a,a,p)
    return out

def rem(a, q, p):
    a = trim(a)
    il = pow(q[-1], -1, p)
    while len(a) >= len(q) and a != [0]:
        d = len(a)-len(q)
        c = a[-1]*il % p
        for j,v in enumerate(q):
            a[d+j] = (a[d+j]-c*v) % p
        a = trim(a)
    return a

def pmul(a, b, q, p):
    return rem(mul(a,b,p),q,p)

def ppow(a, n, q, p):
    out = [1]
    a = rem(a,q,p)
    while n:
        if n & 1:
            out = pmul(out,a,q,p)
        n >>= 1
        if n:
            a = pmul(a,a,q,p)
    return out

def one_minus(a, p):
    out = [0]*len(a)
    for i,v in enumerate(a):
        for j in range(i+1):
            out[j] = (out[j]+v*comb(i,j)*(-1 if j & 1 else 1)) % p
    return trim(out)

def smul(a, b, n, p):
    out = [0]*(n+1)
    for i,x in enumerate(a[:n+1]):
        for j,y in enumerate(b[:n+1-i]):
            out[i+j] = (out[i+j]+x*y) % p
    return out

def sinv(a, n, p):
    out = [pow(a[0],-1,p)]+[0]*n
    for j in range(1,n+1):
        out[j] = -out[0]*sum(coef(a,i)*out[j-i] for i in range(1,j+1)) % p
    return out

def series_one_minus(exponent, n, p):
    out = [1]
    for j in range(1,n+1):
        out.append(out[-1]*(j-1-exponent)*pow(j,-1,p) % p)
    return out

def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b)) % p

def mv(a,v,p):
    return [dot(row,v,p) for row in a]

def one_prime(p):
    assert p in PRIMES and p % 12 == 11
    k,m = (p+1)//6,(p-1)//2
    q0 = comb(m,k-1) % p
    Q = [q0*comb(k-1,j)**2*pow(comb(2*k+j,j),-1,p) % p for j in range(k)]
    assert Q[-1] == 1 and Q[0] and sum(Q) % p == -Q[0] % p
    assert one_minus(Q,p) == scale(Q,-1,p)
    # Finite etale SS algebra, without selecting or discarding Frobenius orbits.
    assert ppow([0,1],p*p,Q,p) == [0,1]
    qprime = [j*Q[j] % p for j in range(1,k)]
    qprime_inverse = ppow(qprime,p*p-2,Q,p)
    assert pmul(qprime,qprime_inverse,Q,p) == [1]
    den = [0,1,-1 % p]
    den_inverse = ppow(den,p*p-2,Q,p)
    assert pmul(den,den_inverse,Q,p) == [1]
    # W(B)=-1/3 integral_0^(1-B) t^(2k) Q(t)^2 dt.
    integrand = [0]*(2*k)+mul(Q,Q,p)
    primitive = [0]+[v*pow(j+1,-1,p) % p for j,v in enumerate(integrand)]
    W = scale(one_minus(primitive,p),-pow(3,-1,p),p)
    assert len(W)-1 == 4*k-1 and W[-1] == p-1 and sum(W) % p == 0
    WF = ppow(W,p,Q,p)
    # Three b roots over each nonzero B cancel the factor 3 in A'(b).
    # Lagrange residue then reads the coefficient B^(deg Q-1); b=0 retained.
    residue_kernel = pmul(WF,den_inverse,Q,p)
    def image_obstruction(P):
        rr = pmul(residue_kernel,P,Q,p)
        return m*(W[0]*coef(P,0)*pow(Q[0],-1,p)+coef(rr,k-2)) % p
    image_row = [image_obstruction([0]*j+[1]) for j in range(k)]
    assert any(image_row), "R1244 nonzero cokernel functional lost"

    inv3 = pow(3,-1,p)
    precision = 2*k
    G = smul(series_one_minus(inv3,precision,p),scale(Q,pow(Q[0],-1,p),p),precision,p)
    h = G[k]
    assert h
    Ginv = sinv(G,precision,p)
    D = smul(series_one_minus(-2*inv3 % p,precision,p),
             smul(smul(Ginv,Ginv,precision,p),Ginv,precision,p),precision,p)
    assert G[0] == 1 and G[1] == 3*pow(16,-1,p) % p
    assert D[0] == 1 and D[1] == 5*pow(48,-1,p) % p
    ds = series_one_minus(2*inv3 % p,precision,p)
    A1 = -Q[0] % p

    # Actual C o sigma_coeff blocks, used only to cross-check the NEW f row.
    K0 = mul(power([1,p-1],4*k-2,p),power(Q,p-3,p),p)
    AC = [[coef(K0,p*l+4*k-j) for j in range(k)] for l in range(k-1)]
    BC = [[coef(K0,p*l-j) for j in range(k-1)] for l in range(k)]
    assert all(dot(image_row,[row[j] for row in BC],p) == 0 for j in range(k-1))

    frow, hrow, gamma = [],[],[]
    for r in range(2,k+1):
        shift = k-r
        H = [0]*shift+ds[:precision+1-shift]
        c = H[k]*pow(h,-1,p) % p
        plus_X = [(-H[j]+c*G[j]) % p for j in range(k)]
        plus_B = one_minus(plus_X,p)
        plus_B += [0]*(k-len(plus_B))
        minus_B = one_minus([0]*shift+[1],p)
        minus_B += [0]*(k-1-len(minus_B))
        R = [0]*(k+1)+[(H[j]-c*G[j]) % p for j in range(k+1,precision+1)]
        f = smul(D,R,precision,p)[precision]*pow(A1,-2,p) % p
        returned = sum(mv(BC,minus_B,p))+sum(mv(AC,plus_B,p))
        direct = (returned-sum(plus_B)-sum(minus_B)) % p
        assert f == direct, ("new_critical_row_disagrees",p,r,f,direct)
        hh = image_obstruction(plus_B)
        assert hh == dot(image_row,plus_B,p)
        frow.append(f); hrow.append(hh)
        gamma.append((plus_B,minus_B))
    assert any(frow), "R1425 ambient nonzero row lost"

    # A supported witness in Gamma intersect im Q; no assumed nonzero outcome.
    anchor = next((i for i,a in enumerate(hrow) if a),None)
    witness = None
    proportionality = None
    if anchor is None:
        j = next(i for i,a in enumerate(frow) if a)
        witness = {"r":[j+2],"coefficients":[1],"h_value":0,"f_value":frow[j]}
        joint_rank = 1
    else:
        for j in range(k-1):
            fv = (hrow[anchor]*frow[j]-hrow[j]*frow[anchor]) % p
            if fv:
                coefficients = [-hrow[j] % p,hrow[anchor]]
                assert (coefficients[0]*hrow[anchor]+coefficients[1]*hrow[j]) % p == 0
                witness = {"r":[anchor+2,j+2],"coefficients":coefficients,"h_value":0,"f_value":fv}
                break
        joint_rank = 2 if witness is not None else 1
        if witness is None:
            proportionality = frow[anchor]*pow(hrow[anchor],-1,p) % p
            assert all(f == proportionality*h % p for f,h in zip(frow,hrow))
    finite = {"p":p,"Q":Q,"W":W,"G":G,"D":D,"image_row":image_row,
              "Gamma":gamma,"critical_row":frow,"Gamma_image_obstruction":hrow}
    return {"p":p,"Gamma_dimension":k-1,"h_on_Gamma_rank":int(any(hrow)),
            "critical_ambient_rank":1,"joint_row_rank":joint_rank,
            "critical_nonzero_on_Gamma_intersect_image":witness is not None,
            "critical_equals_scalar_h":proportionality,"witness":witness,
            "direct_Cartier_check":True,"full_Frobenius_preserved":True,
            "finite_source_sha256":hashlib.sha256(json.dumps(finite,sort_keys=True,separators=(",",":")).encode()).hexdigest()}

def timed_out(signum,frame):
    raise TimeoutError("fixed new critical-image probe exceeded 110 seconds")

if __name__ == "__main__":
    assert len(sys.argv) == 1, "fixed scope, no variable window"
    signal.signal(signal.SIGALRM,timed_out)
    signal.alarm(110)
    start = time.monotonic()
    print(json.dumps({"probe":"NEW-original-critical-row-on-Gamma-intersect-Cartier-image",
                      "primes":list(PRIMES),"boundary":"finite evidence only; no whole-MW or I/pI conclusion"},sort_keys=True),flush=True)
    outputs = []
    for prime in PRIMES:
        value = one_prime(prime)
        outputs.append(value)
        print(json.dumps(value,sort_keys=True),flush=True)
    print(json.dumps({"output_sha256":hashlib.sha256(json.dumps(outputs,sort_keys=True,separators=(",",":")).encode()).hexdigest(),
                      "elapsed_seconds":round(time.monotonic()-start,3)},sort_keys=True),flush=True)
    signal.alarm(0)
